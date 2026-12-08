# Protocol: does the seed set or the network set the median PED?

## Status at registration

UNRUN; locally frozen on 2026-12-02 by the seal in results/freeze.json. The extension has not been run. Seen before the seal: the true-seed baseline and 5 development random sets per algorithm (results/exposure-ledger.md).

## Question

In Tasnina, Crovella, Kasif and Murali (PSB 2026), how much of the median path-based effective diffusion (PED) of the top 332 predictions on STRING comes from the SARS-CoV-2 seed set, beyond what the network and alpha give any seed set with the same degrees?

## Hypothesis

For RWR at alpha 0.49 on STRING, the true-seed median PED of the top 332 non-seed predictions is higher than the mean of the degree-matched random medians by at least 0.02, with one-sided empirical p_upper at most 0.05. Mechanism: the true seeds are more connected to each other than random seeds, so more of a top prediction's score travels seed to seed to prediction along paths of 2 or more edges. This direction was set after the development slice (IDEAS.md records the reversed first draft).

## Data

Zenodo 10.5281/zenodo.16423355 inputs.zip (sha256 88537f17a78eacef45fc13ab5ca4fbb222e803c677a2f5ce256f419585ecfa0d): STRING v11.5 combined score at least 700, largest connected component, 16,315 nodes and 246,086 edges; seeds from pos-neg/2020-03-sarscov2-human-ppi-ace2/pos.txt, 326 of 333 present in the component.

## Evaluation cohort

99 degree-matched random seed sets, one per RNG seed 1000 to 1098 (numpy default_rng), each with 326 seeds drawn without replacement so that every degree-quantile bin (10 bins) holds as many seeds as the true set. RNG seeds 0 to 4 were the development slice and are excluded. Rule fixed now; no set is dropped after the run.

## Methods

scripts/run_extension.py, run through scripts/launch.py (gzip receipt) and the toolkit heavy queue. For each algorithm (RWR alpha 0.49, RL alpha 1.0): build the one-edge matrix M (src/ped.py), factorise I - M once with sparse LU, compute PED(v) = 1 - (M y)_v / (R y)_v for the top 332 non-seed nodes by score under the true seeds and under each random set, and record the median. Mechanism check: the number of edges among the seeds (true vs random mean) and the mean number of seed neighbours per top prediction.

## Control

Degree-matched random seed sets of the same size on the same network, alpha and k. This is the strongest equally informed null available here: it keeps the degree profile, which drives diffusion scores, and removes only the biology of which proteins were chosen. Section 4.2 of the paper uses the same kind of control for diffusion betweenness.

## Primary endpoint

RWR on STRING: delta = true median PED minus the mean of the 99 random medians, with p_upper = (1 + number of random medians at or above the true median) / 100. Numerical target: delta at least 0.02 and p_upper at most 0.05.

## Analysis plan

- Independent unit: one random seed set (99 units). The true seed set is a single fixed value, not a sample.
- Clustering: none across units; each set is drawn from its own RNG seed.
- Minimum detectable effect and size: dev SD of random medians is 0.017 (RWR, 5 sets). With 99 sets the standard error of the random mean is about 0.0017, so a delta of 0.02 is resolved; the empirical p has resolution 0.01. 99 is the smallest count that gives both a p resolution of 0.01 and a standard error under 0.002 ((0.017 / 0.002)^2 = 73 sets). Each set costs about 0.035 s after factorisation.
- Discordant-pair floor: not applicable (no paired binary outcome); the analogue is that at most 4 of 99 random medians may reach the true median for p_upper at most 0.05.
- Equivalence margin for a tie: absolute delta below 0.02.
- Method: empirical rank p-values, one-sided in each direction; no parametric test.
- Seeds: RNG seeds 1000 to 1098.
- Inconclusive: absolute delta at least 0.02 with p above 0.05 in that direction, or the mechanism check moving opposite to the PED result.

## Secondary measures

- The same endpoint for RL at alpha 1.0.
- Mechanism: true vs random mean of seed to seed edges, and of seed neighbours per top prediction, for both algorithms.

## Costs

Two sparse LU factorisations of a 16,315 node system and 200 triangular solves; under 10 minutes of CPU on this laptop by the baseline timings (the baseline's 261 s was mostly 332 NED solves, which this runner does not do). No downloads beyond the cached inputs.zip.

## Rerun tolerance

The computation is deterministic given the RNG seeds. A clean rerun must match every random median and the true median to within 1e-9 absolute.

## Failure handling

If the seal check fails or the run directory exists, the runner exits without writing. A failed or timed out run keeps its directory, progress.jsonl and receipt; a correction goes in AMENDMENT-1.md with a new run directory name, never by editing a sealed file.

## Validation scope

Covers STRING only, at one alpha per algorithm (RL alpha 1.0 is ours, not the paper's balanced value), with PED only. BioGRID-Phy and BioGRID-Y2H are absent from the released data. NED is not recomputed for random sets. Degree matching uses 10 quantile bins, so seeds within a bin can still differ in degree.

## Unrun

- The extension itself: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/launch.py sealed-1`
- The 4 BioGRID pairs of Figure 2a (networks not released in inputs.zip).
- A novelty search (quick depth).
