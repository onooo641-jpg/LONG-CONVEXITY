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
