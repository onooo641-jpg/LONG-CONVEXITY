# Outside audit of 2 January 2027 (another AI, pasted by Jx): every point checked

Scope of the audit: six files. It did not see the main simulator's rules, the settings files, the MT5 replays or the trial. Figures: first year, 2016-23 / 2024-26, slow FundingPips. Outputs: `docs/jx_runs/auditpoints_20270102.txt`, `auditluck_20270102.txt`, `handcheck_20270102.txt`.

| # | Point | Checked | Effect |
|---|---|---|---|
| 1 | Look-ahead | None found by the audit. `b - a > 8` needs nine minutes of prices in a day, always true on a trading day | none |
| 2 | The account check uses trades with reduced winners, not the raw ones | True and on purpose (winners cut to about 94.6 / 92.2%, stops filled worse). Without the cut: 3,458 / 5,105 instead of 2,868 / 4,180 | the plan is lower than the raw trades |
| 3 | Fills and costs simplified | True for `rawaudit`. The plan counts 3.08 points a trade; the trial's average was 3.23 on four trades. Bad stop fills are the separate stress | open until more real trades |
| 4 | News rule left out | True for my small check program only. The main simulator has it, and the bot waits the news minutes out. No news rule at all: 2,929 / 4,282. Rule without the waiting: 2,670 / 3,664 | already in the dashboard figures |
| 5 | $10 + 2% per payout, 2.5% card cost | Assumptions, deliberately on the high side; FundingPips only says "service fees, exchange rates, and network transaction fees" | known after the first payment and payout |
| 6 | 14 days counted from the opening day, the rule says first executed trade | The plan assumes a trade on the evening the account opens (Jx logs in the same day). One trading day later: 2,838 / 4,159, half-way day 65 instead of 64 | -1.0 / -0.5% |
| 7 | $154 not enforced after the first payout request | **Real error in `handcheck`**, fixed. The main simulator always counted it: highest own cash 154.0 / 153.8 | none on the dashboard |
| 8 | Wrong weekday in the made-up calendar | **Real error in `handcheck`**, fixed (day 0 is a Monday). The main simulator uses real dates | the check now gives 2,832 to 2,888 / 4,138 to 4,174, closer to 2,868 / 4,180 |
| 9 | Pieces of four weeks hide long bad periods | Pieces of 13 weeks: 2,750 / 4,200; 26 weeks: 2,659 / 4,212. Real history in one piece from every week: 2,845 / 5,426, below zero 26 / 5% | -6 to -9% in 2016-23, none in 2024-26 |
| 10 | EA defaults differ from the plan | True and harmless: the PC tool loads the settings files (09:35 signal, target 8, 1.4%, pass at 12%, clean mornings until the first payout). Checked file by file. Found on the way: `2_BOT_SETUP.md` named the every-morning file for a purchase by hand, corrected | none with START |
| 11 | One random side is a weak control | 10,000 random sides on clean mornings: as good as the bot 0.02% (2016-23) and 0.00% (2024-26); 2010-15, older prices: bot +0.205, 1.8% | supports the signal |
| 12 | Many settings were tried, no untouched period left | **True, stays open.** Only new trades can answer it | unknown |
