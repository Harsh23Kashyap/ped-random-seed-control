# tests

`test_ped.py`: 8 unit tests: sparse PED and NED against a dense computation for RL and RWR, the RL contribution identity that links the code's PED to the paper's formula, degree-matched sampling, p-values, seed internal edges, and the runner's refusal to start on a broken seal or an existing run directory. No downloaded data needed.

Run from the package folder: `environment/.venv/bin/python -m pytest -q tests` (8 tests passed on 2026-12-02).
