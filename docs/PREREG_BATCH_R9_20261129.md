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

## Result (2026-11-29; `docs/jx_runs/batch_r9_20261129.txt`, re-run identical)

| # | Edge | Base | S5 / harsh | Verdict |
|---|---|---|---|---|
| 767 | #636 Paradex wick bids | 210 fills, +5.84%, $4,649/yr | 162 fills, +5.27%, $3,429/yr (74%) | **ROBUST** |
| 768 | #683 new-listing hourly bids | 2,054 fills, +0.46%, $4,154/yr | 1,636 fills, **−0.51%**, −$3,686/yr | **NOT ROBUST** |
| 769 | #529 rule on **dYdX** | 3,318 fills, +6.90%, $33,417/yr | 2,714 fills, **+7.23%**, $27,698/yr (83%) | **ROBUST** |
| 769 | #529 rule on Aster | 4,143 fills, +2.76%, $33,843/yr | 3,346 fills, +1.46%, $13,732/yr (41%) | NOT ROBUST |

**Diversification (#769):**
- Daily P&L correlation vs HL #529: dYdX 0.25 (813 active days), Aster 0.30.
- Monthly (S5): HL–dYdX −0.04, HL–Aster 0.11, HL–#636 0.30.

**Combined book (#770):** HL + dYdX + Aster #529 at $15K pots each, plus #636 and #683, 2024-02..2026-10.
- **Base:** about $106.6K/yr, worst month +$616.
- **S5:** about **$55.8K/yr**, worst month **−$4,844** (2026-06), 9% losing months, max drawdown −$4,844.
- **Without #683** (not robust): S5 ≈ $59.9K/yr.

**Reading:**
- **#683 is downgraded.** Its profit sits entirely in shallow fills; requiring a 1% print through the bid turns it negative. Keep it
  only as a forward log; drop it from the live plan.
- **Aster** loses most of its edge under harsh fills: keep as a forward log only.
- **dYdX** is the important result: as strong as HL under harsh fills and nearly uncorrelated month to month.
  - **Caveat:** dYdX books are thinner, and daily lows could be single prints. A minute-level check (R10, as R8 did for Binance) is
    needed before relying on it.
  - dYdX is **not** on the SC Malaysia alert list and does not restrict Malaysia (help page 2026-04-23).
