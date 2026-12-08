"""Path-based (PED) and node-based (NED) effective diffusion with sparse solves.

Reimplemented from the equations in Tasnina, Crovella, Kasif and Murali, PSB 2026,
Sections 2.1 and 2.3. R = (I - M)^-1 is the sum over all path lengths of M^n, and the
contribution matrix K equals diag(c) R for both algorithms, so every ratio below is
computed from R and M without a dense inverse.
"""
import os

import numpy as np
import scipy.io as sio
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import splu

DATA = os.environ.get(
    "PED_DATA",
    "../../cache/datasets/provenance-tracing/fss_inputs",
)


def load_string():
    """STRING v11.5 combined score >= 700, restricted to its largest connected component."""
    base = os.path.join(DATA, "networks/stringv11-5/700/sparse-nets")
    W = sp.csr_matrix(sio.loadmat(os.path.join(base, "c700-combined_score-sparse-nets.mat"))["Networks"][0, 0])
    with open(os.path.join(base, "c700-combined_score-node-ids.txt")) as f:
        nodes = [line.split("\t")[0] for line in f if line.strip()]
    _, labels = connected_components(W, directed=False)
    keep = np.flatnonzero(labels == np.bincount(labels).argmax())
    return W[keep][:, keep].tocsr(), [nodes[i] for i in keep]


def load_signor():
    base = os.path.join(DATA, "networks/signor-cc")
    z = np.load(os.path.join(base, "signor_9606_22_12_22.npz"))
    W = sp.csc_matrix((z["data"], z["indices"], z["indptr"]), shape=tuple(z["shape"])).tocsr()
    return W


def load_seeds(nodes):
    path = os.path.join(DATA, "pos-neg/2020-03-sarscov2-human-ppi-ace2/pos.txt")
    with open(path) as f:
        prots = [line.split("\t")[0] for line in f.read().splitlines()[1:] if line.strip()]
    idx = {n: i for i, n in enumerate(nodes)}
    return prots, np.array(sorted(idx[p] for p in prots if p in idx))


def one_edge_matrix(W, alg, alpha):
    """M for one edge. RWR: (1 - alpha) W D^-1. RL: alpha W~ (I + alpha D~)^-1 with W~ = D^-1/2 W D^-1/2."""
    W = sp.csr_matrix(W, dtype=float)
    if alg == "rwr":
        deg = np.asarray(W.sum(axis=0)).ravel()
        inv = np.divide(1.0, deg, out=np.zeros_like(deg), where=deg > 0)
        return (W @ sp.diags(inv) * (1 - alpha)).tocsc()
    if alg == "rl":
        deg = np.asarray(W.sum(axis=0)).ravel()
        isq = np.divide(1.0, np.sqrt(deg), out=np.zeros_like(deg), where=deg > 0)
        Wn = sp.diags(isq) @ W @ sp.diags(isq)
        dn = np.asarray(Wn.sum(axis=0)).ravel()
        return (alpha * Wn @ sp.diags(1.0 / (1.0 + alpha * dn))).tocsc()
    raise ValueError(alg)


def ped_ned(W, M, seeds, k, lu=None, lu_t=None, need_ned=True):
    """Top k non-seed nodes by score, with PED and NED for each.

    PED(v) = 1 - (M y)_v / (R y)_v and NED(v) = 1 - sum over seed neighbours u of R_vu / (R y)_v.
    """
    n = W.shape[0]
    A = (sp.identity(n, format="csc") - M).tocsc()
    lu = lu or splu(A)
    y = np.zeros(n)
    y[seeds] = 1.0
    r = lu.solve(y)
    one = M @ y
    scores = r.copy()
    scores[seeds] = -np.inf
    top = np.argsort(-scores, kind="stable")[:k]
    ped = 1.0 - one[top] / r[top]
    out = {"top": top, "score": r[top], "ped": ped}
    if need_ned:
        lu_t = lu_t or splu(A.T.tocsc())
        seed_mask = np.zeros(n, dtype=bool)
        seed_mask[seeds] = True
        Wc = sp.csr_matrix(W)
        ned = np.empty(len(top))
        for j, v in enumerate(top):
            e = np.zeros(n)
            e[v] = 1.0
            row = lu_t.solve(e)
            nbr = Wc.indices[Wc.indptr[v]:Wc.indptr[v + 1]]
            nbr = nbr[seed_mask[nbr]]
            ned[j] = 1.0 - row[nbr].sum() / r[v]
        out["ned"] = ned
    return out


def degree_matched_seeds(W, seeds, rng, n_bins=10):
    """Random seed set with the same count per degree-quantile bin as the true seeds."""
    deg = np.asarray((W > 0).sum(axis=1)).ravel()
    edges = np.unique(np.quantile(deg, np.linspace(0, 1, n_bins + 1)))
    bins = np.clip(np.searchsorted(edges, deg, side="right") - 1, 0, len(edges) - 2)
    out = []
    for b in np.unique(bins[seeds]):
        need = int((bins[seeds] == b).sum())
        pool = np.flatnonzero(bins == b)
        out.append(rng.choice(pool, size=need, replace=False))
    return np.sort(np.concatenate(out))
