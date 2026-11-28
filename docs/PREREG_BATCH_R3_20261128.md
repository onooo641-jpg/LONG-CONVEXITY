# Batch R3 (robustness track, #732–#733): #682/#683 new-listing hourly bids on unseen Binance listings 2023-06..2026-10 — pre-registered 2026-11-28, before the data is fetched

**Why:**
- #682 (bid at the previous hour's close × 0.92 in a new perp's first 72 h, exit +4 h) and #683 (same bid, exit at the same hour's
  close) passed NF34 on Binance listings 2020–2023.
- They are forward-logged on Aster/HL (N17).
- Binance listed many more perps after 2023-05. Those listings are **unseen** history, and the market structure is different (more
  bots, pre-market perps, faster listings).

**Data (job `ubatchr3`):**
- The data.binance.vision S3 index of `data/futures/um/monthly/klines/` → every USDT symbol, including delisted ones.
- For each symbol, its 1h monthly files are listed. Symbols whose **first** 1h file is 2023-06 or later are downloaded: their first
  two monthly files.
- That gives every new listing from 2023-06 to 2026-10 (point-in-time; delisted included).
- Output: `batchr3_binance_new_1h.parquet` (coin, t, o, h, l, c, v_usd).

**Rules:** exactly NF34's `new_listing_trades`:
- traded hour = high > low and volume ≥ $20K;
- size min($1,500, 1% of hour volume);
- costs 0.07% (maker entry + taker exit), stress + 0.035%.
- A listing counts if its first hourly bar is ≥ 2023-06-01.

**Pass ("holds on unseen listings"):** the NF34 Stage 2 bars on 2023-06..2026-10 listings, for each of #682 and #683:
- ≥ 30 fills;
- mean ≥ 0.3%;
- t ≥ 2;
- positive without the 3 best (in $);
- positive under stress.

Also reported: by listing year, and the $/yr at the registered size.

**Script/output:** `scripts/batch_r3_20261128.py` → `docs/jx_runs/batch_r3_20261128.txt`, re-run identical.
