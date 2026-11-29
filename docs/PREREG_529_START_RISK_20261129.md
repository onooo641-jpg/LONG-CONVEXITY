# PREREG 2026-11-29: #529 "money needed to start" (the prop-style start analysis, applied to #529)

**Question.** If Jx starts #529 with a $15K pot in a given month, how deep can it go below the starting money, how often is it still
down after 12 months, and how long until it is back above the start? This is the #529 equivalent of the prop start-budget analysis
(`docs/AUDIT_PRE_LIVE_20261126.md` B; ledger B850).

**Data and rule.**
- #529 exactly as registered (#389 + #522 on one $15K pot; WK2).
- **Harsh fills (S5):** price must trade 2% through the bid, costs × 3.
- **Venues:**
  - (a) **Hyperliquid** 2024-02..2026-10, HL costs;
  - (b) **Binance USD-M** 2020-01..2026-10 (`uncharted_389_binance_ohlc`, the R6/D1 data), Binance costs. This is the longer
    stress path, including the 2025–26 crash era.
- **Starts:** each month, from the first of the month, up to 12 months before the data ends.
- **Per start:**
  - deepest cumulative loss (cumulative daily P&L from the start, minimum including 0);
  - P&L after 12 months;
  - days until cumulative P&L first turns positive.

**Report:**
- deepest loss median, 1-in-4, 1-in-10 and worst;
- share of starts losing after 12 months, and the median 12-month P&L;
- median days to positive.

**Sizing rule (set now):** recommended reserve = the 1-in-10 deepest loss on the **Binance** path (the harsher one). If any start's
12-month P&L is below −$5,000 (a third of the pot), flag it as a "pot at risk" scenario.

```
uv run python -m scripts.start_risk_529_20261129 | tee docs/jx_runs/start_risk_529_20261129.txt
```
