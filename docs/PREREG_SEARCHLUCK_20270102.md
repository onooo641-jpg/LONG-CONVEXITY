# SEARCHLUCK (2 Jan 2027, written before the run): could a search through thousands of settings have found the bot's result by luck?

**Question (outside audit, second round):** 10,000 random sides test one chosen rule. They do not count that the rule was picked out of many. This test repeats the picking itself on markets without any directional signal.
**Data:** NQ 1-minute, regular session, 2016-01-01 to the last day (main), 2010-06 to 2015-12 (older years, reported only). Nothing is changed in the strategy whatever comes out.
**Settings searched (6,720):** opening move measured from 09:30, 10:00, 10:30, 11:00, 12:00, 13:00, 14:00 or 15:00; length 3, 6, 10, 15, 20, 25 or 30 minutes; stop 0.075, 0.1, 0.125, 0.175 or 0.25 of the median range of the 20 sessions before; target 2, 4, 6, 8, 10 stops or none; only moves with |move| / range at least 0, 0.3, 0.5 or 0.7. Trade in the direction of the move, entry at the next minute's open, out after the 15:55 minute, stop first if both are touched, costs 7.5e-5 of the price. Settings with fewer than 300 trades do not count. The bot is the setting 09:30 / 6 / 0.125 / 8 / 0.5.
**Known when:** range of earlier sessions before the open; move, clean score and side at the end of the measured minutes; entry after that; exits minute by minute.
**Luck model:** every day gets one random sign for all settings together (so settings stay as similar to each other as in reality): the trade is taken in the direction of the move or against it. 4,000 such histories, seed 3335. In each, the best of all 6,720 settings by t-value (average / standard error) is picked, as a search would.
**Result = share of random histories whose best t-value is at least the bot's own t-value** (not the best real setting's). Under 5%: the search alone does not explain the bot. 5% or more: it may be luck, and that goes on Jx's dashboard.
**What it cannot show:** ideas tried on other markets or of another kind are not in this grid, and costs, fills and the future stay open.

## Result (2 Jan 2027): the search alone does not explain the bot (`searchluck_20270102.txt`, repeated identically)
- **2016 on (main):** the bot has t 5.23 and is place 2 of 6,720 settings. The best setting of 4,000 random histories is typically at 2.93, 1 in 20 above 3.67, the highest 4.76. Share at least as good as the bot: **0 of 4,000** (limit 5%).
- **2010-15 (reported only):** +0.223 stops, t 1.61, place 62 of 5,040. As one rule that was not chosen on these years it beats 98.8% of the random histories; as the best of a search it would prove nothing (99.67% of the searches find better). So the older years support the direction of the effect, weakly.
- **Still open:** the size of the effect. A rule picked because it was near the top usually earns less afterwards than in the years it was picked on. Ideas of other kinds and on other markets are not counted in this grid.

## Correction 1 (2 Jan 2027, written before the repeat)
The outside audit is right: the first run kept days with 381 to 385 of the 386 minutes and filled the gaps, although the code calls them full. The repeat keeps only days with all 386 minutes. Settings, luck model, seed, limit (5%) and everything else stay the same. The repeat's result replaces the first one, whichever way it goes.
