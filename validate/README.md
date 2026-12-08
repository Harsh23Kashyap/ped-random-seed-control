# validate

`validate_extension.py`: a separate validator, standard library only, that imports nothing from src/ or scripts/. It recomputes the random means, SDs, differences and p-values from a run's progress.jsonl, checks seed membership, order and labels, and plants 8 corruptions that it must reject.

Usage from the package folder: `python3 validate/validate_extension.py sealed-1 "$(mktemp -d)/validation.json"`. A bare output name writes results/<name> and refuses to overwrite. The saved record is results/extension-validation.json (34 of 34 checks passed).
