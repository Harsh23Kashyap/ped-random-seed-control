# scripts

- `baseline.py`: SIGNOR released-output replay, then PED vs NED on STRING for RWR and RL (writes results/baseline/).
- `dev_power.py`: the development check on 5 random seed sets (RNG seeds 0 to 4), run before the seal.
- `run_extension.py`: the sealed runner, true seeds vs 99 degree-matched random seed sets. Refuses to start if the seal is broken or the run directory exists.
- `launch.py`: runs `run_extension.py` and keeps a gzip receipt in results/receipts/. Usage: `PYTHONPATH=<toolkit> PED_DATA=<fss_inputs> environment/.venv/bin/python -B scripts/launch.py <new_run_name>`.
- `prt_path.py`: puts the toolkit on `sys.path`. It holds this laptop's toolkit path; on another machine set `PYTHONPATH` to the toolkit instead.

`run_extension.py`, `launch.py` and `prt_path.py` are sealed; do not edit.
