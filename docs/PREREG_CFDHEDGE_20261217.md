# PREREG CFDHEDGE (2026-12-17): CFD book that never holds against Z

**Why.** Jx plans Z on Lucid (NQ futures) and the CFD book (US100) side by side. Lucid's rules ban hedging across accounts,
including at other firms (rules gate: "risk", support.lucidtrading.com 11404734). Measured before this prereg (2024-26,
Z at $1,300 risk, CFDSCALE OD0950 trades): Z fills overlap a CFD trade in time on 215 days, 181 of them in the opposite
direction. Z stays exactly as it is (it is the base); only the CFD book changes.

**Rule A (quoted).** The CFD account must be flat whenever Z has an opposite order resting or an opposite position open.
- At the CFD decision time (close of the signal bar): if a Z order of the opposite direction is resting (from `valid_from`
  until filled or `expires_at`) or a Z position is open (fill to exit) -> no CFD trade that day.
- If an opposite Z order becomes valid while the CFD trade is open -> the CFD trade closes at the close of the last bar that
  ended at or before Z's `valid_from` (before Z can fill).
- Same-direction Z orders/positions change nothing.
Knowable: Z's orders are known when they are placed (`valid_from`), so the MT5 bot can read them from the bot's shared
hedge registry on the same PC. Z orders that never fill still force the CFD flat (conservative).
**Rule B (reported only).** As A, but when a Z order/position exists at the CFD decision time, the CFD trade takes Z's
direction instead of skipping.

**Data and costs.** Z orders from `ideas_orders_NQ.parquet` simulated with `simulate(..., BacktestConfig(risk_per_trade_usd=1300))`;
CFD book = CFDSCALE (f 0.125) on NQ, CFDVERIFY replay engine, $15K book. Two rule sets: CFDSCALE rules, and the official-rule
re-price of CFDVERIFY Addendum B with the calendar news reading (FundingPips leverage 1:5 and 1:20).
**Report:** $15K book $/yr 2016-20 / 2021-23 / 2024-26 for no filter, A and B; days skipped and closed early; check that A
leaves zero overlapping opposite exposure. **Reading:** A is the version to trade alongside Z if it leaves the book's
2024-26 figure >= 50% of the unfiltered one and every window >= 0; otherwise running both at once is not recommended.
