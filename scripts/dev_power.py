"""Discriminating-power check on the development slice: 5 degree-matched random seed sets, RNG seeds 0 to 4."""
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


def main():
    W, nodes = ped.load_string()
    _, seeds = ped.load_seeds(nodes)
    rows = []
    for alg, alpha in (("rwr", 0.49), ("rl", 1.0)):
        M = ped.one_edge_matrix(W, alg, alpha)
        lu = splu((sp.identity(W.shape[0], format="csc") - M).tocsc())
        true_med = float(np.median(ped.ped_ned(W, M, seeds, 332, lu=lu, need_ned=False)["ped"]))
        for s in range(5):
            t = time.time()
            rs = ped.degree_matched_seeds(W, seeds, np.random.default_rng(s))
            med = float(np.median(ped.ped_ned(W, M, rs, 332, lu=lu, need_ned=False)["ped"]))
            rows.append({"alg": alg, "rng_seed": s, "true_median": true_med, "random_median": med,
                         "overlap_with_true": int(np.intersect1d(rs, seeds).size), "seconds": round(time.time() - t, 3)})
    with integrity.open_new(os.path.join(PKG, "results/dev/power-check.json")) as f:
        json.dump(rows, f, indent=1)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
