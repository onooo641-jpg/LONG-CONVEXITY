# PREREG CFDEVE (2026-12-26): in the challenge only, keep a trade that is still open at 15:55 overnight

**Why.** Official FundingPips pages: overnight and weekend holding is allowed in every evaluation, not on the Master account. CFDHOLD left FundingPips out and changed funded trades as well; CFDRUN stopped at
15:55. The account stands still for 17 hours a day. Only useful if holding has a positive drift: a hold without drift only swaps failed fees for speed, like a bigger size.

**Rule.** At 15:55 the bot's trade is still open. The stop moves to y stops (1, 2) behind the 15:55 price if that is closer than the original stop, never looser. Target 8 stops as before. Out at the stop, the
target, or next morning 09:25 (before the new trade). Not on Fridays or before a holiday (next session must start the same evening). Arms: y = 1, 2; hold all / only trades in profit at 15:55 /
only trades at least 2 stops up; 6 arms.
**Limits.** The daily loss (2% of the higher of balance and equity at 17:00) caps y x risk + costs; y = 2 needs risk below 1% or a trade far below the limit, so it is only information at 1.4-1.7%.
**Costs.** Extra exit slippage 9% of a stop, a gap through the stop fills at the open, swap 2 bp of price per night in both directions (FundingPips' swap table is unread; free trial will show it). 0 and 3 bp shown.
**Known in time.** Price and profit at 15:55; nothing later.

**Stage 0 (kill only), trades of the bot's own list 2016-23:** extra result of holding, in stops, against closing at 15:55. KILL if no y = 1 arm has mean >= +0.05 with t >= 1.0 at 2 bp. 2024-26 is not printed at this stage.
**Stage 1/2** if it lives: the plan engine with COSTLIM=1, `worse()` empty, profit not lower, mean first-payout day at least 2 lower, then fresh seeds in both periods, as CFDRUN.
Command: `uv run python -u -m scripts.cfdeve_20261226 s0` -> `docs/jx_runs/cfdeve_20261226.txt`

## Result (26 Dec 2026): KILLED at stage 0
177 trades of 2016-23 could be held. With y = 1 holding costs 0.24 stops a trade at 2 bp (t -1.7), 0.11 before any swap; trades 2+ stops up lose 0.32 before swap (t -2.5). No arm positive. 2024-26 not looked at. Closed.
