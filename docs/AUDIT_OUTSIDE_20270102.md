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

## Second round (2 January, the auditor's reply)
| Challenge | Answer |
|---|---|
| Run the account both ways on the winner cut, same draws, everything else the same | That is how point 2 was run (same seeds 3329 to 3332, same histories). Winners cut / not cut: paid 72.4 / 75.3% and 89.5 / 90.8%; typical day 64 / 59 and 64 / 60; below zero 29.6 / 26.1% and 11.2 / 9.5%; typical year 2,708 / 3,506 and 4,315 / 5,314. The cut is worse on every one of them |
| Compare with the whole search, not with random sides of one rule | New test SEARCHLUCK, registered before the run: none of 4,000 random histories had a best setting (out of 6,720) as good as the bot, 2016 on. 2010-15 alone is too weak to prove it. [Details](PREREG_SEARCHLUCK_20270102.md) |
| Weekday fix tested independently | `tests/test_handcheck.py`, compared with numpy's working-day calendar; the test fails with the old line |
| $154 over the whole cash ledger | Same test file (only losses; wins first, then only losses); main simulator's highest own cash 154.0 / 153.8 over 8,000 histories |
| News rule in the main program | `scripts/fp10k_20261225.py`: news minutes and the waiting at lines 95 to 106 (`_P["cal"]`, `_newswait`), the deduction on the funded account from line 340 on (`a.news`, `a.nwait`); effect measured in `auditpoints` |
| START loads the tested settings | `tests/ps/setup_mt5.ps1` and `auto_pc.ps1` run START on Windows with the real ZIP (GitHub run 53174206601, success). Which file for which stage: `auto_pc/setup.ps1`, `Get-Set` |
| Payout clock with real first-trade dates | Point 6, last column: clock started at the first funded trade of each history |
| Trial and purchase | Agreed: a trial shows execution only, not profit and not that a payout will be approved |
| Stop optimising | Agreed: `FREEZE_20270102.md` |

## Third round (2 January): two points, both right, both fixed
| Point | Fix | Effect |
|---|---|---|
| SEARCHLUCK kept days with up to 5 missing minutes | Only days with all 386 minutes; correction registered before the repeat | None from 2016 on (no such day existed): still 0 of 4,000. 2010-15 loses two days, same verdict |
| The cash test looked at the final result, not at the highest sum paid in | `tests/test_handcheck.py` now adds up the cash book at every purchase and counts a payout only from the day it arrives; 3,000 histories, more than 300 of them buy again after a payout request. With the old limit the test fails | Own cash stays within $154.50 in all of them; first-year figures unchanged |

## Fourth round (2 January): one point, right, fixed
SEARCHLUCK checked only the closes of the 386 minutes; a missing high, low or open would have been filled with the close. Now open, high, low and close must all be there, nothing is filled in any more, and the program stops if a value is missing. The price file has none: 4,898,175 minutes, 0 missing values, 0 double minutes, no high below or low above its open or close. Repeat: every figure identical.
Data check: `scripts/datacheck_20270102.py`, output `docs/jx_runs/datacheck_20270102.txt`.

**Status, in the auditor's words:** all identified code issues are fixed. This does not prove the whole codebase free of errors. Fills, fees, continued profitability and FundingPips payouts are unverified until there are real trades and a real payout.
