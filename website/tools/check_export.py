"""Check a downloaded seed-set comparison against the site's data.json. Exit 0 if every field matches, 1 otherwise."""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_CANDIDATES = [os.path.join(HERE, "..", "dist", "data.json"), os.path.join(HERE, "..", "public", "data.json")]


def load_data():
    for path in DATA_CANDIDATES:
        if os.path.exists(path):
            return json.load(open(path))
    sys.exit("FAIL no data.json next to the checker")


def main(path):
    rec = json.load(open(path))
    data = load_data()
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    problems = []
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data.json does not match its own data_sha256")
    if rec.get("schema") != 1 or rec.get("kind") != "seed-set comparison":
        problems.append("not a seed-set comparison record")
    if rec.get("data_sha256") != data["data_sha256"]:
        problems.append("data_sha256 differs from data.json")
    if rec.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    claim_ids = {c["id"] for c in data["claims"]}
    if not rec.get("claim_ids") or not set(rec["claim_ids"]) <= claim_ids:
        problems.append("claim ids missing or unknown")
    st = data["settings"].get(rec.get("alg"))
    row = next((r for r in (st or {}).get("sets", []) if r["rng_seed"] == rec.get("rng_seed")), None)
    if row is None:
        problems.append("no such algorithm and random set")
    else:
        for key, want in (("set_median_ped", row["median_ped"]), ("set_mean_seed_neighbours", row["mean_seed_neighbours"]),
                          ("true_median_ped", st["true_median_ped"]), ("true_mean_seed_neighbours", st["true_mean_seed_neighbours"])):
            if rec.get(key) != want:
                problems.append(f"{key} differs from data.json")
        if abs(rec.get("true_minus_set", 1e9) - (st["true_median_ped"] - row["median_ped"])) > 1e-12:
            problems.append("true_minus_set is not the difference of the two medians")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
