# Batch R5 (robustness track, #749): #636 Paradex wick bids on unseen Paradex history 2024-01..2026-02 — pre-registered 2026-11-28, before fetching

**Why:**
- #636 (#520's volatility-scaled wick bid on Paradex, zero fees; daily bars built from hourly klines) passed NF23 on 2026-03..2026-11:
  Stage 2 +5.25%/fill, t 4.87, $1,581/yr. It is forward-logged as N15.
- NF23 only had hourly data from 2026-03 (Paradex rejects daily resolution). Paradex has traded since 2023–24, so **2024-01..2026-02
  is unseen**.

**Data (job `ubatchr5`):**
- Paradex `markets/klines` at resolution 60, 2024-01-01..2026-03-01, every perp, paged backwards in 1,000-hour windows. Empty windows
  are skipped, not treated as the end.
- Daily bars are built exactly as NF23 addendum 1:
  - open = first, high = max, low = min, close = last;
  - **v_usd = stored volume ÷ close**, the NF23 unit fix.
- Output: `batchr5_paradex_1h.parquet`.

**Rule:** exactly #636 (NF14 `wick(d, "vol")`):
- bid at the previous close × (1 − clip(4 σ30, 5%, 30%)), filled if the low ≤ bid × (1 − 0.5%), exit at the close;
- $1,500 / 1% of volume, $15K pot;
- zero fees; stress at 0.02% + 0.05%.

**Pass ("holds on unseen history"):** NF14's Stage 2 bars applied to fills 2024-02-01..2026-02-28 (after a 30-day warm-up):
- ≥ 30 fills;
- mean ≥ 0.3%;
- t ≥ 2;
- ≥ $1,000/yr;
- positive without the 3 best days;
- positive under stress.

Also reported: by half-year.

**If Paradex's API does not serve pre-2026 history:** not testable, recorded as such.

**Script/output:** `scripts/batch_r5_20261128.py` → `docs/jx_runs/batch_r5_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_r5_20261128.txt`, re-run identical): **HOLDS on unseen history**
- Paradex hourly klines 2024-01..2026-02 → daily bars for 42 markets.
- **#636 rule:** 153 fills, mean **+5.74%** (median +3.63%, **t 5.61**, win 68%), **$5,340/yr**; without the best day $3,048/yr.
- **Stress:** +5.67%.
- **Half-years:**

| 2024-H1 | 2024-H2 | 2025-H1 | 2025-H2 | 2026-H1 |
|---|---|---|---|---|
| +8.77% (12) | +9.06% (24) | +20.28% (26) | **−1.48% (50)** | +2.48% (41) |

**Reading:**
- The Paradex wick bid is not a 2026 fluke. It held over two unseen years.
- Like the whole wick family, it loses in crash half-years (2025-H2 contains the 2025-10-10 cascade).
- **Caveat:** Paradex bars exist only in hours with trades, and its books are thin. The forward log (N15) remains the test of
  fillable size.
