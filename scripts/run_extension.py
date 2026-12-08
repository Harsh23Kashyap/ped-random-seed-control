"""Sealed runner: true SARS-CoV-2 seeds vs degree-matched random seed sets, median PED of the top 332 on STRING.

Usage: python scripts/run_extension.py <run_dir_name>. Refuses to start if the seal is broken
or the run directory already exists.
"""
import json
import os
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import ped  # noqa: E402

from prt_path import integrity  # noqa: E402

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
K = 332
N_RANDOM = 99
RNG_SEEDS = range(1000, 1000 + N_RANDOM)
SETTINGS = (("rwr", 0.49), ("rl", 1.0))


def seed_neighbour_counts(W, top, seeds):
    mask = np.zeros(W.shape[0], dtype=bool)
    mask[seeds] = True
    Wc = sp.csr_matrix(W)
    return np.array([mask[Wc.indices[Wc.indptr[v]:Wc.indptr[v + 1]]].sum() for v in top])


def seed_internal_edges(W, seeds):
    sub = sp.csr_matrix(W)[seeds][:, seeds]
    return int(sub.nnz // 2)


def summarise(true_med, rand_meds):
    r = np.asarray(rand_meds)
    return {
        "true_median_ped": true_med,
        "random_mean_of_medians": float(r.mean()),
        "random_sd_of_medians": float(r.std(ddof=1)),
        "delta": float(true_med - r.mean()),
        "p_lower": float((1 + (r <= true_med).sum()) / (len(r) + 1)),
        "p_upper": float((1 + (r >= true_med).sum()) / (len(r) + 1)),
    }


def main(run_name):
    broken = integrity.check_seal(PKG)
    if broken:
        sys.exit(f"seal check failed: {broken}")
    run_dir = os.path.join(PKG, "results/runs", run_name)
    if os.path.exists(run_dir):
        sys.exit(f"refusing to overwrite {run_dir}")
    os.makedirs(run_dir)
    progress = os.path.join(run_dir, "progress.jsonl")
    W, nodes = ped.load_string()
    _, seeds = ped.load_seeds(nodes)
    result = {"k": K, "n_random": N_RANDOM, "rng_seeds": [RNG_SEEDS.start, RNG_SEEDS.stop - 1], "settings": {}}
    for alg, alpha in SETTINGS:
        M = ped.one_edge_matrix(W, alg, alpha)
        lu = splu((sp.identity(W.shape[0], format="csc") - M).tocsc())
        t = ped.ped_ned(W, M, seeds, K, lu=lu, need_ned=False)
        true_med = float(np.median(t["ped"]))
        true_nbr = float(seed_neighbour_counts(W, t["top"], seeds).mean())
        meds, nbrs, internal = [], [], []
        for s in RNG_SEEDS:
            rs = ped.degree_matched_seeds(W, seeds, np.random.default_rng(s))
            o = ped.ped_ned(W, M, rs, K, lu=lu, need_ned=False)
            meds.append(float(np.median(o["ped"])))
            nbrs.append(float(seed_neighbour_counts(W, o["top"], rs).mean()))
            internal.append(seed_internal_edges(W, rs))
            integrity.append_progress(progress, {"alg": alg, "rng_seed": s, "median_ped": meds[-1],
                                                 "mean_seed_neighbours": nbrs[-1], "t": time.time()})
        summary = summarise(true_med, meds)
        summary["mechanism"] = {"true_mean_seed_neighbours": true_nbr, "random_mean_seed_neighbours": float(np.mean(nbrs)),
                                "true_seed_internal_edges": seed_internal_edges(W, seeds),
                                "random_mean_seed_internal_edges": float(np.mean(internal))}
        summary["random_medians"] = meds
        result["settings"][alg] = summary
    with integrity.open_new(os.path.join(run_dir, "result.json")) as f:
        json.dump(result, f, indent=1)
    print(json.dumps({a: {k: v for k, v in s.items() if k != "random_medians"} for a, s in result["settings"].items()}, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
