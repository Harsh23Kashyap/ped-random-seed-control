# Exposure ledger

What was seen before the seal, so later readers know which numbers could have shaped the design.

- 2026-12-02, baseline (results/baseline/baseline.json): true-seed PED and NED for the top 332 on STRING, RWR alpha 0.49 and RL alpha 1.0. The true-seed median PED (0.339 RWR, 0.242 RL) was seen before the hypothesis was written.
- 2026-12-02, development slice (results/dev/power-check.json): median PED for 5 degree-matched random seed sets per algorithm, RNG seeds 0 to 4. Values seen: RWR random medians 0.309, 0.334, 0.322, 0.320, 0.290 (true 0.339); RL 0.207, 0.204, 0.187, 0.177, 0.173 (true 0.242). They reversed the direction of the first-draft hypothesis (IDEAS.md). These seeds are excluded from the evaluation cohort (RNG seeds 1000 to 1098).
- Not seen: any random seed set with RNG seed 1000 or above.
