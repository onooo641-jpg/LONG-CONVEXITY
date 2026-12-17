# PREREG CFDFIRMS2 (2026-12-17): price the new CFD firms found in the Stage 0 screen

**Stage 0** (`docs/jx_runs/cfdfirms2_stage0_20261217.md`, 27 firms never screened before) + official render `cfd61`
(`data/public/prop7_render_cfd61.json.gz`). Facts used (OFFICIAL = firm's own page in cfd61; 3P = third party):

| Program (100K) | Fee | Eval | Funded | Payout | Notes |
|---|---|---|---|---|---|
| TTT Markets 2-Step | $499 (3P) | 8% / 5%, daily 4% equity, max 8% static (OFFICIAL) | daily 4%, max 8% static (FAQ: "2-Step ... measured statically"; one article says funded trails to start: context run) | every 14 days from first funded trade; split 70% first, 80% after; fee refunded with first payout (OFFICIAL) | EAs allowed, no approval; same EA on several TTT accounts = copy trading -> 1 account; 2-min min hold; MT5 restricted only US/Iran/NK (OFFICIAL) |
| SpiceProp 2-Step | EUR 499 = $549 (OFFICIAL, x1.10) | 7.5% / 5%, daily 5.5% then 4.5%, max 11% static (OFFICIAL) | daily 4.5%, max 11% | every 14 days, >= 4 days of +0.5% per cycle, >= EUR 100; payout delayed while one day > 30% of profit (modelled as: best day since last payout <= 30% of balance); split 80%; fee refunded with first payout (OFFICIAL) | EAs allowed; copying between own funded accounts banned -> 1 account; risk per idea <= 2%; Malaysia: restricted list not rendered (UNKNOWN -> "risk") |
| Funded Trader Markets 2-Step | $998 list (OFFICIAL page shows $998/$399; $399 context) | 8% / 5%, daily 4%, max 10% static (OFFICIAL) | same | UNKNOWN -> every 14 days (assumed, conservative vs on-demand); split 70% (OFFICIAL) | Malaysia OK (OFFICIAL country list); EA policy not rendered (UNKNOWN -> "risk"). 2-Step Plus not priced: 1% floating-loss "Shield" cuts the split on every full stop |
| IC Funded 2-Step Professional | $499 (3P; 40% promo running) | 10% / 5%, daily 5% EOD equity, max 10% static, 3 profitable days (OFFICIAL) | same; risk per idea <= 1.5% | bi-weekly, 3 profitable days per payout, split 80% (OFFICIAL says "up to 90%"; 80% used), fee refunded after the 3rd payout | Terms deny payouts for "disproportionate concentration of profits from one position ... or trading day" (flag); Malaysia UNKNOWN -> "risk" |

Not priced: Lux (29 active days, monthly payouts, multi-stage targets not rendered), Sway (fee/targets not rendered;
Malaysia is not on its restricted list), FTM 2-Step Plus (above). Out/unclear firms as in the Stage 0 notes.

**Model.** CFDVERIFY replay engine + CFDBEST setups, official-rule conventions (calendar news zeroing, cost 0.0075% of
price, one trade a day, breach on MAE vs static floor and daily limit (EOD-equity daily approximated intraday =
conservative), index leverage 1:20 assumed for all four (UNKNOWN), 1% risk (IC Funded cap 1.5%, SpiceProp cap 2%).
Engine additions (defaults keep existing programs identical; check: baseline book 2024-26 = 140,709): qualifying-day count
per payout cycle, funded consistency cap, first-payout split, fee refund on the n-th payout.

**Setting per program:** the CFDBEST Addendum A rule (each program picks its own setting from the 650 by the mean of its
3 worst calendar years 2016-23, ties by the 8-year mean).

**PASS (per program):** 2024-26 >= $10,000/yr per account, 2016-20 >= 0, NQ 2013-15 (never used) >= 0, and 2024-26 > 0
at 2x cost. A PASS with any UNKNOWN/"risk" item is a priced candidate only (rules gate); nothing is bought on it.
Reported: the steady $15K book plus each passing program (one account each), and with CFDHEDGE rule A.

Executable: `scripts/cfdfirms2_20261217.py`. Failures recorded once; passes re-run once and must match.

## Result (`docs/jx_runs/cfdfirms2_20261217.txt`): all four FAIL
Per account, $/yr 16-20 / 21-23 / 24-26 (NQ 2013-15): TTT 12,761 / 5,373 / 11,229 (-5,992: fails the never-used check);
SpiceProp 9,762 / 16,375 / 5,839 (2,402); FTM 9,703 in 21-23 but 777 in 24-26 (887); IC Funded 6,129 / 11,637 / 4,127
(1,593). None reaches $10K/yr in 2024-26 with the never-used window >= 0. Context: FTM at $399 2,866; TTT with a funded
floor that trails -525. The steady $15K book stays as it is (no additions). Engine additions left the baseline unchanged
(140,709).
