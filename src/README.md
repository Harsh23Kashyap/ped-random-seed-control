# src

`ped.py`: PED and NED for RL and RWR, reimplemented from the paper's equations (Sections 2.1 and 2.3). It solves sparse systems on the seed columns instead of forming a dense inverse. Inputs come from `PED_DATA` (the extracted `fss_inputs` folder of the Zenodo inputs). Sealed in results/freeze.json; do not edit.

Tests: `environment/.venv/bin/python -m pytest -q tests` from the package folder.
