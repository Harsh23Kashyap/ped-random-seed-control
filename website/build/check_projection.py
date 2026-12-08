"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    result = json.load(open(os.path.join(PKG, "results", "runs", "sealed-1", "result.json")))
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "runs", "sealed-1", "progress.jsonl")) if line.strip()]
    for alg in ("rwr", "rl"):
        got, st = data["settings"][alg], result["settings"][alg]
        for key, want in (("true_median_ped", st["true_median_ped"]), ("random_mean_of_medians", st["random_mean_of_medians"]),
                          ("true_mean_seed_neighbours", st["mechanism"]["true_mean_seed_neighbours"]),
                          ("random_mean_seed_neighbours", st["mechanism"]["random_mean_seed_neighbours"])):
            if got[key] != want:
                problems.append(f"{alg} {key} differs from result.json")
        want_sets = [(r["rng_seed"], r["median_ped"], r["mean_seed_neighbours"]) for r in rows if r["alg"] == alg]
        got_sets = [(s["rng_seed"], s["median_ped"], s["mean_seed_neighbours"]) for s in got["sets"]]
        if got_sets != want_sets:
            problems.append(f"{alg} sets differ from progress.jsonl")
        medians = [s["median_ped"] for s in got["sets"]]
        if medians != st["random_medians"]:
            problems.append(f"{alg} set medians differ from result.json random_medians")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
