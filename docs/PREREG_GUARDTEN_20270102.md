# GUARDTEN (2 Jan 2027): the faulty moved-stop test repeated at the ten other $10K accounts

**Why:** RUNNER part C (30 Dec) judged "stop into profit until the first payout" at all eleven accounts with a program that had three faults (see the correction there). Plan C was done again with a correct model (`PREREG_GUARD_20270102.md`: FAIL, sooner and likelier but 0.6 to 2.7% less money). The ten others still rest on the faulty run. This is a correction, not a new idea; nothing else is varied.

**Set-up as on Jx's pages today:** own money for two tries, the first at the firm, the second at FundingPips with plan C (1.55% once $308 ahead). Cautious edge, card and payout costs, first year.
**Model:** the class of GUARD, unchanged (minute bars, fill 1.5 points worse at today's price and scaled with it, in the trigger minute only its close counts). Floor = the firm's smallest payout + 0.2 points, at least +1.2%, above the firm's own buffer. At firms that take away news profit (WSFunded, BrightFunded, FXIFY) the stop rests at the entry price during the bot's news minutes, as at FundingPips; at AIFO only Fed minutes count as zero; elsewhere it is always active. FTMO already closes at +3% until the first payout: there the moved stop replaces that.
**Arms, 4 an account:** the stop moves when the balance with the open profit reaches the floor + 1.8 or + 2.8 points (3 / 4% at most firms); afterwards trade on as today, or no new trade once the smallest payout (and the firm's minimum days) is there.
**Known at each decision:** balance, live open profit, the clock, whether a payout was requested.

**Checks first:** switched off = today's figures, and a level that is never reached = today's (FTMO without its close): 0 of 60 histories differ per account; switched on must change histories, and **the share paid within a year must rise** (the sign that the fault is gone).
**Stage 1** (kill only; 2016-23 and 2024-26, slow, seeds 3301-3302 x 500 a market): an arm goes on if, over both markets, the first-year average is at least 99% and either 1 point more are paid within a year or the average day (unpaid = 730) is 5 days sooner, with own cash at most +0.5%. Per account the arm with the best average goes on.
**Stage 2** (fresh seeds 3303-3308 x 1,000; both markets, slow and quick): PASS if in every cell average and two-year money are at least 99.5%, typical at least 99%, paid at least +1 point, typical day not later, years below zero at most +0.2 points, own cash at most +0.2%; over the four cells the average is not below today's and paid at least +2 points. Full edge, 10% smaller wins and badly filled stops (slow): average at least 99%, paid not lower. A pass is repeated identically, then needs bot code, tests and settings files.
A failure is closed; no other level.

Commands: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.guardten_20270102 check | s1 a | s1 b | s2 ACCOUNT=ARM,.. main|stress` -> `docs/jx_runs/guardten_*_20270102.txt`

## Stage 1 (2 Jan 2027, `guardten_s1_20270102.txt`) and one fault in the waiting
Checks: switched off and level never reached 0 of 60 histories differ at all ten (FTMO without its close at +3%: 17, as announced).
Go on: WSFunded, AIFO and Audacity, each with "floor + 2.8 points, then wait". Out: Finotive, both Blueberrys, BrightFunded, FTMO, CMC (no arm brings a point of chance or 5 days without losing more than 1% of the money).
**FXIFY with waiting showed -40% money and 35 instead of 77% paid: a fault, not a result.** FXIFY pays after a number of profitable days; the program let the bot stop trading before it had them, so it waited for ever. Fixed (no waiting while profitable days are missing) and FXIFY run again alone (`s1 FXIFY`), before stage 2. The other nine accounts have no such rule or were already covered (their minimum and profitable days are asked for in the same line).

## Result (2 Jan 2027): FAIL at all ten, closed (`guardten_s2_20270102.txt`, figures repeated identically for Audacity and AIFO)
- **FXIFY** after the fix: nothing changes (-0.1% money, same day). Out.
- **Stage 2, four cells (2016-23 slow / quick, 2024-26 slow / quick):** Audacity: money -0.6 / +0.8 / -1.5 / -2.3%, paid +3.3 / +3.5 / +1.1 / +1.1 points, typical day 3 to 6 sooner. AIFO: money +0.5 / +0.1 / -0.6 / -0.0%, paid +1.8 / +2.0 / +0.7 / +0.8 points, typical day 2 to 4 sooner, own cash -0.3 to -1.0%; misses in 2024-26. WSFunded: money -1.0 / -1.0 / -0.6 / -0.4%, paid +0.4 to +0.9 points.
- Same picture as at plan C: sooner and a little likelier, the money level at best. The verdict of 30 December stands for all eleven accounts, now with a correct program. (The first stage 2 runs ended with a type error in the last printed line; the cells were complete and came out the same in the repeat.)
