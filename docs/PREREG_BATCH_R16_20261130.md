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

## Addendum 1 (2026-11-30, after the minute fetch, before any scoring): two data-format fixes
- **WOO X:** every fill-day returned exactly 400 minutes. The `hist/kline` response is capped at 400 rows, and the job's forward paging
  stopped after one page. Fix: re-fetch WOO X paging **backwards** (end_time = the earliest row returned), until the whole UTC day
  is covered.
- **Bitfinex:** `trade:1m` candles exist only for minutes **with trades**, so thin days have fewer than 1,300 minutes. These are not
  partial: no-trade minutes carry no volume. Fix: a Bitfinex day counts as complete if the response was not truncated (< 1,440 rows
  returned with limit 1,440, i.e. all trades of the day are in). Days with 0 rows are excluded as missing.
- The real-fill rule, bars and scaling are unchanged.
- **Addendum 2 (still before scoring):** the backward re-fetch returned exactly 100 minutes per day. WOO's endpoint pages by
  `page` / `size` (default 100), not by time. The re-fetch now uses `size=1000` with pages 1..4 until the day is covered.

## Result (2026-11-30; `docs/jx_runs/batch_r16_20261130.txt`, re-run identical): **NOT CONFIRMED for both venues**

| Venue | Real share | HL-confirmed | Not on HL | Venue-only | Scaled $/yr |
|---|---|---|---|---|---|
| WOO X | 64% | 99% real, +1.53% | 81% real, +1.14% | **12% real**; the not-real fills averaged +16.3% | **$1,811** (3% of $63K) |
| Bitfinex | 65% (260 complete days) | 84% real, +2.62% | 58% real | 31% real | **$1,822** (31% of $5.9K) |

**Reading:**
- NF50's headline profits came almost entirely from **prints that never traded size at the fill price** (venue-only spikes).
- Real fills earn about +1–2.6%, a few hundred to ~$1.8K a year on these venues: below the $3K bar.
- **The minute check worked as intended:** it stopped a $63K/yr illusion.
- **WOO X and Bitfinex are dropped.** No forward log, and no eligibility check needed from Jx.
