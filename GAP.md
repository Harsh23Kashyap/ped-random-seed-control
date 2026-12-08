# Gap

## Demonstrated

Tasnina, Crovella, Kasif and Murali (PSB 2026) split each diffusion score into contributions from paths of every length. For the top 332 non-seed predictions from 332 SARS-CoV-2 interacting human proteins, path-based effective diffusion (PED, the score share carried by paths of 2 or more edges) is greater than node-based effective diffusion (NED, the share from seeds that are not direct neighbours) for RL and RWR on 3 human networks (STRING, BioGRID-Phy, BioGRID-Y2H), one-sided Mann Whitney U p < 8.08e-10 in all 6 pairs. Assumptions: one seed set, alpha chosen by a loss-balancing rule (RWR 0.49, RL 0.94 to 1.33), networks reduced to the largest connected component.

## Reproducible here

STRING and SIGNOR are in the released Zenodo inputs; the two BioGRID networks are not. On STRING (16,315 nodes, 246,086 edges, both counts as printed in Section 3) we reproduced the ordering for RWR (median PED 0.339 vs NED 0.190, p = 1.5e-21) and RL at alpha 1.0 (0.242 vs 0.079, p = 3.0e-63), and matched 50 columns of the released SIGNOR RWR matrix to within 2.9e-15. A sparse LU solve gives PED for a whole seed set in one solve, so many seed sets are cheap on a laptop.

## Weakness

PED is at least NED for every node by construction (BASELINE_FIDELITY.md, Verdict), so the Mann Whitney ordering shows that the gap is non-zero, not that it is large or that it says something about the seed biology. The paper does not ask how much of the median PED comes from the network and alpha alone. A clustered seed set can move PED either way: more seeds next to each top prediction lowers it, while score passed from seed to seed along longer paths raises it. Without a null seed set the reader cannot tell whether a median PED of 0.2 to 0.34 is a property of SARS-CoV-2 interactors or of STRING at that alpha.

## Prior work

Section 4.2 of the paper already uses degree-preserving and uniform random seed sets, but only for the diffusion betweenness enrichment, not for PED. The node-based measure comes from Law et al., which the paper cites; we have not searched later work (quick depth).

## Outcomes

- Useful: the true-seed median PED differs from the degree-matched random distribution (empirical p at most 0.05 and an absolute difference of at least 0.02), with the seed-neighbour mechanism moving in the predicted direction.
- Tie: the difference lies within plus or minus 0.02, so median PED at this alpha mostly reflects the network.
- Failure: the runner cannot reproduce its own baseline numbers for the true seeds, or the random sets cannot be degree-matched.
