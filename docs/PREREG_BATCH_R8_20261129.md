# Batch R8 (robustness track, #763): were #529's historical fills real wicks with volume, or stray prints? Minute-level check on Binance 2023–26 — pre-registered 2026-11-29, before fetching

**Why:**
- Every #529 backtest fills a resting bid when the **daily** low trades 0.5% through it.
- A single stray print could produce such a low with no real size behind it. The R1 and R2 checks used daily and hourly data.
- Binance publishes **1-minute klines per symbol per day** (data.binance.vision), so the N10c minute check (S2c addendum) can be run
  on history.

**Sample:**
- #529 fills on Binance USD-M 2023-06-01..2026-10-30, exactly R6's set (13,577 fills).
- **3,000 drawn at random (numpy seed 1).**
- Job `ubatchr8` downloads `data/futures/um/daily/klines/{SYM}/1m/{SYM}-1m-{DAY}.zip` for each sampled fill.
- The bid level is recomputed from R6's rule (stored as `lvl` = low / (1 − depth)).

**Measures per fill:**
- minutes with low ≤ bid × (1 − 0.5%);
- USD volume of minutes with low ≤ bid;
- minute-confirmed (min minute low ≤ bid × (1 − 0.5%)).

**Pass ("fills are real"):** all of
- **≥ 75%** of sampled fills are minute-confirmed **with volume at/below the bid ≥ 10 × the fill size**;
- the mean net return of those "real" fills > 0 with t ≥ 2;
- their $/yr (scaled to the full set by the confirmed share) ≥ 50% of R6's robust figure ($29.9K).

Also reported:
- the P&L of unconfirmed fills;
- one-minute-only wicks;
- by year.

**Script/output:** `scripts/batch_r8_20261129.py` → `docs/jx_runs/batch_r8_20261129.txt`, re-run identical.
