# PREREG Batch R16 #783 (2026-11-30): are NF50's WOO X and Bitfinex #529 fills real? (minute-level check, as R8/R10)

**Why.** NF50 passed WOO X and Bitfinex on daily bars, but most of the profit sits in fills that cannot be confirmed: venue-only spikes
and coins not on HL. On dYdX and Paradex that pattern looked like stale prints until minute data were checked (R10 found dYdX real).

**Sample:**
- Stage 2 **harsh** fills from `scripts/batch_nf50_20261130.py` (WOO X and Bitfinex).
- Stratified by group: HL-confirmed, venue-only, not on HL.
- Up to **150 per group per venue**, random, seed 1.

**Minute data:**
- WOO X `hist/kline` type 1m (with its `amount` in USD);
- Bitfinex `trade:1m` candles (volume × close).
- The full UTC day of each fill.

**Per fill:**
- the minute low versus the daily low;
- **USD volume in minutes whose low ≤ the fill price**;
- the number of minutes trading through (low ≤ fill price × 0.995).

A fill is **real** if that USD volume is ≥ **10 × the fill size**. Fills with fewer than 1,300 minutes of data are excluded as
"partial".

**Per venue:**
- real share (overall and by group);
- mean return of real vs not-real fills;
- **scaled $/yr** = NF50 Stage 2 harsh $/yr × the P&L share of real fills, with each group weighted by its count in the full Stage 2
  set.

**PASS per venue** ("fills are real") needs all of:
- real share ≥ **75%**;
- scaled $/yr ≥ **$3,000**;
- real HL-confirmed fills with a positive mean.

A pass still needs Jx to confirm at sign-up that Malaysia is accepted (terms unreadable in NF50 Stage 0).

```
uv run python -m scripts.batch_r16_20261130 --sample   # writes data/public/batchr16_sample.csv
uv run python -m scripts.batch_r16_20261130 | tee docs/jx_runs/batch_r16_20261130.txt
```
