# Baseline fidelity

Written on 2026-12-02 before any baseline number was computed. The Verdict section is filled after the run.

## Reported

- Section 4.1 and Figure 2a (page 9) of Tasnina, Crovella, Kasif and Murali, PSB 2026: for the top k = 332 non-seed predictions, path-based effective diffusion (PED) is greater than node-based effective diffusion (NED) for all 6 algorithm and network pairs (RL and RWR on STRING, BioGRID-Phy and BioGRID-Y2H), one-sided Mann Whitney U p < 8.08e-10. The text states one median: PED for RL on STRING is 0.2.
- Released outputs (Zenodo 10.5281/zenodo.16423355, inputs.zip): for SIGNOR (4,614 nodes) and RWR with alpha 0.508, the dense diffusion matrix diffusion-mat-rwr-a0_508.npy and R = (I - M)^-1 as fluid-flow-mat-R-rwr-a0_508.npy.

## Ours

- Released-output replay: rebuild (I - (1 - alpha) W D^-1)^-1 for SIGNOR at alpha 0.508 with sparse LU solves for 50 columns (column indices 0, 92, 184, and so on, every 92nd) and compare with the released matrix. This checks our normalisation and orientation against the authors' code path without a dense inverse.
- STRING baseline (development slice: STRING only, both algorithms): STRING v11.5 combined score at least 700, largest connected component (16,315 nodes, 246,086 edges, matching Section 3), seeds from pos.txt (333 proteins listed, 326 present in the component), k = 332.
- Setting differences: BioGRID-Phy and BioGRID-Y2H are not in the released inputs.zip, so 2 of the 6 pairs are reproduced, not 6. RWR uses alpha 0.49 as stated in Section 2.1. The per-network RL alpha is not printed in the paper (only the range 0.94 to 1.33), so RL uses alpha 1.0, inside that range. 7 of 333 seeds are absent from the component, so the seed count is 326.
- Sparse LU solves replace the dense inverse; this changes rounding only.

## Tolerance

- Replay: maximum absolute difference between our 50 columns and the released columns at most 1e-8. Anything larger means our M differs from the authors' M.
- Ordering: PED median greater than NED median for both STRING pairs, and one-sided Mann Whitney U p < 8.08e-10 for each. This is the reported claim and must hold.
- RL STRING median PED within 0.2 plus or minus 0.05 (the paper prints one decimal place, and our alpha is not the authors'). Outside this band counts as a discrepancy to explain, not a failure of the ordering.

## Verdict

Run on 2026-12-02 with scripts/baseline.py through the toolkit heavy queue; output in results/baseline/baseline.json (actual local execution). The stdout of that run was not saved to a log file; baseline.json holds every number below, and no gzip receipt was written for this run.

- Replay (released-output replay): 50 of 4,614 SIGNOR columns rebuilt; maximum absolute difference 2.9e-15, inside the 1e-8 tolerance. Our RWR M matches the authors' column-normalised (1 - alpha) W D^-1.
- RWR on STRING, alpha 0.49: median PED 0.339, median NED 0.190, one-sided Mann Whitney U p = 1.5e-21. Within tolerance (p < 8.08e-10 and PED median above NED median).
- RL on STRING, alpha 1.0: median PED 0.242, median NED 0.079, p = 3.0e-63. Within tolerance. The median PED of 0.242 lies inside the stated band of 0.15 to 0.25, near its upper edge; the gap from the printed 0.2 may come from our alpha, which is not the authors' value.
- PED was at least NED for 332 of 332 predictions in both pairs (RWR: 2 of 332 with a zero gap). This follows from the definitions: a one-edge path from a seed neighbour u contributes c(v) M_vu, while the node-based count credits that neighbour with all of K_vu, which is at least as large. GAP.md records what this means for the claim.
- Verdict: within tolerance on 2 of the 6 reported pairs; the 4 BioGRID pairs are unrun because their networks are not in the released data.
