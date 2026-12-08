# Findings

Paper: Tasnina, Crovella, Kasif and Murali, "Provenance Tracing in Network Diffusion Algorithms" (PSB 2026). Question: how much of the median path-based effective diffusion (PED) of the top 332 predictions on STRING comes from the SARS-CoV-2 seed set, beyond what the network and alpha give a degree-matched random seed set?

## Primary result (RWR, alpha 0.49, STRING)

Inconclusive, read as a tie by the sealed analysis plan. The true-seed median PED of the top 332 non-seed predictions was 0.339. The mean of 99 degree-matched random medians was 0.320 (SD 0.015). The difference was 0.0198, just under the 0.02 equivalence margin, and 7 of 99 random medians reached the true median (one-sided p_upper 0.08). The target (difference at least 0.02 and p_upper at most 0.05) was missed on both parts, so the hypothesis is not supported. The difference sits 0.0002 below the margin, so this is not evidence that the seeds have no effect; this run cannot separate them from the network at this alpha. Label: actual local execution, separately implemented local validation, clean rerun.

## Control and secondary result (RL, alpha 1.0, STRING)

The control is the same 99 degree-matched random seed sets (RNG seeds 1000 to 1098, 326 seeds each, 10 degree bins) on the same network, alpha and k. Under RL the true-seed median PED was 0.242 against a random mean of 0.189 (SD 0.011). The difference was 0.052, and 0 of 99 random medians reached the true median (p_upper 0.01, the smallest value 99 sets can give). For RL, the seed set raises the median PED above what degree alone gives. RL at alpha 1.0 is our choice; the paper does not print its per-network RL alpha.

## Mechanism check

The 326 true seeds share 373 edges among themselves, against a random mean of 223.4. Each top prediction has on average 6.14 seed neighbours under the true seeds against 5.43 under random seeds for RWR, and 3.56 against 2.65 for RL. The true seeds are more clustered than degree alone predicts, in the same direction as the PED difference for both algorithms.

## Reproduction of the paper's figure

On STRING (16,315 nodes, 246,086 edges, matching Section 3), we reproduced the Fig. 2a ordering for 2 of the 6 algorithm and network pairs. RWR at alpha 0.49 gave median PED 0.339 and median NED 0.190 (one-sided Mann Whitney U p = 1.5e-21). RL at alpha 1.0 gave 0.242 and 0.079 (p = 3.0e-63). PED was at least NED for 332 of 332 predictions in both pairs, which holds by construction. Against the released SIGNOR RWR matrix, 50 of 4,614 rebuilt columns matched to a maximum absolute difference of 2.9e-15. Label: actual local execution and released-output replay.

## Checks on the result

A separate validator, which imports nothing from the runner, recomputed the random means, SDs, differences and p-values from the 198 logged rows (2 algorithms x 99 sets). It passed 34 of 34 checks and rejected 8 of 8 planted corruptions. A clean rerun in a new run directory matched 1,014 of 1,014 values at a tolerance of 1e-9, with a maximum absolute difference of 0.0 in median PED.

## What failed

- The primary target: difference 0.0198 (needed at least 0.02) and p_upper 0.08 (needed at most 0.05).
- Our first-draft hypothesis pointed the other way (true seeds lower PED). The development slice of 5 random sets per algorithm showed the opposite, and the direction was changed before the seal. IDEAS.md and results/exposure-ledger.md record this.
- The baseline run saved no stdout log and no receipt; its numbers exist only in results/baseline/baseline.json.

## Limits

- STRING only. The BioGRID-Phy and BioGRID-Y2H networks are not in the released Zenodo inputs, so 4 of the 6 Fig. 2a pairs are not reproduced.
- One alpha per algorithm. RL alpha 1.0 lies inside the paper's stated range of 0.94 to 1.33 but is not the authors' value.
- 326 of 333 listed seeds are in the largest connected component.
- PED only; NED was not recomputed for random sets.
- Degree matching uses 10 quantile bins, so seeds within a bin can still differ in degree.
- 99 random sets give a p-value resolution of 0.01.
- The validator did not recompute the true-seed median PED or per-set PED from the network; the clean rerun covers these.

## Unrun

- The 4 BioGRID pairs of Fig. 2a (networks not released).
- Other alpha values, including the authors' balanced RL alpha for STRING.
- A novelty search for later work on null models for PED (quick depth).
