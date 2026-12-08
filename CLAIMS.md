# Claims

Every sentence and number intended for the site or the email. Evidence pointers are relative to the package root; claims.json holds the same list with display values.

## C1

For RWR at alpha 0.49 on STRING, the true-seed median PED of the top 332 predictions was 0.339 against a mean of 0.320 (SD 0.015) over 99 degree-matched random seed sets.

- Label: actual local execution
- Evidence: results/runs/sealed-1/result.json#/settings/rwr/true_median_ped, results/runs/sealed-1/result.json#/settings/rwr/random_mean_of_medians, results/runs/sealed-1/result.json#/settings/rwr/random_sd_of_medians, PROTOCOL.md#Evaluation cohort
- Display values: 0.49, 0.339, 0.320, 0.015, 99, 332

## C2

The difference was 0.0198, under the 0.02 equivalence margin, and 7 of 99 random medians reached the true median (p_upper 0.08), so the sealed plan reads it as a tie and the hypothesis is not supported.

- Label: separately implemented local validation
- Evidence: results/runs/sealed-1/result.json#/settings/rwr/delta, results/runs/sealed-1/result.json#/settings/rwr/p_upper, results/extension-validation.json#/recomputed, PROTOCOL.md#Analysis plan
- Display values: 0.0198, 0.02, 7, 99, 0.08

## C3

Because the difference sits 0.0002 below the margin, the run cannot separate the seed effect from the network at this alpha; it does not show the seeds have no effect.

- Label: separately implemented local validation
- Evidence: results/runs/sealed-1/result.json#/settings/rwr/delta, PROTOCOL.md#Analysis plan
- Display values: 0.0002

## C4

For RL at alpha 1.0, the true-seed median PED was 0.242 against a random mean of 0.189 (SD 0.011), a difference of 0.052, with 0 of 99 random medians at or above it (p_upper 0.01).

- Label: actual local execution
- Evidence: results/runs/sealed-1/result.json#/settings/rl/true_median_ped, results/runs/sealed-1/result.json#/settings/rl/random_mean_of_medians, results/runs/sealed-1/result.json#/settings/rl/random_sd_of_medians, results/runs/sealed-1/result.json#/settings/rl/delta, results/runs/sealed-1/result.json#/settings/rl/p_upper
- Display values: 1.0, 0.242, 0.189, 0.011, 0.052, 0, 99, 0.01

## C5

The 326 true seeds share 373 edges among themselves against a random mean of 223.4, and each top prediction has 6.14 seed neighbours against 5.43 for RWR and 3.56 against 2.65 for RL.

- Label: actual local execution
- Evidence: results/runs/sealed-1/result.json#/settings/rwr/mechanism, results/runs/sealed-1/result.json#/settings/rl/mechanism
- Display values: 326, 373, 223.4, 6.14, 5.43, 3.56, 2.65

## C6

On STRING (16,315 nodes, 246,086 edges) we reproduced the Fig. 2a ordering for 2 of 6 pairs: RWR median PED 0.339 vs NED 0.190 (p = 1.5e-21) and RL 0.242 vs 0.079 (p = 3.0e-63).

- Label: actual local execution
- Evidence: results/baseline/baseline.json#/string, results/baseline/baseline.json#/pairs, BASELINE_FIDELITY.md#Verdict
- Display values: 16,315, 246,086, 2, 6, 0.339, 0.190, 1.5e-21, 0.242, 0.079, 3.0e-63

## C7

PED was at least NED for 332 of 332 predictions in both pairs, which holds by construction.

- Label: actual local execution
- Evidence: results/baseline/baseline.json#/pairs, BASELINE_FIDELITY.md#Verdict
- Display values: 332

## C8

50 of 4,614 rebuilt SIGNOR RWR columns matched the released matrix to a maximum absolute difference of 2.9e-15.

- Label: released-output replay
- Evidence: results/baseline/baseline.json#/signor_replay/max_abs_diff, results/baseline/baseline.json#/signor_replay/n_columns
- Display values: 50, 4,614, 2.9e-15

## C9

A separate validator recomputed the statistics from 198 logged rows, passed 34 of 34 checks and rejected 8 of 8 planted corruptions.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/checks, results/extension-validation.json#/corruption_tests
- Display values: 198, 34, 8

## C10

A clean rerun matched 1,014 of 1,014 values at a tolerance of 1e-9, with a maximum absolute difference of 0.0 in median PED.

- Label: clean rerun
- Evidence: results/rerun.json#/n_values_compared, results/rerun.json#/max_abs_diff_median_ped
- Display values: 1,014, 1e-9, 0.0

## C11

BioGRID-Phy and BioGRID-Y2H are not in the released inputs, so 4 of the 6 Fig. 2a pairs are unrun.

- Label: unrun
- Evidence: BASELINE_FIDELITY.md#Ours, PROTOCOL.md#Unrun
- Display values: 4, 6

## C12

RL uses alpha 1.0, inside the paper's stated range of 0.94 to 1.33 but not the authors' value, and 326 of 333 listed seeds are in the largest connected component.

- Label: actual local execution
- Evidence: BASELINE_FIDELITY.md#Ours, results/baseline/baseline.json#/string
- Display values: 1.0, 0.94, 1.33, 326, 333

