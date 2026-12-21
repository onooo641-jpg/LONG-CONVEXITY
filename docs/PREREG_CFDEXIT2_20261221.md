# PREREG CFDEXIT2 (2026-12-21): partial profit-taking and a last-half-hour second trade

**Question (Jx pasted a 7-point improvement list, "Try these").** Five of the seven were already tested here:
break-even, trailing and time exits (CFDMORE-A, FAIL), target multiple at real cost (CFDCOST2, k 8 kept), entry windows,
ORB, fades and trend/volatility filters (CFDDEEP/CFDBEST/CFDTREND, FAIL), risk per firm (CFDIMPROVE/CFDBOOST/CFDLEVER,
adopted), account sizes/counts, promos and add-ons (CFDSIZE/CFDDEEP4-L/CFDADDON), execution (v1.26/v1.27). (The list's
"$92K baseline" is not this project's figure: one account at each CFD firm is ~$201K/yr.) Two are new:
- **P (partial profit-taking):** when price first reaches +x*S, close a fraction of the position at that level; the rest
  keeps the normal stop, 8S target and 15:55 flat. x in {2, 3, 4}, fraction in {1/3, 1/2} (6 variants).
- **LH (complementary last-half-hour trade):** documented intraday momentum (Gao, Han, Li, Zhou 2018, J. Fin. Econ.:
  the day's early return predicts the last half hour). On days the opening-drive trade is already closed by 15:25 NY,
  open a second position at the 15:24 bar close in direction d, stop S (same S and size), no target, flat with the
  normal 15:55 flat. d by rule: LH_day = sign(15:24 close - 09:30 open); LH_fh = sign(09:59 close - 09:30 open);
  LH_od = the morning drive's direction (3 variants).

**Accounts:** the six CFD accounts priced by the CFDLEVER engine at current (v1.27) settings: WSFunded Ultra, Finotive
1-Phase Pro, Finotive 1-Phase (soft stop off), FunderPro (C1.5, market entry), Hola Fly, FundingPips Flex. Funded
Squad is left out (separate corrected engine; last place).

**Data and costs.** NQ 1-minute bars 2016-01 .. 2026-10 (Databento, licensed, local), cost x2 (CFDCOST2 convention),
official rules and the firm simulator of CFDLEVER `evaluate` (bars, no tick adjustment).

**Timing (executable replay).** P: the partial fills as a resting limit at +x*S on the first bar whose high/low reaches
it, checked only on bars after the entry bar (after the 60 s hold where on) and, for a stop exit, only before the stop
bar (a bar touching both counts as the stop first). LH: the 15:24 bar close is known at 15:25; the trade is taken only if
the morning position closed on an earlier bar; its direction uses bars up to 15:24 only. In the firm simulator the
second trade is a second leg of the same day (same size), so the daily loss and open-loss checks see both.

**Decision per account (fixed now).**
1. Choice: the variant (BASE or one of the 9) with the best mean of the 3 worst calendar years 2016-23 (fresh account
   each year).
2. Stage 1 PASS only if the choice is not BASE and: (a) 2024-26 continuous $/yr >= 1.10 x BASE; (b) walk-forward
   2019-26 (each year's variant chosen on the years before it only, same 3-worst rule, from 2016) averages >= 1.05 x
   BASE over the same years; (c) cash <= 1.25 x BASE cash.
3. A Stage 1 pass is NOT adopted into the bot until Stage 2: the same variant on the 2024-26 US100 tick replay with the
   bot's quote rule keeps >= 1.05 x the current real-fill $/yr, and the bot change passes the tick harness. Compliance
   check before Stage 2: a second daily trade or partial close must not break any firm rule read for that firm.

**Kill.** If no account passes Stage 1, both ideas are recorded FAIL and not retried on these years.

**Output.** `uv run python -u -m scripts.cfdexit2_20261221` -> `docs/jx_runs/cfdexit2_20261221.txt`; re-run once only
if something passes.
