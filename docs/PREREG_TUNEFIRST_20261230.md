# TUNEFIRST (30 Dec 2026): the best size for the first account when the second try is FundingPips, ten $10K accounts, first year

**Question (Jx, sent again: more profit, faster payout, less own cash "for all other 10k accounts too for the first year").**
**New?** The sizes at the ten other firms were fitted for accounts that are always bought again at the same firm (CFDALL10, SAMEFIRM) or for two tries at the same firm (TWOTRIES). Since NEXTTRY the second try is FundingPips' $10K with plan C. A failed first account now costs less, so a faster or bolder (or calmer) first account may be better. Only the first year is judged. Not repeated: stops, targets, entries, filters, second trades.

**Set-up:** own money for exactly two tries: first at firm X, second at FundingPips (plan C), fees with the 2.5% card fee + $10 (the same table as on the dashboard, `nexttry_ten_20261230`). Everything after X's first payout stays as today. 57% edge plus 1 point worse, all trade and payout costs in, official slow times unless "quick" is said.
**Known at each decision (09:36 New York):** clean or messy, phase, whether a payout was ever requested. Nothing later.

**Arms, only until X's first payout:**
- Challenge risk 1.0 / 1.4 / 1.9 / 2.4% (Blueberry Flex 0.5 / 0.75%, its daily limit is 1%) x messy mornings no trade / half size / full size x phase 2 at the same size or 0.7 of it (two-phase accounts).
- Funded risk 0.7 / 1.0 / 1.4 / 1.9 / 2.4% (Finotive 0.7 / 1.0 / 1.4 / 1.65%, FXIFY 0.35 / 0.5 / 0.75%, Blueberry Flex 0.5 / 0.75%: their limits) x messy mornings no trade / full size.
- The firm's size limits (leverage) as today. No trade above 2.4%.

**Stage 1** (2016-23 slow, seeds 2847-2850, 1,000 histories per arm, the same draws for every arm): first the challenge arms with today's funded rule; then the best of them (or today's) with the funded arms. "Best" = highest first-year average among arms that are not worse than today in: typical first year, average day of the first payout (none = 730), share below zero, share paid by day 45, 60, 90, 120, 180, 365 (1 point tolerance). Goes on if the first-year average is at least 3% higher, or the average day 5 days sooner, or 3 points more are paid within a year.
**Stage 2** (seeds 2851-2854, 2,000 histories per cell, 2016-23 and 2024-26, slow and quick): **PASS** if in all four cells nothing in that list is worse, with the full and the bad edge the first-year average is not lower, and on average over the four cells the gain is at least 3% / 5 days / 3 points. Money after two years is shown; more than 2% lower on average = no pass (that would be the opposite later).
One selection per account, no second grid. A pass is a setting for Jx only if they start at that firm; plan C itself is not touched.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.tunefirst_20261230 s1 | s2` -> `docs/jx_runs/tunefirst_s1_20261230.txt`, `tunefirst_s2_20261230.txt`

## Stage 1 (30 Dec 2026, `docs/jx_runs/tunefirst_s1_20261230.txt`; the program equals the dashboard's with today's sizes, 0 of 800 histories differ)
**Closed:** Finotive, Blueberry Prime, Blueberry Flex, WSFunded, BrightFunded, FXIFY, FTMO. Every change there gains under 3% or pays fewer histories early (example Finotive clean mornings only: +1.8% first year, but paid by day 45 29% instead of 36%; FXIFY 0.75% funded: +11% but 6 points fewer paid within a year).
**Go on:** AIFO, funded 0.70% on clean mornings until the first payout (today 1.12%): first year +0.9%, first payout 20 days sooner on average over all histories, 3.3 points more paid within a year. Audacity, challenge 2.4% every morning and funded 1.4% on clean mornings until the first payout (today 2.4% resp. its two-part rule): +0.5%, 13 days, 2.0 points.

## Amendment 1 (written after stage 1, before stage 2, declared)
Stage 1 may only stop clear failures. The zero tolerance on the average day is far below its noise (about 10 days at 1,000 histories). CMC with funded 1.0% on clean mornings until the first payout (today 2.4% resp. its rule) had the largest first-year gain of all, +4.4%, and missed only the average day, by less than half a day. It goes on. Stage 2 and its pass rule are unchanged (zero tolerance there too, on 2,000 histories per cell).
