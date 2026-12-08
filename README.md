# A degree-matched random seed control for path-based effective diffusion

An independent study of "Provenance Tracing in Network Diffusion Algorithms" (Tasnina, Crovella, Kasif and Murali, PSB 2026). We rebuilt the paper's PED measure for regularized Laplacian (RL) and random walk with restart (RWR) on the STRING network, reproduced part of its Fig. 2a, and then tested one question the paper does not test.

## Question

How much of the median PED of the top 332 non-seed predictions on STRING comes from the SARS-CoV-2 seed set, beyond what the network and alpha give a degree-matched random seed set?

## Finding

- Primary, RWR at alpha 0.49: the true-seed median PED was 0.339 against a mean of 0.320 (SD 0.015) over 99 degree-matched random seed sets. The difference, 0.0198, sits just under the 0.02 margin set before the run, and 7 of 99 random medians reached the true median (p_upper 0.08). The target was missed on both parts, so the hypothesis is not supported. This run cannot separate the seeds from the network at this alpha; it does not show that the seeds have no effect.
- Secondary, RL at alpha 1.0: 0.242 against a random mean of 0.189 (SD 0.011); 0 of 99 random medians reached the true median (p_upper 0.01, the smallest value 99 sets allow).
- Control: the same 99 random seed sets (RNG seeds 1000 to 1098, 326 seeds each, matched over 10 degree bins) on the same network, alpha and k.
- Mechanism: the 326 true seeds share 373 edges among themselves, against a random mean of 223.4.

Main limit: STRING only, one alpha per algorithm, and RL alpha 1.0 is our choice (the paper gives a range of 0.94 to 1.33, not a per-network value).

## What was reproduced, extended and built

- Reproduced (actual local execution): the PED over NED ordering of Fig. 2a for 2 of 6 algorithm and network pairs. RWR median PED 0.339 vs NED 0.190 (one-sided Mann Whitney U p = 1.5e-21); RL 0.242 vs 0.079 (p = 3.0e-63). Released-output replay: 50 of 4,614 rebuilt SIGNOR RWR columns matched the released matrix to 2.9e-15. The BioGRID networks are not in the released inputs, so the other 4 pairs are unrun.
- Extended and measured: the random seed control above, sealed in PROTOCOL.md before the run (results/freeze.json), with a separate validator (34 of 34 checks passed, 8 of 8 planted corruptions rejected) and a clean rerun (1,014 of 1,014 values matched at 1e-9).
- Application: a static site where you choose RWR or RL, pick one of the 99 random seed sets by its RNG seed or by clicking its dot, compare it with the true seeds, and download a JSON record that website/tools/check_export.py checks against the site's data.

## Install and run

Python (uv, Python 3.12):

```
cd environment && uv sync --python 3.12 && cd ..
environment/.venv/bin/python -m pytest -q tests
```

Inputs: download inputs.zip from Zenodo record 10.5281/zenodo.16423355 outside this folder and check it as environment/README.md describes, then set `PED_DATA` to the extracted `fss_inputs` folder.

Validator on the saved run, and the rerun (the runner imports the project toolkit `prt`, so put it on `PYTHONPATH`):

```
python3 validate/validate_extension.py sealed-1 "$(mktemp -d)/validation.json"
PYTHONPATH=<toolkit> PED_DATA=<fss_inputs> environment/.venv/bin/python -B scripts/launch.py <new_run_name>
```

Site:

```
cd website && npm ci && npm run build && npm run check
npm run preview
```

## Evidence labels

actual local execution (baseline, extension run), released-output replay (SIGNOR columns), locally frozen (PROTOCOL.md seal), separately implemented local validation (validate/), clean rerun (results/rerun.json), locally QA checked (site, 40 of 40 checks), awaiting deployment (hosted site).

## Limits

STRING only; one alpha per algorithm; the 0.02 margin is ours; 326 of 333 listed seeds lie in the largest connected component; 10 quantile degree bins leave some mismatch within a bin; NED was not recomputed for random sets; 99 sets give a p-value resolution of 0.01. FINDINGS.md lists every limit and unrun item.

## Licenses and credits

Our code is MIT (LICENSE). The upstream provenance tracing code (GPL v3) was read to confirm definitions and is not included. Input data from Zenodo (gpl-3.0-or-later) is not redistributed. See DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

Built by Harsh Kashyap.

An independent study of "Provenance Tracing in Network Diffusion Algorithms"; not affiliated with or endorsed by its authors.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
