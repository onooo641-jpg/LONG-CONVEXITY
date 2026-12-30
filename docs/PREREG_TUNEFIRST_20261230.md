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
**Go on:** AIFO, funded 0.70% on clean mornings until the first payout (today 1.12%): first year +0.9%, first payout 20 days sooner on average over all histories, 3.3 points more paid within a year. Audacity, funded 1.4% instead of 1.8% on clean mornings until the first payout (its challenge arm, 2.4% every morning, is what it does today): +0.5%, 13 days, 2.0 points.

## Amendment 1 (written after stage 1, before stage 2, declared)
Stage 1 may only stop clear failures. The zero tolerance on the average day is far below its noise (about 10 days at 1,000 histories). CMC with funded 1.0% on clean mornings until the first payout (today 0.75% every morning) had the largest first-year gain of all, +4.4%, and missed only the average day, by less than half a day. It goes on. Stage 2 and its pass rule are unchanged (zero tolerance there too, on 2,000 histories per cell).

## Stage 2 (30 Dec 2026, repeated with identical output, `docs/jx_runs/tunefirst_s2_20261230.txt`); today -> new, 2016-23 slow / 2024-26 slow, average gain over the four cells
| Account | Until the first payout | First-year average | Paid within a year | Gain | Result |
|---|---|---|---|---|---|
| Audacity 2-Step | funded 1.4% instead of 1.8% | 2,574 -> 2,599 / 3,576 -> 3,638 | 59 -> 60% / 75 -> 76% | +0.8%, 9 days, +1.3 points, two years +1.0% | **PASS, small** (nothing worse in any cell; the days come from counting nobody-paid as day 730) |
| AIFO | funded 0.7% instead of 1.12% | 2,728 -> 2,717 / 3,775 -> 3,764 | 64 -> 67% / 81 -> 83% | +0.1%, 17 days, +2.8 points, two years +1.1% | **FAIL**: first-year money 0.3 to 0.4% lower in two cells. A choice for more chance |
| CMC | funded 1.0% on clean mornings instead of 0.75% every morning | 2,841 -> 2,897 / 3,563 -> 3,787 | 67 -> 67% / 81 -> 82% | **+4.0%**, 2 days, +0.1 point, two years +3.2% | **FAIL**: in 2016-23 2 to 3 days later on average and one more point fewer paid by day 60. A choice for more money |

**Reading:** the first accounts are already close to the best for the first year, also with FundingPips as the second try. Nothing here changes the dashboard's table by more than its rounding except CMC's choice. No new settings files; they are made when Jx starts at one of the three. No further size search for the first account.
(Correction of my own text: before stage 2 this page named the wrong present sizes for Audacity and CMC. The runs always used the real ones.)
