# FPCHANCE (28 Dec 2026): a trade that wins more often, only in the challenge, to raise the chance of a payout
**Jx:** "Find a way to increase the chance by a large margin by any means" (the bot wins about 1 trade in 5).
**Why it is not covered yet:** CFDPHASE changed the challenge stop but kept the far target and judged profit a year; CFD154 changed only the size. No test chose stop AND target by the chance of a payout with two tries.
- **Account:** FundingPips $10K 1-Step Flex, 2% daily limit, hard $154 of own money (two tries), funded settings as in Jx's plan (1.4% before the first payout, unchanged trade). Engine: `World` with `COSTLIM=1`, as CFD154 and TRIES.
- **Changed, challenge trades only:** stop f x median range, f in .125, .20, .30, .40, .50; target k stops, k in 1, 1.5, 2, 3, 8 (8 stops of the wide ones are rarely reached: they close at 15:55); risk 1.4% or 1.7%; every morning or clean mornings only (cleanness .5). 100 arms. Entry and direction unchanged.
- **Trades:** NQ 1-minute bars, signal close of 09:35, entry open of 09:36, stop first when one bar holds both, cost 0.0075% plus 1 point, stop slip in points as measured on ticks (same points for every width). Winners x one factor per period that gives today's trade the 57% edge of the current table; the same factor in every arm.
- **Known at the decision:** the phase, the 20 earlier ranges, the opening move, the money spent. Nothing later.
- **Control:** today's trade built this way must give a payout chance within 3 points of the engine's own trade table.
- **Correction before stage 1:** on 9 and 16 March 2020 trading halted at the open and the bars are missing; every arm takes the engine table's own points there (never better than its stop or target).
- **Stage 1 (2016-23 only, seeds 2001-2002, slow payouts):** pick the arm with the highest chance of a payout among those whose typical first-payout day is not later and whose average money after a year is not lower than today's trade. **KILL if no such arm is at least 5 points better.**
- **Stage 2 (fresh seeds 2011-2014, both periods, slow and quick, edge 57%; plus full edge):** PASS if in all four 57% cells the chance is at least 5 points higher, the typical day is not later, and the average after a year is not lower; at full edge the average after a year not lower. 2024-26 is not looked at before this.
- **If it passes:** tick check and an EA change before any use. Shown whatever happens: the share of winning trades per arm.

## Result stage 1 (28 Dec 2026): KILLED under its rule
98 other arms: none has both the same typical day and the same money. Wider stops win up to 51% of trades and lift the payout chance from 57% to as much as 79%, but the first payout comes after 150-250 days instead of 50 and the first year earns about half. `docs/jx_runs/fpchance_s1_20261228.txt`.

## Addendum: clean mornings only in the challenge (seen in stage 1, so it needs its own confirmation)
Seen on 2016-23, seeds 2001-2002: today's trade and size, but in the challenge only on mornings with cleanness at least 0.5: chance 56.5% -> 68.0%, typical day 50 -> 65, average after a year $2,346 -> $2,373.
- **Never judged before on the two-tries budget** (CFDAGREE and CFDCLEAN2 rejected it for days with an open budget). It is slower by design, so it can only become a CHOICE for Jx, not an automatic change.
- **Confirmation, fixed now:** the engine's own trade table, fresh seeds 2011-2014, both periods, slow and quick payouts, edge 57%, plus full and bad edge.
- **PASS as a choice** if in all four 57% cells the chance is at least 5 points higher, the average after a year is at most 2% lower and the typical day at most 20 later; at full and bad edge the chance not lower.
- **Information only:** the same with a stop of 0.20 x range (chance 73%, day 85 in stage 1).
- Command: `COSTLIM=1 uv run python -u -m scripts.fpchance_20261228 s3`

## Result addendum (28 Dec 2026): FAIL under its rule (money in 2016-23), shown to Jx as a trade-off
Chance with $154: 63.4 -> 70.9% (2016-23), 74.2 -> 86.9% (2024-26); quick payouts 64.0 -> 70.6%, 71.5 -> 87.1%. Typical day 49 -> 65 and 50 -> 64. Average after a year -5.1% / -3.9% in 2016-23 (limit -2%), +7.9% / +12.4% in 2024-26. Chance also higher at full and bad edge (+5.5 to +16.1 points). Stop 0.20 adds nothing on top. Not adopted; Jx may choose it. No bot change needed in the code, only a settings file.

## Addendum 2 (28 Dec 2026): clean mornings only until the first payout
Found by the long-run check (`docs/jx_runs/fpchance_year_20261228.txt`): with every failed account bought again, clean-only challenges earn 4,283 / 5,232 a year against 5,213 / 5,633 for every morning at 1.4%. The better chance only matters while the money is Jx's own.
- **C:** challenges on clean mornings only until the first payout has been requested; every morning in later challenges. Known at the decision: whether a payout was requested.
- **Shown, fresh seeds 2021-2026, both periods, slow, edge 57%:** A, B and C with the $154 limit (chance, day, average after a year) and without it (profit a year).
- **Recommended to Jx only if** C's chance equals B's (same rule before the first payout) and its long-run profit is at most 3% below A in both periods; otherwise the loss is stated next to it.
- Command: `COSTLIM=1 uv run python -u -m scripts.fpchance_year_20261228 c`

## Result addendum 2: C meets its rule, recommended to Jx
With $154: chance 61.4 -> 71.3% and 73.1 -> 86.3% (same as B), typical day 49 -> 64 and 50 -> 65, average after a year 2,574 -> 2,878 (+12%) and 3,458 -> 3,838 (+11%). Long run, every failed account bought again: 5,088 -> 5,002 (-1.7%) and 5,661 -> 5,587 (-1.3%). Slower, so Jx decides. If yes: one more settings file; START must switch back to every morning after the first payout.

**Adopted by Jx on 29 Dec 2026 (Malaysia):** C, switching to every morning once a payout has arrived.
