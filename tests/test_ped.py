import os
import sys

import numpy as np
import pytest
import scipy.sparse as sp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import ped  # noqa: E402
import run_extension  # noqa: E402


def ring_with_chords(n=12):
    rows, cols = [], []
    for i in range(n):
        rows += [i, (i + 1) % n]
        cols += [(i + 1) % n, i]
    rows += [0, 6, 2, 9]
    cols += [6, 0, 9, 2]
    return sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))


@pytest.mark.parametrize("alg,alpha", [("rwr", 0.49), ("rl", 1.0)])
def test_sparse_matches_dense(alg, alpha):
    W = ring_with_chords()
    seeds = np.array([0, 3])
    M = ped.one_edge_matrix(W, alg, alpha)
    R = np.linalg.inv(np.eye(W.shape[0]) - M.toarray())
    out = ped.ped_ned(W, M, seeds, 4)
    A = W.toarray()
    for j, v in enumerate(out["top"]):
        s = R[v, seeds].sum()
        assert out["ped"][j] == pytest.approx(1 - M.toarray()[v, seeds].sum() / s)
        nbr = [u for u in seeds if A[v, u] > 0]
        assert out["ned"][j] == pytest.approx(1 - R[v, nbr].sum() / s)
        assert out["ped"][j] >= out["ned"][j] - 1e-12


def test_rl_contribution_identity():
    W = ring_with_chords()
    alpha = 1.0
    deg = W.toarray().sum(0)
    Wn = W.toarray() / np.sqrt(np.outer(deg, deg))
    L = np.diag(Wn.sum(0)) - Wn
    K = np.linalg.inv(np.eye(len(deg)) + alpha * L)
    R = np.linalg.inv(np.eye(len(deg)) - ped.one_edge_matrix(W, "rl", alpha).toarray())
    c = 1.0 / (1.0 + alpha * Wn.sum(0))
    assert np.allclose(K, np.diag(c) @ R)


def test_degree_matched_keeps_bin_counts():
    W = ring_with_chords(40)
    seeds = np.array([0, 1, 5, 6, 20])
    rs = ped.degree_matched_seeds(W, seeds, np.random.default_rng(0))
    deg = np.asarray((W > 0).sum(1)).ravel()
    assert len(rs) == len(seeds) and len(set(rs)) == len(rs)
    assert sorted(deg[rs]) == sorted(deg[seeds])


def test_summarise_p_values():
    s = run_extension.summarise(0.1, [0.2, 0.3, 0.05])
    assert s["p_lower"] == pytest.approx(2 / 4)
    assert s["p_upper"] == pytest.approx(3 / 4)


def test_runner_refuses_broken_seal(monkeypatch):
    monkeypatch.setattr(run_extension.integrity, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit):
        run_extension.main("never-created")
    assert not os.path.exists(os.path.join(ROOT, "results/runs/never-created"))


def test_runner_refuses_existing_run_dir(monkeypatch, tmp_path):
    monkeypatch.setattr(run_extension.integrity, "check_seal", lambda pkg: [])
    monkeypatch.setattr(run_extension, "PKG", str(tmp_path))
    (tmp_path / "results/runs/taken").mkdir(parents=True)
    with pytest.raises(SystemExit):
        run_extension.main("taken")


def test_seed_internal_edges():
    W = ring_with_chords()
    assert run_extension.seed_internal_edges(W, np.array([0, 1, 6])) == 2
