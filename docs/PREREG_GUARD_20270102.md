# GUARD (2 Jan 2027): make the first payout safe with the stop, and let the winner run

**Question (Jx: get paid sooner or need less than $154, without less profit; plan C, first year).** Closing the funded trade early makes the first payout likelier and sooner but cuts the big winners (LOCKC, SAFEFIRST: 1 to 2% too little money in a market like 2024-26). A stop moved to "smallest payout safe" keeps the winner. That was RUNNER part C on 30 December: no gain in chance at all, closed.
**Why it is tested again: RUNNER part C was faulty** (found today while comparing it with LOCKC, where the same accounts reach the same level):
1. The fill of the moved stop was 1 index point worse in every year. In 2016-19 a stop was 5 to 9 points wide, so this cost 0.1 to 0.27% of the account: the floor of +1.2% left less than the smallest payout of 1%, which therefore could not be asked for.
2. "Then wait" compared the balance with the floor itself. After that fill the balance was always a little below it, so the account never waited and traded the profit away.
3. Every day, a moved stop hit at 09:40-09:50 or 09:55-10:05 paid nothing (profit closed in news minutes is deducted). The bot can avoid this: during these minutes the stop waits at the entry price.
Theory: holding costs nothing on average, and only the step at 1% (payout or no payout) is worth protecting. So the stop should beat the early close.
**Honest count:** the eighth test in the family "make the first payout safe", the first one with this stop modelled correctly. Strict marks, fresh histories, both markets, stress cases and, before any use, a market no choice has ever seen (2010-15).

**Rule (funded account of plan C, only until the first payout has been requested).**
- When closed balance + open profit (after costs) reaches +T, the stop moves to the price that leaves the balance at +1.2%. Target 8 stops and 15:55 stay.
- 09:39-09:50 and 09:54-10:05 New York, every day: the stop waits at the entry price (no profit, nothing to deduct). Afterwards it goes to +1.2% as soon as the price is above that level by 0.1 of the first stop distance.
- No new trade when the closed balance is at or above +W; the payout is asked for on the first possible day, as today.
- After the request: r2 a trade instead of 1.1% (from $308 ahead 1.55%, as today).
**Arms (12):** T 2, 3, 4% x W 1 or 3% (today) x r2 1.1% (today) or 1.55%. Risk until then 1.4% as today.
**Model:** 1-minute bars; trigger by the minute's best price; in the trigger minute the new stop counts as hit if the minute closes at or below it; later if the minute's worst price touches it, at the open if that is beyond it; fill 1.5 points worse at today's price (the same share of the price in all years; measured stops: 1.3). Winners' paths shrunk like the trade table, losers' best prices cut as in LOCKC. 3% of all moved-stop exits and all in the Fed minutes (13:55-14:05, 14:25-15:35 on Fed days) pay nothing.
**Known at each decision:** balance, live open profit, the clock. Nothing later.

**Checks first:** T never reached = plan C (0 differences); the share paid must rise about as much as with the early close at the same level (+4 to +6 points), otherwise the model is still wrong; two trades printed minute by minute.
**Stage 1** (2016-23, slow, cautious edge, seeds 3255-3258 x 1,000), marks as SAFEFIRST: average first year and two-year money not lower, typical at least 99%, share paid at least +4 points, typical day at least 1 day sooner, years below zero at least 2 points fewer, own cash lower. Highest average goes on, one arm.
**Stage 2** (fresh seeds 3259-3266 x 1,000), marks as SAFEFIRST: every cell of 2016-23 and 2024-26, slow and quick: average and two-year money not lower, typical at least 99%, paid at least +2 points, typical day not later, years below zero and own cash not higher; over the four cells: typical not lower, typical day at least 1 day sooner. Full edge, 10% smaller wins, 3% badly filled stops: average at least 98%, paid not lower.
**Stage 3, the unseen market** (2010-15 trades in the same simulator, winners scaled to the cautious edge of 2016-23; seeds 3267-3270 x 1,000, slow): average not lower, paid at least +2 points, typical day not later.
Then one identical repeat, the ten other accounts (own registration), and a bot version with this stop (new code, simulated broker, MT5 compile, Windows test) before any use. No mark is changed afterwards; no other levels.

Commands: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.guard_20270102 check | s1 | s2 T W R2 main|stress | s3 T W R2` -> `docs/jx_runs/guard_*_20270102.txt`

## Result (2 Jan 2027)
Checks (`guard_check_20270102.txt`): today = plan C and a level never reached: 0 of 240 histories differ. One clean trade of a fresh account ends at +1% or more in 29.6 / 33.2% of the cases instead of 20.2 / 23.9% (the repaired model does what it should), but its average falls from 0.31 to 0.26% (2016-23) and from 0.55 to 0.32% (2024-26): many trades that fall back to the floor would still have become big winners.
**Stage 1** (`guard_s1_20270102.txt`): one arm meets every mark: moved stop from +4%, no new trade from +1%, then 1.1% (average +0.1%, typical +1.4%, paid 77.3 instead of 73.0%, typical day 60 instead of 64, own cash 114.3 instead of 116.2).
**Stage 2: FAIL** (`guard_s2_20270102.txt`): average -1.2 / -0.6 / -2.3 / -2.7%, typical -0.8 / -0.5 / -2.9 / -3.2%, paid +3.6 / +3.1 / +1.2 / +1.7 points, typical day 1 to 4 sooner. Not adopted. Stage 3 not run.
