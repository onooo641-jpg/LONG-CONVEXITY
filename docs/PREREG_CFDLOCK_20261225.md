# CFDLOCK (25 Dec 2026): close the trade when the first payout is secured (FundingPips $10K)

**Asked by Jx:** more profit and a sooner payout on the $10K, no more capital.
**Idea:** the first payout needs $100 of profit after 14 days. Today the bot holds for 8x the stop (7% of the account) and needs a big winner inside those days. Instead: until the first payout, close the trade when closed balance + open profit reaches a lock level L1, then pause until the payout. New: earlier tests only paused after the close (CFDCOAST) or closed at the target in the challenge (CFDBIG A).
**Search gate:** same firm, access, data, payer; no cost. Bot change: small (the challenge already closes at a level).

**Model (`scripts/fp10k_20261225.py`, defaults unchanged, must reproduce CFDMORE's result exactly):**
- hit = the trade's best price before its exit, after costs, reaches the level. For losing trades the best price is cut by the same factor as the winners' haircut (the 57% table left it uncut, which would flatter small targets).
- time of the hit from 1-minute bars. If it falls in the bot's news windows (09:40-09:50, 09:55-10:05 New York), the bot waits and closes at the open of the first minute after the window, 1 point worse, whatever the price is then; if the trade ended inside the window, the trade's own result counts. 3% of hits elsewhere pay nothing (speeches, Fed).
- Known at each decision: closed balance before the entry, live open profit, the clock.

**Arms:** L1 = off, 1.3, 1.5, 2, 3, 4%; funded risk before the first payout 0.9% (5x), 1.2, 1.4, 1.7% (15.84x); first account the 2% version at 1.7% or the 3% version ($111) at 2.0 / 2.4%; L2 (later payouts on the 2% version) off, 3, 5%; on the due date request before trading that day if 1% is there: no / yes.
**Baseline:** CFDMORE's adopted plan.
**Stage 1:** 2016-23, 57% edge, seeds 501-503, all arms; best 12 again on 504-509 with bad stops. Passing = profit, first-year typical, bad-stops profit not lower; own cash typical and 95% not higher; red at most +1 point. Choose the fewest typical days to first money; within 2 days of the best, the highest profit. Kill if under 5 days saved and under +5% profit.
**Stage 2:** the chosen arm, both markets, seeds 511-522, slow and quick, date open and lost, 57 / full / half / bad stops. **PASS:** at 57% in both markets: days lower, profit not lower, first year not lower, own cash not higher, red at most +1 point; profit not lower at full, half, bad stops.

**Found while checking the data, before any arm was run:** (1) the trade table's `ent` is the signal minute; my first path started a minute early (fixed: bars and table now agree, median ratio 1.000). (2) The news wait of CFDRULES2/3 and CFDMORE measured the move after the window from the OPEN of the minute in which the target was hit, not from the target: too generous by about 1 stop on 23 trades. Fixed; it now equals the MT5 replay on its 6 trades within 0.2 stops. Every run that used the news wait is repeated with the fix (same seeds, same rules) before stage 1.

**Stage 1 result (`cfdlock_stage1`):** the lock alone saves 5-7 days but costs a little first-year profit; with 1.2-1.4% funded risk until the first payout it passes. New shuffles: 60 -> 51-52 days, 1 in 10 slow case 162 -> 116-123, profit +1% to +2%. L2 (locking later payouts) lowers profit. By the rule: L1 4%, funded 1.4% (15.84x), no early request (+2.2%).
**Written before stage 2:** the simulator without the early request lets a paused account trade on the due date; the real bot stays paused at 3% and Jx asks that evening. So the version WITH the request before trading (`rq`) is the realistic one: it is the primary and is used if it passes. The other is run alongside for information only.
