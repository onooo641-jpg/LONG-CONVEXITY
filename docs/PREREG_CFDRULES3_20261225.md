# CFDRULES3 (25 Dec 2026): the same missing rules, and the same speed-up, at the other 12 CFD accounts

Jx: "As for other prop firms as well." Same method as `PREREG_CFDRULES2_20261225.md`.

## Part 1: independent simulator for all firms (`scripts/firms_rules_20261225.py`)
One account at a time, adopted sizes and settings of `scripts/allfirms_20261223.py`, edge 57%. Written new; shares only the trade table and the shuffled histories.
**Check 1:** with the old rules it must equal the old engine history by history (profit, fees, first payout day). A difference is traced.
**Check 2:** official rules, as read on the firms' own saved pages (slow end / quick end; "assumed" = the firm gives no time):

| Account | Pass -> funded account, working days without a trade | No trading after a request, working days | Money after, working days | First / next request | Smallest request | News, funded | Date |
|---|---|---|---|---|---|---|---|
| Finotive 1-Phase, Pro | 2 / 1 assumed (KYC) | 0: "Keep trading even while your payout is processed" | 5 / 1 (withdrawals on Fridays) | on demand / 7 days | 1% | directional trade allowed, nothing deducted | open |
| Venus | 2 / 1 (48 h) | 2 / 1 (read-only; up to 48 h) | 4 / 2 | 14 / 14 days, 5 trading days | $100 after split | fine below 25% margin | open |
| Blueberry Prime | 2 / 1 assumed | 0 / 0 (nothing found; 3 / 1 in the slow stress) | 5 / 2 assumed | 14 / 14, 3 days of 0.5% | $100 | only opening inside 2 minutes is banned | open |
| Blueberry Flex | same | same | same | 14 / 14; 4 trading days for the first payout if one trade made over 60% of the target | 1% | bot sits out news days | open |
| WSFunded Ultra | 2 / 1 (48 h, then a contract) | 2 / 1 (read-only until paid, 48 h) | 2 / 1 | 15 / 10, 4 trading days | $100 | +-4 minutes, profit deducted | open |
| BrightFunded | 3 / 1 assumed (security check, contract) | 1 / 0 (24 h, a new account is issued) | 3 / 1 | 14 / 14 | none | +-5 minutes, profit deducted | open |
| FXIFY Pay Later | 3 / 1 assumed (KYC, contract) | 3 / 1 (3 business days) | 5 / 2 | after 7 days of 0.5% | $50 | +-2 minutes restricted, penalty not stated: win counts zero | open |
| FTMO Swing | 2 / 1 (review 1-2) before phase 2 and before funded | 2 / 1 (review 1-2) assumed | 4 / 2 | 14 / 14 ("or any following day") | $50 | none on Swing | open |
| AIFO | 1 / 1 | 3 / 1 | 6 / 2 | 14 / 14 | $100 | +-5 minutes, Fed days only in bot hours | open |
| CMC Direct | 2 / 2 (first request from 48 h) | 1 / 1 (24 h decision) | 3 / 1 | on demand / 24 h | $50 | allowed | open |
| Audacity | 2 / 1 assumed | 3 / 1 assumed ("refrain from trading until profits disbursed") | 5 / 2 | 14 / 14, best day at most 50% | $100 | allowed | open |

Daily limit from the day's starting balance or equity where the firm says so (all but FTMO, Venus, Audacity, Prime: % of the initial size). Two-phase accounts wait the same time between phases as FTMO states 1-2 days: 1 day (quick 0).
News calendar and news wait as in CFDRULES2. Old engine: every 10:00 winner on its news days paid nothing at EVERY firm except FTMO Swing, also where the firm deducts nothing; that is corrected in the firms' favour here.
Transfer cost: $15 under $500 is left out as before at $100K.

## Part 2: speed, one account per firm, same or higher profit
Arms: smallest request (firm's minimum, 1%, 2%, 3%, 5%); challenge risk (adopted; x0.8; x1.15; x1.3, inside each firm's written risk and leverage limits: Flex at most 1% a trade, WSFunded, Prime and BrightFunded 8x, Pro 10x); funded risk until the first payout (adopted; x0.75; x1.25); pause at the request level (off, 2, 3, 5%); news wait (only where profit is deducted).
**Stage 1** 2016-23, seeds 301-302 (400 histories), slow end: among the arms with profit/yr, first-year typical >= today's plan; own cash typical and 95% <= today's; red <= +1 point: the fewest typical days to money received; ties (within 2 days) to the higher profit. An arm must save at least 5 days or add 5% profit, otherwise nothing changes at that firm.
**Stage 2** seeds 311-314 (800 a market), both markets, slow and quick, edge 57%, full and 1% bad stops: PASS = days not higher (and lower in at least one market or profit +5% in both), profit and first-year typical >= 99% of today's, own cash not higher, red <= +1 point.
No follow-up set. All decisions use the clock, the closed balance and the price at that moment.

## Part 3: futures firms (Lucid Flex, Elevate X, TTP Prime, Topstep; strategy Z)
Desk check of the saved official pages for account opening waits, trading while a payout is processed and money arrival; the effect is priced if a rule was left out. No setting change.
