# LATELOCK (2 Jan 2027): close the funded trade early only when the payout date is near

**Question (Jx: get paid sooner or need less, without less profit).** Closing the funded trade at a fixed level until the first payout was tested five times (CFDBANK1, CFDLOCK, TWOTRIES D, SPAREDAYS C, LOCKC): more accounts get paid and sooner, but the first year earns 3 to 9% less, because big winners are also cut when there is still time for them.
**What is new.** The calculated best rule (TWOTRIES stage 0, CFDBEST) may look at the days left until the request date, and it beats the plan on first-year money (+8.4% on its own trades, an upper limit); the simple rules tested so far could not look at the date. With 12 days left a locked +2% waits idle for five mornings; with 2 days left closing costs almost nothing. So: big target while there is time, "take it" when the date is near or has passed.

**Rule, 2% account, only until the first payout has been requested.** The request date is 14 days after the first funded trade.
- More than D days before it: as today (8 stops, no new trade from +3% on).
- From D days before it on, and as long as it is overdue: close the open trade when closed balance + open profit (after costs) reaches L; no new trade when the closed balance is at or above min(L, 3%). When the date has come, the payout is asked for the same day, as today.
- After the first payout everything as today.
**Known at each decision:** date of the first funded trade, closed balance, live open profit, the clock. News windows are waited out (1 point worse), 3% of other hits pay nothing, as in CFDLOCK.
**Arms:** D = 0, 2, 4, 7 days x L = 1.2, 2, 3% x risk until the first payout 1.4 or 1.1% = 24. Today = no lock.

**This is the sixth look at the family**, so the bars are strict:
**Stage 1 (choice, 2016-23 only, slow, cautious edge, seeds 3231-3234, 500 each):** against today on the same histories: first-year average and typical not lower, share paid at least 2 points higher, losing years and own cash average not higher, average day (unpaid = 730) at least 3 days sooner. Among those the highest first-year average. None: closed.
**Stage 2 (fresh seeds 3235-3242, 500 each):** 2016-23 and 2024-26, slow and quick, cautious edge: first-year average and typical, share paid, losing years, own cash, average and typical day all not worse (tolerance 0.5% of money and cash, 0.25 points), two-year money at least 99%; with the full edge and with winners 10% smaller: first-year average at least 99%, average day sooner. On average over the four main cells at least +2 points of chance.
**Neighbours:** the arms next to the chosen one (D and L one step away) must have a first-year average of at least 99% of today's in stage 1.
**If it passes:** no change of the bot is needed (the challenge function that closes at a level works on the funded account); the PC pack changes the settings file on the day. Then replay of the files against the simulator and the Windows test.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.latelock_20270102 check | s1 | s2 D L RISK` -> `docs/jx_runs/latelock_*_20270102.txt`

## Result (2 Jan 2027): KILL at stage 1, closed
Checks: no lock = plan C, a level never reached = plan C, 14 days at 3% = the old lock: 0 of 240 histories differ each; 4 days at 2% changes 108 of 240.
All 24 arms earn less in the first year (-1.1% to -5.4% on average, typical lower too), chance +0.8 to +6.3 points, average day 6 to 43 days earlier with the unpaid counted as 730. Looking at the date does not help: closing at +2% at any time (LOCKC) gives a higher chance for the same money. Output `docs/jx_runs/latelock_s1_20270102.txt`. No further level, date or size in this family.
