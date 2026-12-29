# OTHERIX: on a messy Nasdaq morning, trade another US index whose own opening move is clean (29 Dec 2026)

Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too".

**Why.** Funded accounts, and plan C's challenges until the first payout, trade only clean mornings: about half of all days bring nothing. If the S&P, the Dow or the Russell has a clean move on those days and it is worth a trade, the same risk per trade gives more trading days: a pass and a payout sooner, more profit a year.
**New?** Tested before: other indices *instead of* or *together with* the Nasdaq (CFDMORE-B, CFDBOOST, CFDDEEP4-S: no), their agreement as a filter (CFDAGREE: no), a score learned from all four (CFDPOOL: no). Never: another index only on the days the Nasdaq is messy.

**Data.** 1-minute futures NQ, ES, YM (2010-06 to 2026-10), RTY (from 2017-07), rows from `scripts/cfdpool_20261226.py` (`one`).
**Rule.** Clean = |close 09:35 bar - open 09:30| / (high - low of 09:30-09:35) >= 0.5, as in the bot. If the Nasdaq is messy: trade the other index in the direction of its own move at the 09:36 open, stop 0.125 x its own 20-day median range, target 8 stops, flat at 15:55.
Arms (4): A the cleanest of the three, if clean; B S&P; C Dow; D Russell.
**Costs.** S&P and Dow like the Nasdaq (share of the price), Russell three times that.
**Known at each decision:** the four 09:35 closes and the last 20 ranges.

**Stage 1 (2016-23), kill only:** an arm goes on with an average of at least +0.10 stops after costs, t >= 2.0, both halves (2016-19, 2020-23) above zero. Shown next to it: Nasdaq clean and messy in the same years.
**Stage 2:** 2024-26 and 2010-15 both above zero and together t >= 1.5. Then the day-by-day account test with the extra trades (plan C and the ten others, `cfdfair.worse`, +3%), registered as an amendment before it is run.
Practical: needs a second chart and a new input in the bot, so nothing changes before the first purchase.
Command: `uv run python -u -W ignore -m scripts.otherix_20261229` -> `docs/jx_runs/otherix_20261229.txt`

## Result (29 Dec): KILLED at stage 1
2016-23, stops after costs: Nasdaq clean +0.361 (t 3.9), Nasdaq messy -0.056. On the messy mornings: cleanest of the three +0.130 (t 1.2, 652 trades), S&P -0.054, Dow -0.003, Russell +0.169 (t 1.1). None reaches t 2.0.
Output: `otherix_20261229.txt`. Not looked at again.
