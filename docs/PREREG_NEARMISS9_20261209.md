# PREREG NEARMISS9 (2026-12-09): confirm or kill the three PROPSEARCH9 near-misses on data never used to pick them

**Why:** Jx asked about three setups that missed the PROPSEARCH9 bar or were picked after seeing results:
- Z on Elevate X: +$21.7K/yr in 2024–26, but $32K cash.
- Z on TradeDay: +$7.2K/yr, with $26K cash.
- Session streams on FTMO Pro: +$5.4K/yr with $5.1K cash, but not the cell the rule chose.

Each was the best of about 6–12 cells per firm across 5 firms, so its figures carry selection bias. This test fixes
the cells now and judges them on data that played no part in picking them.

## Fixed cells (no further choice)

| Cell | Firm rules (unchanged from PROPSEARCH9) | Strategy | Risk |
|---|---|---|---|
| E1 | `ps9_elevate_20261209.STD`, soft $1,000 daily cap | Z | $1,300 |
| E2 | same | Z | $900 |
| T1 | `ps9_tradeday_20261209.PLANS["EOD"]` | Z | $900 |
| F1 | `ps9_ftmo_20261209.PLANS["Pro"]` (hard $1,000 daily limit inside the rules) | Session (5 streams, one per account) | $900 |

Engine, costs, FX, CrossTrade ($588/yr), repo commission are as in PROPSEARCH9. Every figure is the worse of on-time
and 1-minute-late.

## Data
- **EARLY = 2010-06-07..2016-01-01**: never used for any choice in this branch's searches. Z and W books are built on
  all 1-minute bars (the `C875._bars` 2015-12 cut removed). The session streams come from `C892.own_books`, which
  already cover all years. Their absolute range filters leave almost no trades before 2014 (#889: 4–125 per stream).
- SEARCH 2016–20, VALIDATE 2021–23 and HOLDOUT 2024–26 are reported as before.

## Account count (fixed before seeing 2024–26)
- N = the largest of 1..cap (Elevate 5, TradeDay 5, FTMO 3) whose VALIDATE (2021–23) max cash is ≤ $15,000.
- Known at the end of 2023. If no N fits, N = 1.

## Elevate news bound (E1, E2)
- Elevate Phase 2 requires being flat from 1 minute before to 1 minute after HIGH-impact news. There is no historical
  calendar in the repo.
- Upper bound: drop every Z trade whose open interval touches 08:29–08:31, 09:59–10:01 or 13:59–14:01 New York time on
  ANY weekday. This covers far more than the real rule.
- Applied to both phases (stricter than the rule), then re-priced at the same N.

## Pass (all must hold, per cell)
1. EARLY $/yr ≥ $0 at N.
2. VALIDATE $/yr ≥ $0 at N.
3. HOLDOUT $/yr ≥ $3,000 at N.
4. Max cash over EARLY, VALIDATE and HOLDOUT ≤ $15,000 at N.
5. Elevate cells only: conditions 1–4 also hold with the news bound.

Other rules:
- F1 with fewer than 100 EARLY trades across its streams is **UNJUDGED** (not a pass): only forward data can confirm it.
- **Coin flip** per cell (information only): 1 account, VALIDATE, 200 runs, seed 1.
- No cell is promoted from this test if it fails any condition; no condition changes after seeing output.

## Decision times
- Entries, sizes and exits come from each strategy's own bars.
- Account buys, resets and payouts are decided from the account state at each trade's close.
- N uses VALIDATE only.
- The news bound uses clock times only (known in advance).
- No trade is dropped or kept by its outcome.

## Records
- Command: `uv run python -m scripts.nearmiss9_20261209 | tee docs/jx_runs/nearmiss9_20261209.txt`.
- Re-run once and confirm identical output.
- Rows: FIGURES_LEDGER NM9, CANDIDATES NM9, a NOTES_JX line.

## Addendum A (mechanical, after a broken run 1, before any valid 2010–15 figure)
- **What broke:** run 1 had 0 Z trades in 2010–15. Removing the `C875._bars` cut was not enough, because
  `own_portfolio_822._filled` also drops trades before its `LO` = 2016-01-01. So run 1's 2010–15 column was $0 for
  every Z cell, and its "PASS" rows passed condition 1 with no data.
- **Fix:** the script sets `M.LO = "2010-06-07"`. `LO` is used only by `_filled`. The guard "fewer than 100 trades in
  2010–15 → UNJUDGED" now applies to every cell, not only F1, so an empty window can never pass.
- **Disclosure:** run 1 showed the 2016–26 columns and N for each cell, with no valid 2010–15 figure. The cells, N rule,
  windows and pass conditions are unchanged; run 1 is discarded.

## Result (2026-12-09, `docs/jx_runs/nearmiss9_20261209.txt`, re-run identical)
**FAIL, all four cells.** Each loses money in 2010–15, the period never used to pick them:
- E1 Elevate Z $1,300 (N = 2): −$1,799/yr in 2010–15 (−$1,790 with the news bound).
- E2 Elevate Z $900: −$1,691.
- T1 TradeDay Z $900: −$1,963.
- F1 FTMO Pro session $900 (N = 3, 133 trades): −$1,911.

Context:
- E1 is the strongest cell: positive in every window since 2016 (+$2.6K, +$4.7K, +$8.3K/yr), $13.8K cash on 2 accounts.
  The news bound does not hurt it (2024–26 +$11.7K).
- Z had no edge in 2010–15 at any firm (#869 also showed this), so this is a risk that every Z plan shares, not only
  Elevate.
- Coin flip on one account, 2021–23: E1 real $2,695 vs flip median $297 (60% > 0); F1 $782 vs −$1,565 (16%).
