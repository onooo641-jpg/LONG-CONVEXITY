# Batch R2 (robustness track, #722–#723): #529 fill size against the volume actually traded at the wick; #536 under R1's stresses — pre-registered 2026-11-28, before running

**Why:**
- R1 showed #529 survives needing deeper prints and higher costs. One assumption is still untested: **size**.
- Backtests fill min($1,500, 1% of the *whole day's* volume). But a wick often lasts minutes, and only the volume traded *while
  price was at or below the bid* can fill a resting order.
- #536 (new-listing wick bids, durable on 2020–23 perps in D3) has never had R1's fill and cost stresses.

| # | Check | Rule |
|---|---|---|
| 722 | **#529 wick-volume size cap** | Binance USD-M 2020-01..2023-05 (D1 rules and costs). For each fill, **wick volume** = the sum of USD volume of that UTC day's hourly bars whose low ≤ the bid level (`batchd3_binance_1h`). **Realistic size** = min(registered size, 10% of wick volume). Also reported: the share of fills whose wick lasted only one hour, and the share whose cap binds. Fills with no hourly data are dropped and counted. |
| 723 | **#536 under R1 stresses** | Binance USD-M 2020-01..2023-05 (D3 costs) and HL 2023-06..2026-10 (HL costs 0.015% + 0.045%): base vs **2% through + costs × 3**. Rules otherwise as #536 (first 30 days of a new listing, bid at previous close × 0.85, exit at the close, $1,500 / 1% of volume, $15K pot). |

**Pass ("robust"):**
- **#722:** realistic-size $/yr ≥ 50% of the registered-size $/yr **and** ≥ $10,000/yr. Mean per fill is unchanged by construction.
- **#723:** in both eras, the stressed mean per fill > 0 and the stressed $/yr ≥ 50% of base.

**Script/output:** `scripts/batch_r2_20261128.py` → `docs/jx_runs/batch_r2_20261128.txt`, re-run identical.
