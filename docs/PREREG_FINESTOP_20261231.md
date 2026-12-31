# FINESTOP (31 Dec 2026): stops close to today's, and size by how clean or how wide the morning is, for the first year

**Question (Jx):** more money, sooner, with less own cash, in the first year of plan C and of the ten other $10K accounts, nothing worse.
**What was not tested.** FPCHANCE and CFDPHASE knew only stops of 0.20 and more (or an old engine without the clean rule); nothing between 0.125 and 0.20 or below 0.125 was tried on plan C. CFDCLEAN2 sized by clean against messy; nobody sized by the degree among clean mornings. Size by the width of the stop (fixed costs weigh less on a wide one) was not tried. SPLIT showed that steadiness helps in the challenge and swings help on the funded account, so the change may fit only one of the two.
**This reopens "other stops"** for the gap named to Jx on 31 Dec. It is the last look at stop widths.

**Arms.** Entry, side, clean score, target price (1.0 x M) and all sizes of the plan as today; M = median of the 20 earlier ranges.
- **A, stop f x M:** f = 0.09, 0.10, 0.11, 0.14, 0.15, 0.16 (today 0.125). Risk in % as today, so the size changes with the stop.
- **B, size by clean score:** the day's risk times (low, high) for a score of 0.5 to 0.7 / above 0.7: (0.8, 1.14), (0.6, 1.14), and the reverse (1.14, 0.8) as a control. Messy mornings unchanged.
- **V, size by width:** the day's risk times 0.8 if today's stop in % of price is below the median of the 250 mornings before, else 1.14.
- 1.14 keeps a 1.4% challenge trade at 1.6%, which with 20% slip stays under the 2% daily limit. No arm raises size after losses.
- **Where:** everywhere ("all"), only in challenges until the first payout has been asked for ("ch"), or everywhere else ("rest"). 30 arms.
Known at each decision (09:36 open): closed 1-minute bars since 09:30, the earlier ranges and stops, the phase, whether a payout was asked for.

**Trades and engine.** As SPLIT: NQ 1-minute bars, stop before target inside a bar, measured slip in points, 1 point worse plus 0.0075%, winners times one factor per period that gives today's trade the 57% edge; same factor in every arm. $154 at plan C, two tries elsewhere (a failed first account is followed by FundingPips, as today).
**Stage 1, kill only.** 2016-23, slow payouts. Plan C 2,000 histories (seeds 2955-2958), the others 800 (seeds 2955-2956). An arm goes on if the first-year average is at least 3% higher, share paid within a year not lower, middle day of the first payout not later, own cash not higher; an A arm also needs its neighbour (next f on either side, same place) not below today's money, today counting as a neighbour that is fine only if the other one is too. At most the best two per account go on. The reverse arm is a control and cannot go on.
**Stage 2.** Fresh seeds 2961-2968, 4,000 histories (others 2961-2964, 2,000), 2016-23 and 2024-26, slow and quick. PASS if in all four cells money, share paid and day are not worse and own cash is at most 1% higher, the four cells gain on average at least 3% of money, and with full edge and with winners 10% smaller the money is not lower.
**Before use:** real ticks 2024-26, bot settings, replay, rule check. No PASS is told to Jx before that.
**If nothing passes:** closed; no other widths or splits of the score.

## Result (31 Dec 2026): FAIL everywhere, closed
- **Stage 1, plan C (today $2,829, paid 72.5%, day 86, own cash $116.9):** wider stops lose at every place (0.14: -15.8% everywhere, -3.6% in the challenge; 0.15: -25.2% / -4.7%; 0.16: -31.5% / -7.0%). Size by clean score -1.7 to -14.2%, size by width -0.7 to -6.2%. One arm went on: 0.09 only in the challenge (+4.8%, paid +2.2 points, 13 days sooner, own cash -$1.3), although 0.11 at the same place lost 2.5%.
- **Stage 2, 0.09 in the challenge:** 2016-23 +6.2 / +4.8% and 12 to 14 days sooner, but 2024-26 -7.0 / -4.7% and paid 79.0 / 79.7% instead of 89.0 / 88.2%. FAIL.
- **Ten others:** three survivors of stage 1 (FXIFY 0.10 and 0.09, CMC Direct 0.09, all in the challenge), all FAIL in stage 2 (-4.7%, -5.1%, -3.4% on average).
- Files: `docs/jx_runs/finestop_s1_fp_20261231.txt`, `finestop_s2_fp_20261231.txt`, `finestop_s1_ten_20261231.txt`, `finestop_s2_ten_20261231.txt`. Not repeated (failed).
