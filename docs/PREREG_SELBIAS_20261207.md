# PREREG SELBIAS (2026-12-07): how much of W's 2024–26 result is selection luck?

## Question
W was picked from 1,000 settings (#868) by its 2016–23 result. Does ranking settings on 2016–23 predict their 2024–26
result at all, and what 2024–26 result should we expect from a setting picked that way (rather than W's own figure)?

## Data
The 1,000 cached #868 results (`data/cache/combo868/*.json`): $/yr per window (SEARCH 2016–20, VALIDATE 2021–23,
HOLDOUT 2024-01..2026-10) for Lucid and Topstep, $1,300 risk, pre-AUDITW model (touch fills, scaled). Used for
relative comparison only; the corrected AUDITW figures stay the money figures. No new simulation.
Caveat: #868 sampled non-uniformly (random, prior, guided, refine, explore), so the population is denser near good
settings than a uniform grid.

## When each input is known
- Rank score S = min over firms of (SEARCH + VALIDATE) $/yr: known at the end of 2023 (as #868 ranked).
- Outcome H = min over firms of HOLDOUT $/yr: known only after 2026-10. Never used to rank.

## Exact rule
1. Spearman rank correlation between S and H over all 1,000, with its p-value.
2. Median H of: all 1,000; top 5% by S (50); top 1% by S (10).
3. W's H and its percentile among the top 5% and among all.
4. **Selection haircut** = 1 − (median H of the top 5% by S) / W's H, per firm (HOLDOUT, that firm's own value).
   Applied to W's corrected strict HOLDOUT (AUDITW: Lucid $14,531, Topstep $10,210) as the "expected if picked
   this way" figure.

## Pass criteria ("ranking on 2016–23 carries information")
Both: Spearman > 0 with p < 0.01, and median H of the top 5% > median H of all 1,000.

## Decision (fixed now)
- Reported either way; W stays recommended unless the haircut corrected HOLDOUT falls below his original at $1,300
  (corrected strict HOLDOUT: Lucid $9,583, Topstep $5,349) on either firm. Then it is flagged to Jx as "W's edge over
  his original is within selection luck".
- If the ranking carries no information, planning figures use the top-5% median, not W's own.

Command: `uv run python -m scripts.selbias_20261207 | tee docs/jx_runs/selbias_20261207.txt`

## Result (2026-12-07): PASS; W stays, plan on the haircut figures
- **Ranking on 2016–23 does predict 2024–26:** Spearman 0.52 (p ≈ 6e-61). Median 2024–26 result: all 1,000 settings
  $9,195/yr; top 5% $14,272; top 1% $14,362 (min over firms, pre-AUDITW model).
- **W was lucky within the top group:** rank 3 of 1,000 by 2016–23, but its 2024–26 result is at the 94th percentile of the
  top 5%. Haircut: 22% (Lucid), 25% (Topstep).
- **Expected figures for a setting picked this way (corrected strict HOLDOUT × (1 − haircut)):** Lucid **$11,385/yr**,
  Topstep **$7,643/yr**. Both stay above his original at $1,300 ($9,583 / $5,349), so no flag.
- Output: `docs/jx_runs/selbias_20261207.txt` (re-run identical).
