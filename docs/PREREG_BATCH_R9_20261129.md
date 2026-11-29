# Batch R9 (robustness track, #767–#770): harsh-fill checks for the #529 add-ons and the combined book — pre-registered 2026-11-29, before running

**Why:** R1 put #529 through harsh fills. Its add-ons and the combined book never had the same treatment.

**Harsh scenario "S5"** (as R1): a fill needs the low to trade **2% through** the bid (registered: 0.5%), and **costs × 3**.

| # | Check | Data | Rule |
|---|---|---|---|
| 767 | **#636 Paradex wick bids** under S5 | Paradex hourly → daily: R5 (2024-01..2026-02) + NF23 (2026-03..11) | #520 rule (B14 `wick(d,"vol")`), zero fees → S5 costs = 3 × (0.02% + 0.05%) |
| 768 | **#683 new-listing hourly bids** under harsh fills | Binance new listings 2023-06..2026-10 (R3 data) | bid at the previous hour's close × 0.92; harsh = low ≤ bid × (1 − **1%**) (registered 0.2%) and costs × 3 (0.21%) |
| 769 | **#529 rule on dYdX and Aster** under S5, plus daily-P&L correlation with HL #529 | NF35 daily data, HL `uncharted_385_candles`; overlapping window 2023-11..2026-10 | D1/R1 `_fills` (#389 + #522 combined), venue costs 0.02% + 0.05% |
| 770 | **Combined book** (HL #529 $15K pot + dYdX + Aster #529 $15K each + #636 + #683) | as above, 2024-02..2026-10 | monthly P&L sum under base and under S5: mean, worst month, losing months, max drawdown; correlation matrix of monthly P&L |

**Pass ("robust"):**
- **#767–#769:** S5 mean per fill > 0 **and** S5 $/yr ≥ 50% of base, per venue/edge.
- **#770 (report only):** combined S5 worst month and max drawdown as a share of the total pots; diversification judged from the
  monthly correlation matrix.

**Script/output:** `scripts/batch_r9_20261129.py` → `docs/jx_runs/batch_r9_20261129.txt`, re-run identical.
