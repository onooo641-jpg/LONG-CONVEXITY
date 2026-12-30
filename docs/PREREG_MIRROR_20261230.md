# MIRROR (30 Dec 2026): the other side of the bot's trade, and the other order of the two firms

**Question (Jx, 30 Dec): "What about the mirror".** The word was not used before, so both readings are tested.
- **A. The mirrored trade:** the bot loses about 8 evenings of 10. What if we take the opposite side?
- **B. The mirrored order:** NEXTTRY says "if the first account fails, make the second one FundingPips". The mirror: FundingPips first, the second one at another firm.

## A. The mirrored trade
**Data:** NQ 1-minute bars 2010 to Nov 2026, the same evenings, the same 09:36 entry and the same S (0.125 x median 20-day range) as the bot (`sessions`, `walk` in `scripts/runner_20261230.py`). Clean = first six minutes at least 0.5, as in the bot.
**Arms (opposite side, out after the 15:55 bar):**
1. exact mirror: target = the bot's stop (1 S), stop = the bot's target (8 S), every morning
2. the same on messy mornings only (the ones the plan skips)
3. opposite side with the bot's own shape (stop 1 S, target 8 S), messy mornings only
4. opposite side on messy mornings with stop / target 1/1, 1/2, 2/1, 2/2, 2/4, 4/2, 4/4 S
Control: the bot's own trade, clean and messy.
**Cost per trade:** 0.011% of the price (3.1 points at 28,000, what the tables use), and as a generous case 0.0075% (spread only). A minute that touches both stop and target counts as the stop.
**Known when:** direction and clean at 09:36, before the entry.
**Pass (then the full account test follows):** 2016-23 average after full cost above 0 with t at least 2.5 (ten arms), both halves (2016-19, 2020-23) and 2010-15 above 0. Only then is 2024-26 allowed to decide: it must be above 0 too.
**Account picture for arm 1 and 2 (description, also if A fails):** one $77 try at FundingPips (+12% target, -12% loss limit, first payout from +1% on day 14 after the first funded trade, four working days between), stop 8 S + cost = 1.9% (the most the 2% daily limit allows). Weeks drawn at random inside 2016-23 and 2024-26, 105 weeks, 2,000 histories, seeds 2841-2842. Next to it the bot's own trade at 1.4% on clean mornings in the same small simulator. Also with the bot's edge taken away completely (its winners scaled until the average before costs is 0): the best case for the mirror.

## B. The mirrored order (description)
NEXTTRY2 found that inside $154 no other firm's account can be paid for after the first FundingPips try. Here the own money may be higher: for each of the ten other firms FundingPips first (plan C) and, if it fails before a payout, one try at the other firm, own money = both fees with the 2.5% card fee + $10. Against it: both tries at FundingPips ($148 + $10). 4 x 500 histories, seeds 2843-2846, slow, 57% edge, all fees in.
**Would count as better only if** first-year average, share paid by day 45, 90 and within a year (-1 point allowed) and own money are all at least as good.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.mirror_20261230 trade` / `account` / `order` -> `docs/jx_runs/mirror_20261230.txt`

## Results (30 Dec 2026, repeated with identical output, `docs/jx_runs/mirror_20261230.txt`)
**A: FAIL, all ten arms.** 3,511 mornings 2010 to Nov 2026, result per trade in stops after full cost, 2016-23 / 2024-26:
| | wins | 2016-23 | 2024-26 |
|---|---|---|---|
| the bot, clean mornings | 23% | +0.335 (t 3.6) | +0.590 (t 3.5) |
| the bot, every morning | 19% | +0.130 | +0.220 |
| 1 exact mirror, every morning | 81% | -0.291 (t -4.7) | -0.371 |
| exact mirror, clean mornings | 77% | -0.497 | -0.742 |
| 2 exact mirror, messy mornings | 84% | -0.079 (+0.011 before costs, all years) | -0.038 |
| 3 other side with the bot's own shape, messy | 15% | -0.078 | -0.172 |
| 4 seven other shapes, messy | 33 to 67% | -0.112 to -0.025 | -0.124 to +0.097 |

The mirror wins four evenings of five, but each win is one stop and each loss eight. No arm is above 0 in 2016-23.
**Account picture, one $77 try:** the bot passes 73.6 / 86.0% and is paid within a year in 58.6 / 75.7%; the exact mirror passes 0.5 / 0.0% (paid 0.3 / 0.0%), on messy mornings only 8.8 / 12.7% (paid within a year 1.1 / 1.7%). Even if the bot's edge were completely gone, the mirror would pass 8.7 / 5.5%.
(This small program uses the full measured edge. In the plan's own simulator at 57% of it the bot's first $77 try fails in the challenge in 37.2 / 23.5%, after passing but before a payout in 15.6 / 12.0%, and is paid in 47.2 / 64.5%: it passes 62.8 / 76.5%. Jx's pages use those. `scripts/onetry_20261230.py` -> `docs/jx_runs/onetry_20261230.txt`)
**B: worse at all ten.** FundingPips twice: first-year average $2,877 / $3,748, paid within a year 74 / 89%, own money $158. FundingPips first and another firm second: $2,071 to $2,676 / $3,057 to $3,595, own money $170 to $248 ($2,676 is CMC, $3,595 AIFO). FXIFY second has more histories paid within a year (79 / 93%), but 17 / 13% less money and later first payouts. FundingPips stays both the first and the second try.
**Third reading, copying the same trade to several own accounts:** not tested again; Jx wants one account for now. Opposite trades in two own accounts at the same time are banned by the firms and never planned.
