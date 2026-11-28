# Batch D3 (durable track, non-prop only, #680–#681): are #536 and #569 durable? Binance 2020-01..2023-05 — pre-registered 2026-11-28, before the hourly data is fetched

**Jx (2026-11-28):** prop recycling does not count. The durable track looks only for **new non-prop** edges.
- So far only #529 (daily wick bids) is durable (D1).
- This batch tests two more liquidation-paid rules from the repo on the same unseen Binance window as D1 (COVID, the 2021 bull,
  LUNA, FTX).

**Rules (unchanged from the source tests):**
- **#680 = #536:** wick bids on **new listings in their first 30 days**: resting bid at previous close × 0.85, filled if the low
  trades 0.5% through; exit at the close.
  - Data: daily candles already on disk (`uncharted_389_binance_ohlc.parquet`), listings whose first candle is in 2020-02..2023-05
    (so the listing date is observable).
  - Engine: NF14's `wick(d, "new")`.
- **#681 = #569:** **hourly cascade reversal**: hour return ≤ −5σh (σ over the previous 168 h, ≥ 100) → buy at that hour's close,
  sell 4 hours later.
  - Engine: NF15 (traded bar ≥ $20K quote volume; exit at the next traded hour up to +8h).
  - Data: **new fetch** `ubatchd3` of Binance USDⓈ-M **1-hour** klines 2020-01..2023-05 from data.binance.vision monthly archives,
    every USDT perp with data in the window (delisted coins included, as in D1).
- **Common:**
  - costs: Binance VIP-0 maker 0.02% + taker 0.05% for #680; 2 × 0.05% taker for #681; ×1.5 stress;
  - size min($1,500, 1% of the bar's quote volume).

**Durability test (D1's):**
- pooled mean ≥ 0.3%/trade, t ≥ 2;
- mean > 0 in **every** calendar year (2020, 2021, 2022, 2023-H1);
- BTC 90-day regime split (bull > +20%, bear < −20%, flat), with no regime ≤ 0;
- for #681, also the one-hour-delayed entry positive (NF16 lesson).
- **"Durable" only if all hold.**

**Caveat:** Binance is not usable from Malaysia; this is mechanism evidence for HL, where #536 and #569 are already forward-logged
(N13, N14).

**Script/output:** `scripts/batch_d3_20261128.py` → `docs/jx_runs/batch_d3_20261128.txt`, re-run identical.
