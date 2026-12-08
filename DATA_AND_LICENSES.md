# Data and licenses

## Our code

src/, scripts/, tests/, validate/ and website/ (excluding node_modules/ and the build tools) are MIT licensed (LICENSE). The code was written from the paper's equations; no upstream file is copied.

## Input data

- Source: Zenodo record 10.5281/zenodo.16423355, file inputs.zip (https://zenodo.org/records/16423355/files/inputs.zip?download=1), released with the paper's code.
- License: gpl-3.0-or-later, as stated on the record.
- Checks: md5 0273b4071a1065a5cecdf213d981e4ca, sha256 88537f17a78eacef45fc13ab5ca4fbb222e803c677a2f5ce256f419585ecfa0d.
- Used: the folders fss_inputs/networks and fss_inputs/pos-neg, which the code reads. Extracted size about 520 MB.
- Not redistributed. The package and site hold only values computed from it (medians, means, SDs, p-values, counts and per-set summaries in results/ and website data).
- Not available: the BioGRID-Phy and BioGRID-Y2H networks are not in inputs.zip.

## Upstream code

https://github.com/n-tasnina/provenance-tracing at commit 50e7a9b5dce2ce9a20304252b6d48d2d6b81ab68, GNU GPL v3. Read to confirm definitions only; not included in this package's public files.

## Paper

N. Tasnina, M. Crovella, S. Kasif and T. M. Murali, "Provenance Tracing in Network Diffusion Algorithms", Pacific Symposium on Biocomputing 2026, CC BY-NC 4.0 (stated on its page 1). Cited, not copied; see SOURCES.md for links.

## Build tools

Vite (MIT) and TypeScript (Apache 2.0), dev dependencies of website/ only.
