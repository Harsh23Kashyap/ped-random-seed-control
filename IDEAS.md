# Ideas

## Candidates

1. Seed-set null for PED: compare the median PED of the top 332 under the true seeds with degree-matched random seed sets of the same size. Cost: one sparse solve per seed set.
2. Alpha sweep for RWR: median PED of the top 332 across restart probabilities 0.1 to 0.9, to see how much of the effect is set by alpha. Cost: one factorisation per alpha.
3. Path-length cutoff check: the paper truncates diffusion betweenness at 4 edges because longer paths carry little score; measure the share beyond 4 edges per top prediction with M^4 products. Cost: 4 sparse products per seed set.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the source paper itself: Section 4.2 runs degree-preserving and uniform random seed controls for diffusion betweenness, but not for PED or NED. The node-based measure it builds on is from Law et al., as cited in the paper.

## Chosen hypothesis

Candidate 1. First draft, written before the development slice: SARS-CoV-2 interactors are clustered in STRING (Section 4.2 reports that 76% of the top 200 RL betweenness nodes are viral interactors against 38% network-wide), so top predictions would have more seed neighbours and a lower PED than under random seeds.

The development slice (5 degree-matched random sets, RNG seeds 0 to 4) pointed the other way: true-seed median PED 0.339 against a random mean of 0.315 (SD 0.017) for RWR, and 0.242 against 0.190 (SD 0.015) for RL. The registered hypothesis is therefore revised and labelled as informed by those 10 dev values. Mechanism: clustered seeds pass score to each other, so a top prediction receives part of its score along seed to seed to prediction paths of 2 or more edges, which raises PED.

Hypothesis: for RWR at alpha 0.49 on STRING, the true-seed median PED of the top 332 is higher than the mean of 99 degree-matched random medians by at least 0.02, with one-sided empirical p_upper at most 0.05; and the true seed set has more internal seed to seed edges than the random mean. Outcomes that can be told apart: higher by at least 0.02 with p_upper at most 0.05 (supported), difference within plus or minus 0.02 (tie: network-driven), lower by at least 0.02 with p_lower at most 0.05 (contradicts), anything else inconclusive.
