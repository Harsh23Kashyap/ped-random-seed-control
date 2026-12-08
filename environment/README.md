# Environment

Setup on a fresh macOS or Linux machine with uv installed:

1. `cd environment && uv sync --python 3.12` (installs the pins in uv.lock into environment/.venv).
2. Download the inputs outside the package and check them:
   `mkdir -p <cache>/datasets/provenance-tracing && cd <cache>/datasets/provenance-tracing && curl -L -o inputs.zip "https://zenodo.org/records/16423355/files/inputs.zip?download=1"`, then confirm md5 0273b4071a1065a5cecdf213d981e4ca and sha256 88537f17a78eacef45fc13ab5ca4fbb222e803c677a2f5ce256f419585ecfa0d.
3. `unzip inputs.zip 'fss_inputs/networks/*' 'fss_inputs/pos-neg/*'`.
4. If the cache path differs from the default in src/ped.py, set `PED_DATA=<cache>/datasets/provenance-tracing/fss_inputs`.
5. Tests: `environment/.venv/bin/python -m pytest -q tests`.
