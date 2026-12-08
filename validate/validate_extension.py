"""Independent validator for a sealed extension run.

Usage: python3 validate/validate_extension.py <run_dir_name> <output_name>
Reads results/runs/<run>/result.json, results/runs/<run>/progress.jsonl and
results/extension-run.json, recomputes every summary number from the per-set
rows with the definitions in PROTOCOL.md, and writes results/<output_name>.
Standard library only; imports nothing from src/ or scripts/.
"""
import copy
import hashlib
import json
import math
import os
import statistics
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEDS = list(range(1000, 1099))
ALGS = ("rwr", "rl")
K = 332
TOL = 1e-12


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def close(a, b, tol=TOL):
    return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) <= tol


def check(result, rows, ext):
    """Return (checks, recomputed). Each check is {name, ok, detail}."""
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    add("k is 332", result.get("k") == K, f"k={result.get('k')}")
    add("n_random is 99", result.get("n_random") == 99, f"n_random={result.get('n_random')}")
    add("rng seed range is 1000 to 1098", result.get("rng_seeds") == [1000, 1098], str(result.get("rng_seeds")))
    add("progress has 198 rows", len(rows) == 2 * len(SEEDS), f"{len(rows)} rows")
    add("only rwr and rl labels", {r.get("alg") for r in rows} == set(ALGS), str(sorted({str(r.get('alg')) for r in rows})))

    recomputed = {}
    for alg in ALGS:
        s = result.get("settings", {}).get(alg, {})
        mine = [r for r in rows if r.get("alg") == alg]
        seeds = [r.get("rng_seed") for r in mine]
        add(f"{alg}: rng seeds are exactly 1000 to 1098, no repeats", sorted(seeds) == SEEDS,
            f"{len(seeds)} rows, {len(set(seeds))} distinct")
        add(f"{alg}: no development seed (0 to 4)", not any(x in range(0, 5) for x in seeds))
        by_seed = {r.get("rng_seed"): r for r in mine}
        meds = [by_seed[x]["median_ped"] for x in SEEDS if x in by_seed]
        reported = s.get("random_medians", [])
        add(f"{alg}: random_medians equal progress rows in rng seed order",
            len(meds) == len(reported) == 99 and all(a == b for a, b in zip(meds, reported)),
            f"{sum(a != b for a, b in zip(meds, reported))} positions differ")
        add(f"{alg}: every median PED within [0, 1]", all(0.0 <= m <= 1.0 for m in meds + [s.get("true_median_ped", -1)]))
        if len(meds) < 2:
            continue
        true_med = s.get("true_median_ped")
        mean = statistics.fmean(meds)
        sd = statistics.stdev(meds)
        delta = true_med - mean
        n = len(meds)
        at_or_above = sum(m >= true_med for m in meds)
        at_or_below = sum(m <= true_med for m in meds)
        ties = sum(m == true_med for m in meds)
        p_upper = (1 + at_or_above) / (n + 1)
        p_lower = (1 + at_or_below) / (n + 1)
        nb = statistics.fmean([by_seed[x]["mean_seed_neighbours"] for x in SEEDS if x in by_seed])
        recomputed[alg] = {"true_median_ped": true_med, "random_mean_of_medians": mean, "random_sd_of_medians": sd,
                           "delta": delta, "p_upper": p_upper, "p_lower": p_lower,
                           "random_medians_at_or_above_true": at_or_above,
                           "random_mean_seed_neighbours": nb}
        add(f"{alg}: random mean of medians", close(mean, s.get("random_mean_of_medians")), f"{mean} vs {s.get('random_mean_of_medians')}")
        add(f"{alg}: random SD of medians (n-1)", close(sd, s.get("random_sd_of_medians")), f"{sd} vs {s.get('random_sd_of_medians')}")
        add(f"{alg}: delta = true median - random mean", close(delta, s.get("delta")), f"{delta} vs {s.get('delta')}")
        add(f"{alg}: p_upper = (1 + count >= true) / 100", close(p_upper, s.get("p_upper")), f"{at_or_above} of {n}; {p_upper} vs {s.get('p_upper')}")
        add(f"{alg}: p_lower = (1 + count <= true) / 100", close(p_lower, s.get("p_lower")), f"{at_or_below} of {n}; {p_lower} vs {s.get('p_lower')}")
        add(f"{alg}: identity p_upper + p_lower = (2 + n + ties) / (n + 1)",
            close(s.get("p_upper", 0) + s.get("p_lower", 0), (2 + n + ties) / (n + 1)), f"ties={ties}")
        mech = s.get("mechanism", {})
        add(f"{alg}: random mean seed neighbours", close(nb, mech.get("random_mean_seed_neighbours"), 1e-9),
            f"{nb} vs {mech.get('random_mean_seed_neighbours')}")

    rwr, rl = result.get("settings", {}).get("rwr", {}), result.get("settings", {}).get("rl", {})
    m1, m2 = rwr.get("mechanism", {}), rl.get("mechanism", {})
    add("seed internal edges identical across algorithms (same seed sets)",
        m1.get("true_seed_internal_edges") == m2.get("true_seed_internal_edges")
        and m1.get("random_mean_seed_internal_edges") == m2.get("random_mean_seed_internal_edges"))
    add("true seeds have more internal edges than random mean",
        (m1.get("true_seed_internal_edges") or 0) > (m1.get("random_mean_seed_internal_edges") or 0))

    if "rwr" in recomputed and ext is not None:
        pe = ext.get("primary_endpoint", {})
        r = recomputed["rwr"]
        target = r["delta"] >= 0.02 and r["p_upper"] <= 0.05
        tie = abs(r["delta"]) < 0.02
        add("primary endpoint delta matches extension-run.json", close(r["delta"], pe.get("delta")), f"{r['delta']} vs {pe.get('delta')}")
        add("primary endpoint p_upper matches extension-run.json", close(r["p_upper"], pe.get("p_upper")), f"{r['p_upper']} vs {pe.get('p_upper')}")
        add("target_met agrees with the protocol target", pe.get("target_met") is target, f"recomputed {target}, reported {pe.get('target_met')}")
        add("tie reading agrees with the 0.02 equivalence margin", tie == ("tie" in str(pe.get("protocol_reading", ""))),
            f"|delta|={abs(r['delta']):.6f}")
    return out, recomputed


def corruptions(result, rows, ext):
    tests = []

    def rejected(name, res, rws, ex=ext):
        checks, _ = check(res, rws, ex)
        tests.append({"name": name, "rejected": not all(c["ok"] for c in checks)})

    r = copy.deepcopy(result)
    r["settings"]["rwr"]["random_medians"] = list(reversed(r["settings"]["rwr"]["random_medians"]))
    rejected("reorder: rwr random_medians reversed against rng seed order", r, rows)

    w = copy.deepcopy(rows)
    i, j = 0, 1
    w[i]["median_ped"], w[j]["median_ped"] = w[j]["median_ped"], w[i]["median_ped"]
    rejected("reorder: two progress rows swap their median PED", result, w)

    w = copy.deepcopy(rows)
    w[5]["median_ped"] += 1e-6
    rejected("score change: one rwr progress median raised by 1e-6", result, w)

    r = copy.deepcopy(result)
    r["settings"]["rwr"]["true_median_ped"] += 0.001
    rejected("score change: true rwr median raised by 0.001", r, rows)

    w = copy.deepcopy(rows)
    w[10]["rng_seed"] = 3
    rejected("membership change: one rwr set replaced by development seed 3", result, w)

    w = copy.deepcopy(rows)[:-1]
    rejected("membership change: last rl set dropped", result, w)

    w = copy.deepcopy(rows)
    w[0]["alg"] = "rl"
    rejected("label flip: first rwr row labelled rl", result, w)

    e = copy.deepcopy(ext)
    e["primary_endpoint"]["target_met"] = True
    rejected("label flip: primary target_met set to true", result, rows, e)
    return tests


def main(run, out_name):
    rdir = os.path.join(PKG, "results", "runs", run)
    res_path = os.path.join(rdir, "result.json")
    prog_path = os.path.join(rdir, "progress.jsonl")
    ext_path = os.path.join(PKG, "results", "extension-run.json")
    with open(res_path) as f:
        result = json.load(f)
    with open(prog_path) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    ext = None
    if run == "sealed-1":
        with open(ext_path) as f:
            ext = json.load(f)
    checks, recomputed = check(result, rows, ext)
    receipt = os.path.join(PKG, "results", "receipts", f"{run}.json.gz")
    checks.append({"name": "gzip receipt exists for the run", "ok": os.path.exists(receipt), "detail": os.path.relpath(receipt, PKG)})
    tests = corruptions(result, rows, ext if ext is not None else {"primary_endpoint": {}})
    inputs = {os.path.relpath(p, PKG): sha256(p) for p in (res_path, prog_path) + ((ext_path,) if ext else ())}
    if os.path.exists(receipt):
        inputs[os.path.relpath(receipt, PKG)] = sha256(receipt)
    record = {
        "validator": "validate/validate_extension.py",
        "inputs": inputs,
        "passed": all(c["ok"] for c in checks) and all(t["rejected"] for t in tests),
        "checks": checks,
        "corruption_tests": tests,
        "recomputed": {"primary_endpoint": recomputed.get("rwr", {}).get("delta"), "settings": recomputed},
        "not_recomputed": ["true_median_ped for each algorithm (not logged per set; taken from result.json)",
                           "per-set PED from the network (needs the sparse solves; covered by the clean rerun instead)"],
    }
    out = os.path.join(PKG, "results", out_name)
    with open(out, "x") as f:
        json.dump(record, f, indent=1)
    bad = [c["name"] for c in checks if not c["ok"]] + [t["name"] for t in tests if not t["rejected"]]
    print(f"passed={record['passed']} checks={len(checks)} corruption_tests={len(tests)} failures={bad}")
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
