# Feasibility

## Tools

- Python 3.12.13 (uv managed), numpy 2.2.6, scipy 1.15.3, pandas 2.2.3, pytest 8.3.5; uv 0.11.31 on macOS arm64. Lockfile: environment/uv.lock (sha256 05c00025dad87e23b7ddcfd045554fe111e47d0fa3305313e1553efe038dcef8), from environment/pyproject.toml.
- Install commands used: `cd environment && uv lock && uv sync --python 3.12`.
- No upstream code is run. src/ped.py reimplements the PED and NED equations from Sections 2.1 and 2.3 of the paper; the GPL v3 upstream checkout in private/ was read only to confirm the normalisation (RWR: W D^-1 column sums, "full" in the code; RL: D^-1/2 W D^-1/2) and that the code's R is (I - M)^-1.

## Inputs

- Zenodo 10.5281/zenodo.16423355, inputs.zip, 136,232,817 bytes, md5 0273b4071a1065a5cecdf213d981e4ca (matches the record), sha256 88537f17a78eacef45fc13ab5ca4fbb222e803c677a2f5ce256f419585ecfa0d. Stored at cache/datasets/provenance-tracing/, outside the package; the networks and pos-neg folders were extracted there (520 MB).
- Contents relevant here: STRING v11.5 combined score at least 700 (16,527 nodes, 91 components, largest 16,315 nodes and 246,086 edges); SIGNOR (4,614 nodes, 11,721 directed unit edges) with released RWR matrices at alpha 0.508; the seed list pos.txt (333 UniProt IDs, 326 in the STRING component).
- Not in the archive: BioGRID-Phy and BioGRID-Y2H. The annotation .npz under signor-cc holds object arrays that need pickle to load, so it is not loaded; pos.txt gives the same seeds.

## Preflight

- Unit tests: `environment/.venv/bin/python -m pytest -q tests` printed 7 passed (sparse PED and NED equal the dense formulas on a 12-node graph, the RL identity K = diag(c) R, degree matching, runner refusals).
- Timing (actual local execution, through the heavy queue): the baseline took 261 s for RWR and 228 s for RL, almost all in the 332 transposed solves that NED needs. PED alone needs one solve per seed set after one LU factorisation.
- Memory: no dense n x n matrix is built for STRING. The released 4,614 x 4,614 SIGNOR matrix (170 MB) is memory-mapped.
