"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    result = json.load(open(os.path.join(PKG, "results", "runs", "sealed-1", "result.json")))
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "runs", "sealed-1", "progress.jsonl")) if line.strip()]
    data["settings"] = {}
    for alg in ("rwr", "rl"):
        st = result["settings"][alg]
        sets = [{"rng_seed": r["rng_seed"], "median_ped": r["median_ped"], "mean_seed_neighbours": r["mean_seed_neighbours"]} for r in rows if r["alg"] == alg]
        assert len(sets) == result["n_random"], f"{alg}: {len(sets)} sets"
        data["settings"][alg] = {
            "true_median_ped": st["true_median_ped"],
            "random_mean_of_medians": st["random_mean_of_medians"],
            "true_mean_seed_neighbours": st["mechanism"]["true_mean_seed_neighbours"],
            "random_mean_seed_neighbours": st["mechanism"]["random_mean_seed_neighbours"],
            "sets": sets,
        }
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
