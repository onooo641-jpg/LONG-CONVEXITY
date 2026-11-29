# Batch R10 (robustness track, #771): are #529's dYdX fills real wicks with volume? Minute-level check — pre-registered 2026-11-29, before fetching

**Why:**
- R9 found #529 on dYdX robust under harsh fills ($27.7K/yr), and nearly uncorrelated with HL.
- dYdX books are thinner than Binance's, so daily lows could be single prints.
- R8's test (volume at or below the bid ≥ 10 × fill size; minutes through) is applied to dYdX.

**Sample:**
- #529 base fills on dYdX 2024-02-01..2026-10-31 (R9's set): **400 drawn at random (pandas `sample`, random_state 1)**.
- **Data (job `ubatchr10`):** dYdX indexer `v4/candles/perpetualMarkets/{ticker}?resolution=1MIN` for each fill's UTC day, paged in
  100-minute windows. Fields: low, usdVolume.

**Measures per fill:**
- **confirmed:** min minute low ≤ bid × (1 − 0.5%). This is not automatic on dYdX if daily candles and minute candles disagree;
  disagreement is reported.
- **volume at/below the bid** (USD of minutes whose low ≤ bid);
- **minutes through.**

**Pass ("fills are real"):** all of
- ≥ 75% of sampled fills confirmed **with** volume at/below the bid ≥ 10 × the fill size;
- mean return of those fills > 0 with t ≥ 2;
- **Scaled to the full set:** dYdX S5 $/yr × (P&L share of real fills) ≥ $10K/yr.

**Script/output:** `scripts/batch_r10_20261129.py` → `docs/jx_runs/batch_r10_20261129.txt`, re-run identical.

## Addendum 1 (2026-11-29, after the first fetch, before any verdict): rate-limit fix
- **First fetch:** 388 of 400 fill-days returned no minute data, and the 12 that did had only 500–600 of 1,440 minutes. The dYdX
  indexer throttled 6 parallel requests. The first scorer run (12 fills) is a data failure and is not a verdict.
- **Fix:**
  - one request at a time, 0.4 s apart, retry with back-off;
  - URL-encode tickers with commas;
  - fill-days with < 1,300 minutes are marked "partial" and excluded;
  - a 170-minute time budget; fills not reached are reported as missing.
- No rule or bar changes.

## Result (2026-11-29, after addendum 1; `docs/jx_runs/batch_r10_20261129.txt`, re-run identical): **FILLS ARE REAL**
- **Coverage:** 379 of 400 sampled fill-days had complete minute data; 21 partial days were excluded.
- **Minute vs daily lows:** minute data matches the daily low (median gap 0.000%) on all of them.
- **83%** were confirmed with volume at or below the bid ≥ 10 × the fill size (bar 75%).
  - Median volume at/below the bid: **$2,769**.
  - Median minutes through the bid: **177** (one-minute wicks 8%).
- **Returns:**
  - **real fills** n 314, mean **+8.03% (t 3.21)**, 71% of sample P&L;
  - the rest n 65, mean +13.61%.
- **Scaled:** S5 $27,698/yr × 71% ≈ **$19,626/yr** (bar $10,000).

**Caveat (capacity):**
- dYdX depth at the wick is small (median about $2.8K at or below the bid). Fill sizes are already small, because they are capped at
  1% of the coin's daily volume. In the sample the median fill was **$131**, and 23% of fills hit the $1,500 cap.
- dYdX #529 cannot be scaled up the way HL #529 can (R7). Treat about $15–20K/yr as its ceiling at the registered sizing.
