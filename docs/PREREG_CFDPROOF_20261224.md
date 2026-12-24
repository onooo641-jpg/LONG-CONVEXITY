# CFDPROOF (24 Dec 2026): measure the edge without assumptions

Jx: "cautious" and "70%" are assumptions; what can verify it? Diagnostic: the bot's settings do not change.

- **Data:** NQ 1-minute 2013-2026 (28 Oct), code of `cfdluck2_20261224.trade`. Settings: entry 09:35, 09:40, 09:45, 09:50, 10:00, 10:15, 10:30; stop 0.05, 0.075, 0.10, 0.125, 0.15, 0.20; target 3, 4, 6, 8, 10 x = 210.
- **1. Luck of picking.** Reality check: 5,000 re-drawn histories (4-week blocks, all settings on the same days, each setting's own average removed). How often does the best t value of 210 worthless settings reach the best real one, and the bot's?
- **2. Measured shrink.** 14 calendar years split into every 7 + 7 combination (3,432). Pick the best setting (highest t) on one half, measure it on the other half. Reported: average result on the picking half and the other half, their ratio = the share of an edge that survives picking; share of splits where the picked setting is below the middle of all settings on the other half, and below 0.
- **3. The bot's own setting:** average in each of the 3,432 halves, share of halves above 0. NQ 2010-12 and 29 Oct - 1 Dec 2026 apart, as data outside this window.
- **Reading, fixed now:** the edge is "real beyond picking" if the bot's t value is reached by worthless settings in at most 5% of histories in 1. The measured ratio of 2 replaces the 70% guess, whatever it is.
- **Limit:** more kinds of strategies than these 210 were tried in this project, so the check is a floor on the luck of picking. Only new trades are free of it.
