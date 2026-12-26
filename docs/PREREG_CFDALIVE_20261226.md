# CFDALIVE: the spare again, now with the 30-day inactivity rule (26 Dec 2026)

CFDHIDDEN showed that CFDRELAY, CFDRELAY2 and CFDCROSS missed a rule: an account without a completed trade for 30 days is closed. Alone 0-0.1% of accounts get there; with a spare 3-18% do. **The earlier PASS results do not count until this test.**
**Model:** each account has a clock (purchase or last trade). At 30 calendar days (AIFO 21, its freeze) the account is lost and must be bought again, like a failure; also for the account alone.
**Fix, fixed value, no grid:** an account without a trade for 14 days or more goes first that day; otherwise the order stays (funded first, then older). It still trades only when its own rules allow. Known at each decision: dates of past trades.
**Cells:** all 11 mains with a FundingPips spare (R = 4), seeds 1051-1056 (fresh), both periods, slow and quick, edges 57% / full / bad. Compared with the main account alone under the same rule. "No fix" is shown at the 57% edge for information.
**PASS** as in CFDCROSS stage 2: "not worse" and at least +3% in all four 57% cells, profit not lower with the full and the bad edge. Passes repeated.

## Result (26 Dec 2026)
Old loss limits: PASS at 10 mains, FAIL at FundingPips + FundingPips (typical own cash 145 to 149 in slow 2016-23, bad-case cash in quick 2016-23). After CFDHIDDEN part D the same test was run on the corrected engine (same seeds, no rule changed): **PASS at all 11**. Because the engine changed after the first look, FundingPips + FundingPips is reported as borderline.

## Bot build (v1.36, written before the replay run)
Two bots on one PC exchange one small file each. Order per day as tested: quiet for 14 days first, then funded, then bought first. The first says "traded" or "out"; the other trades only after "out" (1 to 3 seconds later). Other bot not running that day: go alone. Running but silent: no trade.
Check (MT5 replay on 2023-26 US100 bars, the harness plays the other account in nine situations, restart at 10:00 every day): who trades and at which minute must equal an independent Python account on every day, and the trades must be the plain bot's. Bar: 0 mistakes. All earlier checks (us, eu, h2, pass, pause, nwait, clean, clock, bands) must stay at 0.

**Result (run 51918213062):** 796 days, 249 trades, 0 mistakes; earlier checks still at 0. Open: two real terminals side by side (needs Jx's PC).
