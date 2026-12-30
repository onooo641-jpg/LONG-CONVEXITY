# SMALLFIRST (30 Dec 2026): plan C with a $5K account until the first payout, $10K afterwards

**Jx:** more profit, sooner payout, less own money for plan C in the first year.
**New?** CFDFIVE (24 Dec) tried a $5K as the first step of a plan with many firms, 1.5% risk and an estimated price. Never tested: inside plan C (one account at a time, clean mornings only until the first payout, $154).
**Price:** 1-Step Flex with the 2% daily limit: $5K **$52**, $10K $77 (third-party list 52 / 77 / 192 / 269 / 529; its $77 and $529 equal the prices used so far). Reset 12% off once per purchase: $45.76 and $67.76.
**Expected before running** (from the one-try table: 48.4% a try): three tries give 86% against 73% for two; but every payout of the first funded account is half as big. Likely less money on average, so the outcome is open only for the middle and for the share of losing years.

**Arms** (own money with the 2.5% card fee; plan C today = $77 + $67.76 = $148.38):
- S1: $5K, $5K reset, $5K = $153.50
- S2: $10K, then $5K = $132.23
- S3: $5K, then $10K = $132.23
- S4: $5K, $5K reset = $100.20
In every arm: when an account that has paid fails, the next one is plan C's $10K, bought from payouts, plan C's rules. The $5K account trades plan C's percentages; the money steps ($308, $616) stay in dollars. If all tries are lost before a payout: stop.
**Known at each purchase:** which try it is, whether a payout has been asked for, the money ahead.
**Lots:** 0.01 lot steps matter more at $5K. Sizes are rounded as at today's index level (28,000 points) in every arm and in plan C.

**Data, costs, histories:** as `docs/PREREG_NEXTTRY_20261230.md` (two-year histories, corrected engine, 57% edge, payouts cost $10 + 2%).
**Check:** the new code with $10K / $77 in both tries = plan C, 0 differences.
**Stage 1 (2016-23, slow, seeds 2801-2804, 1,000 histories), kill only:** out if the first-year average is more than 2% lower, or fewer histories (2 points or more) are paid by day 90 or 365.
**Stage 2 (seeds 2811-2814, 2,000 a cell, both markets, slow and quick, full and bad edge):** PASS if own money is not higher and in all four cells the first-year average and middle are not lower, below zero not more often, and the share paid by day 45, 60, 90, 120, 180, 365 never more than 1 point lower; full and bad edge: average not lower.
An arm that fails only on money but lifts the chance of a payout by 5 points or more is shown to Jx once as a choice with its cost, not as a pass. For that arm the four cells are run too. No other sizes.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.smallfirst_20261230 check | s1 | s2 ARM...`

## Correction and result (30 Dec 2026)
- **Check:** $10K at $77 in every try = plan C, 0 of 120 differ; the same with $5K: 120 of 120 differ.
- **Correction after the first run of stage 1:** plan C's own money was capped at $148.88, which forbids its second try when a FUNDED account fails before a payout (reset 7% off = $71.61). Plan C keeps $154. Corrected and rerun; it only makes the baseline better, no arm gains from it.
- **Stage 1 (`docs/jx_runs/smallfirst_s1_20261230.txt`): all four KILLED on first-year money:** S1 -31%, S2 -14%, S3 -26%, S4 -39%. Paid within a year: plan C 71%; S1 85%, S2 71%, S3 71%, S4 72%.
- **S1 as a choice (four cells, `smallfirst_s2_20261230.txt`; 2016-23 / 2024-26, slow):** three $5K tries for $154. Paid within a year 74 -> 86% / 88 -> 96%; below zero after a year 28 -> 19% / 13 -> 6%; first-year average $2,843 -> 1,955 / 3,703 -> 2,350 (-31 / -37%), typical 2,749 -> 1,718 / 3,805 -> 2,231; typical first payout day 64 -> 74 / 64 -> 72. FAIL as an improvement.
- **S2** ($10K first, $5K second) saves $16 of own money and keeps the same chance, for 14% less first-year money: also a trade, not an improvement.
- **Not confirmed:** the $52 price comes from a third-party list, not from FundingPips' own page.
