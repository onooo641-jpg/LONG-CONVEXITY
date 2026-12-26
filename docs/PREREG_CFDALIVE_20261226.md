# CFDALIVE: the spare again, now with the 30-day inactivity rule (26 Dec 2026)

CFDHIDDEN showed that CFDRELAY, CFDRELAY2 and CFDCROSS missed a rule: an account without a completed trade for 30 days is closed. Alone 0-0.1% of accounts get there; with a spare 3-18% do. **The earlier PASS results do not count until this test.**
**Model:** each account has a clock (purchase or last trade). At 30 calendar days (AIFO 21, its freeze) the account is lost and must be bought again, like a failure; also for the account alone.
**Fix, fixed value, no grid:** an account without a trade for 14 days or more goes first that day; otherwise the order stays (funded first, then older). It still trades only when its own rules allow. Known at each decision: dates of past trades.
**Cells:** all 11 mains with a FundingPips spare (R = 4), seeds 1051-1056 (fresh), both periods, slow and quick, edges 57% / full / bad. Compared with the main account alone under the same rule. "No fix" is shown at the 57% edge for information.
**PASS** as in CFDCROSS stage 2: "not worse" and at least +3% in all four 57% cells, profit not lower with the full and the bad edge. Passes repeated.
