# Paper selection

Speed-first shortlist (Harsh, 1 Dec): at most 2 candidates, take the first that passes the feasibility gate. Gate: verified authorship, open access, released code with a license, public data with a license, CPU-only Apple laptop with free pip tools, a primary experiment under about 15 minutes per run (30 minutes counting the clean rerun), and a scale at which the effect still shows. Candidate 1 passed, so candidate 2 was not evaluated.

## Candidate 1: Provenance Tracing in Network Diffusion Algorithms

- Venue and year: Pacific Symposium on Biocomputing (PSB) 2026, pages 755 to 769 of the proceedings; DOI https://doi.org/10.1142/9789819824755_0055
- Authors: Nure Tasnina (Virginia Tech), Mark Crovella (Dept. of Computer Science, Boston University), Simon Kasif (Boston University), T. M. Murali (Virginia Tech). Crovella is second of 4 authors. Affiliations are as printed on page 1 of the PDF; the author list matches OpenAlex W4417312633 and his own publications page.
- Open access: https://psb.stanford.edu/psb-online/proceedings/psb26/tasnina.pdf (page 1: Open Access chapter under CC BY-NC 4.0)
- Code: https://github.com/n-tasnina/provenance-tracing, commit 50e7a9b5dce2ce9a20304252b6d48d2d6b81ab68 (2025-10-23). LICENSE file read: GNU GPL v3. The bundled src/FastSinkSource has its own LICENSE file, also GPL v3. The bundled k-shortest-paths Java code is Apache 2.0 and is only needed for the top-path experiment (Section 4.3), which is not the one reproduced.
- Data: Zenodo record 10.5281/zenodo.16423355 (concept 10.5281/zenodo.16423354), one file inputs.zip, 136,232,817 bytes, md5 0273b4071a1065a5cecdf213d981e4ca, license field gpl-3.0-or-later. Contents not yet listed (download is recorded as unrun).
- Feasibility gate:
  - Authorship: pass (affiliation and co-authors verified on the PDF).
  - Access: pass (open-access PDF downloaded, sha256 7b98821cd1b4e2c08edf8b5ebfde9cf852a0bc6df8bd4860a08f20234827b43a).
  - Artifact: pass. Python with NumPy, SciPy, pandas and NetworkX. The released environment file is a Linux conda export, so the local environment will be a pip venv with the same libraries; no compile step for the reproduced path.
  - Data: pass, published on Zenodo; no live measurement.
  - Compute fit: pass with a scale choice. The paper inverts dense n x n matrices (Section 5: 24 s inversion and 39 s multiplication for BioGRID-Phy, 17,758 nodes, on a 24-core server). A dense 17,758 x 17,758 float64 matrix is about 2.5 GB, so the local run starts with BioGRID-Y2H (13,185 nodes, about 1.4 GB per dense matrix) and STRING (16,315 nodes); PED and NED for the top k nodes only need the seed columns, which sparse solves give without a dense inverse. Estimated under 15 minutes per network on CPU; this is an estimate, not a measurement.
  - Scale: the effect (PED above NED for the top k = 332 predictions) is reported for every one of 6 algorithm and network pairs, so one network already tests it.
- Primary result to reproduce: Figure 2a, path-based (PED) versus node-based (NED) effective diffusion for the top k predictions, RL and RWR, with the one-sided Mann Whitney U p-values (< 8.08e-10 for all pairs) and the RL STRING median PED of 0.2.
- Substance scores: scientific value 22/30 (a clear claim that NED understates non-local diffusion, testable with a count); centrality 16/25 (Crovella is a middle author on a Murali-lab paper); headroom 15/20 (the alpha choice, seed sets and network choice are open to probing); scale invariance 12/15 (holds across 3 networks in the paper); application and fit 8/10 (released network data, NumPy and SciPy, a score result). Total 73/100.

## Candidate 2: Geometric Hyperbolic Embedding of Metric Graphs Through Graph Decomposition

- Venue and year: SIAM International Conference on Data Mining (SDM) 2026; authors Saloua Naama, Kave Salamatian, Mark Crovella, as listed on https://www.cs.bu.edu/faculty/crovella/list.html
- Not evaluated: candidate 1 passed the gate first. The PDF link on the publications page returned HTTP 404 on 2026-12-02.

## Chosen paper

Chosen paper: Provenance Tracing in Network Diffusion Algorithms (PSB 2026). Winner because it was the first to pass the gate: GPL v3 code, a public Zenodo dataset, a CPU-scale linear-algebra experiment and a count result (fractions of score along multi-edge paths) on released networks.
