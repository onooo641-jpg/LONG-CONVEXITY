# PREREG Batch D12 #776 (2026-11-29): durable test of #397 cascade-day reversal

**Why.** #397 passed Stage 1 on Hyperliquid 2023–26 (26 events, +3.27%) and Stage 2 on Binance USD-M 2020–26 (72 events, +3.73%,
t 2.69). It has **never been run on 2018–19**, the crypto winter before perps. It has also never been broken down by year to check that
the 2020–26 result is not one era.

**Rule (unchanged, `docs/PREREG_UNCHARTED_WAVE3_20261125.md`):**
- A **cascade day** is one on which ≥ 25% of eligible markets (≥ 30 days old, with a previous close) print a low ≥ 15% below the
  previous close.
- Buy an equal-weight basket of the markets that wicked, at that day's close, and hold 3 days.
- A cascade day inside a running hold is skipped.

**Data:**
- **(a) Binance spot, USDT pairs only,** 2018-01-01..2019-12-31 (`batchd4_binance_spot_1d.parquet`). BTC-quoted pairs are
  excluded: their lows are in BTC terms, which would change the 15% test. Costs: 2 × 0.1% spot fee.
- **(b) Binance USD-M perps,** 2020-01..2026-10 (the Stage 2 data and costs, 2 × 0.045%), broken down **by calendar year**.

**DURABLE if both hold:**
- (a) ≥ 5 events, mean ≥ +2%, and ≥ 60% positive;
- (b) no calendar year with ≥ 3 events has a mean below −2%.

Otherwise NOT DURABLE. Fewer than 5 events in (a) means "not testable in 2018–19".

```
uv run python -m scripts.batch_d12_20261129 | tee docs/jx_runs/batch_d12_20261129.txt
```

## Result (2026-11-29; `docs/jx_runs/batch_d12_20261129.txt`, re-run identical): **NOT DURABLE**
**Check:** the perps run reproduces the registered Stage 2 exactly (72 events, +3.73%, t 2.69).

- **(a) Binance spot 2018–19** (92 USDT pairs): 29 events, mean **−0.36%** (t −0.23), 52% positive. **Fails** (bar +2%, 60%).
- **(b) Perps by year:**

| Year | Events | Mean | Positive |
|---|---|---|---|
| 2020 | 12 | +5.29% | 67% |
| 2021 | 23 | +6.52% | 70% |
| **2022** | 10 | **−4.28%** | 30% |
| 2023 | 6 | +3.79% | 83% |
| 2024 | 11 | +3.56% | 64% |
| 2025 | 8 | +3.87% | 62% |
| 2026 | 2 | +2.43% | 50% |

  **2022 fails the −2% year bar.**

**Reading:** holding wicked coins unhedged for 3 days works in bull and neutral years and loses in bear markets (2018–19, 2022).
By contrast, #529 exits the same day or the next and was positive in 2018–19 (+4.52%) and 2022 (+0.85%). **#397 is dropped from the
passed list**; it was a regime bet, not a structural edge.
