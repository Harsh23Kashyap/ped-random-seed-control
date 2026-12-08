# Substance

## What an expert learns

Against 99 degree-matched random seed sets on STRING, the SARS-CoV-2 seeds raise the median PED of the top 332 predictions clearly under RL at alpha 1.0 (0.242 vs 0.189, p_upper 0.01) but not resolvably under RWR at alpha 0.49 (0.339 vs 0.320, p_upper 0.08), so part of the PED values in Fig. 2a reflects the network and alpha rather than the seed biology.

## Strongest objection

The RWR reading rests on a margin of 0.02 that we set ourselves, and the observed difference of 0.0198 falls just under it; a margin of 0.019 would have turned the same numbers from a tie into an inconclusive result under the same plan, since p_upper 0.08 is above 0.05. Degree matching with 10 quantile bins also leaves some degree mismatch within bins, and the RL alpha of 1.0 is ours, not the authors' balanced value, so the RL result may not hold at their setting.

## Auditor verdict

Accept. All 12 claims in claims.json trace to the sealed run, the baseline, the validator or the rerun, and the values match the result files to the shown precision. The package is narrow (STRING only, 2 of 6 Fig. 2a pairs, one RL alpha that is ours), and FINDINGS.md, the site and the email each state those limits, so it is not thin for what it claims: one sealed test with a primary tie and a clear secondary effect.
