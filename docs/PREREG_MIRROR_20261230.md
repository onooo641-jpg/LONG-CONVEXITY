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
