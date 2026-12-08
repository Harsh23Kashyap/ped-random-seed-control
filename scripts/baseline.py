"""Baseline: released-output replay on SIGNOR, then PED vs NED on STRING for RWR and RL."""
import json
import os
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.stats import mannwhitneyu

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import ped  # noqa: E402

from prt_path import integrity  # noqa: E402

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def replay_signor():
    W = ped.load_signor()
    alpha = 0.508
    M = ped.one_edge_matrix(W, "rwr", alpha)
    lu = splu((sp.identity(W.shape[0], format="csc") - M).tocsc())
    released = np.load(os.path.join(ped.DATA, "networks/signor-cc/diffusion-mat-rwr-a0_508.npy"), mmap_mode="r")
    cols = list(range(0, W.shape[0], 92))[:50]
    diffs = []
    for c in cols:
        e = np.zeros(W.shape[0])
        e[c] = 1.0
        diffs.append(float(np.abs(lu.solve(e) - released[:, c]).max()))
    return {"columns": cols, "n_columns": len(cols), "max_abs_diff": max(diffs)}


def string_pair(W, seeds, alg, alpha, k=332):
    t = time.time()
    M = ped.one_edge_matrix(W, alg, alpha)
    out = ped.ped_ned(W, M, seeds, k)
    p = mannwhitneyu(out["ped"], out["ned"], alternative="greater").pvalue
    return {
        "alg": alg, "alpha": alpha, "k": k,
        "ped_median": float(np.median(out["ped"])), "ned_median": float(np.median(out["ned"])),
        "ped_ge_ned_all": bool((out["ped"] >= out["ned"] - 1e-12).all()),
        "mwu_greater_p": float(p), "seconds": round(time.time() - t, 2),
        "ped": out["ped"].tolist(), "ned": out["ned"].tolist(), "top": out["top"].tolist(),
    }


def main():
    out_path = os.path.join(PKG, "results/baseline/baseline.json")
    W, nodes = ped.load_string()
    prots, seeds = ped.load_seeds(nodes)
    record = {
        "signor_replay": replay_signor(),
        "string": {"nodes": W.shape[0], "edges": int(W.nnz // 2), "seeds_listed": len(prots), "seeds_in_lcc": int(len(seeds))},
        "pairs": [string_pair(W, seeds, "rwr", 0.49), string_pair(W, seeds, "rl", 1.0)],
    }
    with integrity.open_new(out_path) as f:
        json.dump(record, f, indent=1)
    for p in record["pairs"]:
        print(p["alg"], "PED median", round(p["ped_median"], 4), "NED median", round(p["ned_median"], 4),
              "p", p["mwu_greater_p"], "all PED>=NED", p["ped_ge_ned_all"], "s", p["seconds"])
    print("signor replay", record["signor_replay"]["max_abs_diff"])


if __name__ == "__main__":
    main()
