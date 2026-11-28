# Batch R1 (robustness track, #713): #529 under harsher fill and cost assumptions, all three eras — pre-registered 2026-11-28, before running

**Why:**
- #529 is the only ≥ $10K/yr non-prop candidate. It is durable in three eras (D1, D4) with tolerable risk (D6).
- The assumption most likely to fail live is **fill realism**. Backtests fill a resting bid when the daily low trades **0.5%** through
  it, at full size (min($1,500, 1% of volume)). Live queues and thin books may need deeper prints, or fill only partly.

**Eras (each with its registered costs):**
- Binance spot 2018–19 (D4 data);
- Binance perps 2020-01..2023-05 (D1);
- HL 2023-06..2026-10 (WK/WK2 data, `uncharted_385_candles`, HL costs 0.015% + 0.045%).

| Scenario | Change |
|---|---|
| base | as registered (0.5% through, full size, costs × 1) |
| S1 | **1.0% through** |
| S2 | **2.0% through** |
| S3 | **half size** unless the low trades ≥ 1% through (queue-position haircut) |
| S4 | **costs × 3** |
| S5 | S2 + S3 + S4 combined (worst case) |

**Pass ("robust"):**
- In **every era**, scenario S5's mean per fill > 0 and its $/yr ≥ 50% of base.
- Every scenario is reported for every era.

**Script/output:** `scripts/batch_r1_20261128.py` → `docs/jx_runs/batch_r1_20261128.txt`, re-run identical.
