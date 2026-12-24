# CFDPROOF (24 Dec 2026): measure the edge without assumptions

Jx: "cautious" and "70%" are assumptions; what can verify it? Diagnostic: the bot's settings do not change.

- **Data:** NQ 1-minute 2013-2026 (28 Oct), code of `cfdluck2_20261224.trade`. Settings: entry 09:35, 09:40, 09:45, 09:50, 10:00, 10:15, 10:30; stop 0.05, 0.075, 0.10, 0.125, 0.15, 0.20; target 3, 4, 6, 8, 10 x = 210.
- **1. Luck of picking.** Reality check: 5,000 re-drawn histories (4-week blocks, all settings on the same days, each setting's own average removed). How often does the best t value of 210 worthless settings reach the best real one, and the bot's?
- **2. Measured shrink.** 14 calendar years split into every 7 + 7 combination (3,432). Pick the best setting (highest t) on one half, measure it on the other half. Reported: average result on the picking half and the other half, their ratio = the share of an edge that survives picking; share of splits where the picked setting is below the middle of all settings on the other half, and below 0.
- **3. The bot's own setting:** average in each of the 3,432 halves, share of halves above 0. NQ 2010-12 and 29 Oct - 1 Dec 2026 apart, as data outside this window.
- **Reading, fixed now:** the edge is "real beyond picking" if the bot's t value is reached by worthless settings in at most 5% of histories in 1. The measured ratio of 2 replaces the 70% guess, whatever it is.
- **Limit:** more kinds of strategies than these 210 were tried in this project, so the check is a floor on the luck of picking. Only new trades are free of it.

## Result (24 Dec, repeat run identical)
1. Bot +0.175, t 3.61, rank 7 of 210; worthless settings reach that in **1.6%** of histories -> **real beyond picking** by the rule above. 72% of settings above 0, middle setting +0.037.
2. Picked half +0.233, other half +0.123 -> **53% survives**; other half at or below 0 in 2.0% of splits, below the middle setting in 6.0%. This replaces the 70% guess.
3. Bot's setting above 0 in all 3,432 halves (worst +0.064); years below 0: 2015, 2018. Outside the window: NQ 2010-12 +0.178 (181 trades), Nov 2026 +0.338 (22 trades).
- Forward log (`data/forward/cfd_log.csv`, OD575 plain) 10-23 Dec 2026: 10 trades, +16.7 R before costs.
