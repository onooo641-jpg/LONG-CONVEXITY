# Batch D6 (durable track, non-prop, #705): #529's risk profile across all its unseen history — pre-registered 2026-11-28, before running

**Why:** #529 is the only ≥ $10K/yr non-prop candidate with durability evidence in three eras (HL 2023–26, Binance perps 2020–23 in D1,
Binance spot 2018–19 in D4). Before any money, the question is **how bad it gets**: monthly losses, drawdown and capital at risk. That
has never been measured on the unseen eras.

**Data and rule:**
- D1 and D4's #529 fills (Binance spot 2018-01..2019-12, Binance perps 2020-01..2023-05), with each era's costs.
- A $15,000 daily pot with pro-rata scaling when fills exceed it.
- The P&L from each fill is booked on its exit day.

**Measures (reported, per era and combined):**
- monthly P&L: mean, median, worst month, share of losing months;
- longest run of losing months;
- maximum peak-to-trough drawdown of cumulative P&L;
- the largest single-day loss;
- **capital needed** = the largest single-day fill notional (the sum of fill sizes on one day, capped by the pot), with a margin of
  1× (spot) or 1/3 (3× perp leverage).

**Pass ("tolerable for a $15K account"):** all of
- worst month ≥ −$3,000;
- max drawdown ≥ −$6,000;
- losing months ≤ 35%;
- combined mean monthly P&L ≥ $500.

**Script/output:** `scripts/batch_d6_20261128.py` → `docs/jx_runs/batch_d6_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d6_20261128.txt`, re-run identical): **TOLERABLE for a $15K account**

| Era | Months | Mean / median per month | Worst month | Losing months | Longest losing run | Max drawdown | Worst day |
|---|---|---|---|---|---|---|---|
| Binance spot 2018–19 | 24 | $3,531 / $2,666 | −$1,523 (2019-02) | 4% | 1 | −$1,523 | −$1,933 |
| Binance perps 2020–23 | 40 | $2,687 / $1,492 | −$1,002 (2022-05, LUNA) | 5% | 1 | −$1,002 | −$3,128 |
| **Combined** | **64** | **$3,003** | **−$1,523** | **5%** | 1 | **−$1,523** | — |

- **Capital:** the largest one-day fill notional hit the $15K pot cap. That is $15K on spot, or about $5K margin on perps at 3×.

**Caveats:**
- These are **Binance** volumes. HL's fills are fewer: its 2023–26 OOS backtest was $26.7K/yr, about $2.2K/month.
- Fills assume a resting bid is hit when the daily low trades 0.5% through, at min($1,500, 1% of day volume).
- Losses are concentrated on crash days that keep falling (worst day −$3.1K).
- The HL forward test (from 2026-12-01) still decides go-live.
