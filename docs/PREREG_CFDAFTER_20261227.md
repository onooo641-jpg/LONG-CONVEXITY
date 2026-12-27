# PREREG CFDAFTER (2026-12-27): the calculated best rule for everything AFTER the first payout, one FundingPips $10K

**Why it is new.** CFDBEST (and CFDFUND, CFDFEWFEES, CFDTHREE) calculated the best size and target per balance only until the first request. After it the plan uses three fixed sizes, one pause and a clean filter,
tuned by hand grids. Most of the profit is made there. The first payout day cannot change (rule active only after it), and own cash can change only through later failures.

**How.** Average-reward dynamic programming on the 2016-23 trades (edge 57% + 1 point): dollars per calendar day, over the whole loop challenge -> opening wait -> funded, 14 days, request, 3 working days -> funded again, or
failure -> reset fee -> challenge. State: closed balance (0.1% steps), clean or messy morning, working days to the request date. Action: size and target (2, 3, 4, 5, 6, 8 stops) or no trade. Solved apart for the $77 (2% daily)
and the $111 (3% daily) version. The request stays automatic (from 1%).
**Limits.** $77: up to 1.65% funded, 1.7% challenge, same leverage cap as today. $111: up to 2.4%, same caps. "Never add size after losses" is a standing rule: arms R110 and R140 allow at most 1.1% / 1.4% ($111 version 2.0% / 2.4%)
below the start balance; arm U has no such limit and is **only the upper bound, never adopted**.
**Arms:** {U, R110, R140} x active from {first payout, 4 fees ahead} x {both versions, only the $77 one} = 12.
**Known at the decision:** closed balance, 09:30-09:36 move, request date, money received so far.

**Stage 0 (kill):** calculated dollars a day of U against today's rule in the same calculation. If U gains < 5% the subject is closed: no rule of this kind can matter.
**Stage 1** (engine, COSTLIM=1, 2016-23, slow, seeds 1501-1502): mean profit >= +5%, `worse()` empty. Pick the most profit among R arms.
**Stage 2** (seeds 1511-1514, both periods, slow and quick, edges 66 / full / bad): `worse()` empty and profit >= +3% in all four edge-66 cells; not lower than -1% at full and bad. Repeat identically, conduct rules, then bot code and MT5 replay.
**Self-check:** rule off = the plan to the cent. One look; no new grids after it. If it passes, the same calculation goes to the other $10K firms under its own pre-registration.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdafter_20261227 fit | s1 | s2 ARM` -> `docs/jx_runs/cfdafter_20261227.txt`

## Correction 1 (written before the corrected run)
The first stage 1 run is void (`docs/jx_runs/cfdafter_s1_stallbug_20261227.txt`, kept). Cause: balances are rounded down to 0.1% steps, so -11.95% became -12.0%, which the calculation treats as failed and answers with "no trade"; the account
is still open, so it waited for ever. Seen because calculation (+22%) and simulator (-31%) disagreed; a replay of the calculation's own assumptions stalled in the same way.
Fixes: (1) the lowest step used is -11.9%; (2) a trade closed at a nearer target on one of the 23 news-wait mornings kept the full trade's result, now it keeps the target's; (3) new self-check: the replay on random draws must be within 10% of the calculated
dollars a day for every arm, otherwise no verdict. Same seeds, arms and bars.
**The same rounding fault is in CFDBEST and in everything built on it (CFDFEWFEES, CFDTHREE, CFDDROP where it uses it).** Their verdicts are suspended and they are run again with fix (1), same registered seeds and bars, nothing else changed.

## Correction 2 (written before its run)
After correction 1 the $77 arms agree with the replay (4-8%) but the $111 ones do not (13-18%: no verdict by the self-check). Cause: the calculation passes a challenge only when the chosen target or the close reaches the pass level;
the bot (and the simulator) closes as soon as the pass level is touched. Fix (4): in the calculation, and in the replay, a challenge trade that touches the pass level before its stop passes. The same omission is in CFDBEST, CFDFEWFEES and CFDTHREE
part B and is fixed there as well. Seeds, arms and bars stay as registered in each. This is the last correction; whatever these runs say is the verdict.

## Result (27 Dec 2026): FAIL at stage 1, PICK none
Rule off = plan on 80 histories. Best adoptable arm: R140 from the first payout, $77 version only: +3.2% (bar +5%), own cash and days unchanged, year 1 4,513 against 4,000 (400 histories). Bound U: +4.6%. On the $111 version the calculated rules earn less in the simulator than today's.
Self-check after correction 2: two of eight replays are 12-13% above the calculation (R140 $77, today's rule $111), so the calculation is not exact there; the verdict rests on the simulator, where even U is under the bar. Closed.
