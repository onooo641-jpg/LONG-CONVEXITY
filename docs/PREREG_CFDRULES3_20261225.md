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

**Check 1:** 11 of 12 accounts equal the old engine to the cent in all 200 histories in both markets. Finotive Pro equals it in 43% / 66% and differs by 0.1% of profit on average, because its old replay counts the 7 days between payouts by date and the new one by the clock.
**Check 2 (`firms_rules_20261225.txt`):** the waits cost 0-9%; the news rule had been charged to firms that deduct nothing (Finotive, Venus, Prime, AIFO except Fed days, CMC, Audacity), which gives 5-20% back. Net change between the old and the official rules, 2016-23 / 2024-26, slow end: Finotive 1-Phase +4 / +17%, Pro +3 / +16%, Venus -2 / +4%, Prime +12 / +19%, Flex 0 / +2%, WSFunded -21 / -4%, BrightFunded -21 / -11%, FXIFY 0 / +16%, FTMO -6 / -3%, AIFO -3 / +3%, CMC -8 / +15%, Audacity +10 / +34%.
**Also found:** the published 57% column for these firms was at normal fills, while the FundingPips $10K figures are at 1 point worse fills. All tables now use 57% AND 1 point worse.
**Stage 1 and 2 (`firms_stage1_20261225.txt`, `firms_stage2_20261225.txt`):** PASS WSFunded, BrightFunded, AIFO, CMC. FAIL Venus (+21 / +19%, 13-21 days faster, but typical own cash one fee higher), FTMO (own cash), Flex (own cash), Audacity (profit). No arm at Finotive (both), Prime, FXIFY.

## Correction (written before the re-run)
The grid broke its own limit at WSFunded: its maximum risk per trade idea is 50% of the daily limit = 2.5% of the account, and the chosen arm risks 2.6%. Re-run for WSFunded only with 2.4% (x1.2), everything else as chosen, on seeds 321-324, same checks. If it fails, WSFunded keeps today's settings plus nothing.

## Part 3 result: futures firms
Lucid Flex: funded account "within 5-30 minutes", no fixed window, money within 2 business days, no trading stop found. Topstep: activation up to 30 minutes, no trading stop found. TTP Prime: agreement to sign, no time stated. Elevate X: funded account 24-48 business hours after KYC and the agreement: 1-2 trading days lost per pass, at most about 2% of its profit (estimate, not simulated). First money comes about 2 working days later than shown at all four. No figure changes.

**WSFunded correction result (`firms_wsf_20261225.txt`, seeds 321-324, repeated identically):** PASS at 2.4%: 18,419 -> 20,944 / 19,549 -> 22,868 a year, first money day 100 -> 92 / 106 -> 98. Files changed.

**Table on Jx's pages:** `firms_table_20261225.txt` (slow end, 57%, 1 point worse), written by `scripts/jx_table_20261225.py`. FundingPips $100K was added to it with its present one-file plan plus the news wait.
