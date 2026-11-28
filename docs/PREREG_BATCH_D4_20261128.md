# Batch D4 (durable track, non-prop, #686–#687): the durable wick rules in a different era — Binance SPOT 2018-01..2019-12 — pre-registered 2026-11-28, before the data is fetched

**Why:**
- #529 and #536 are durable on Binance perps 2020–23 (D1, D3).
- The strictest durability test is a **different market structure and cycle**: Binance spot in 2018–19. That covers the full 2018
  crypto winter (BTC −80%) and the 2019 recovery, before Binance perps existed.
- If wick bids paid there too, the payer (forced or panic selling) does not depend on one venue's liquidation engine.

**Data (job `ubatchd4`):** Binance spot daily klines 2017-08..2019-12 from data.binance.vision monthly archives, every USDT pair (and
BTC pairs where no USDT pair existed, converted to USD using BTCUSDT). Delisted pairs are included.

**Rules (unchanged):**
- **#686 = #529:** #389 (bid at previous close × 0.85) plus #522 (#520's 4σ30 bid, exit next day's close) on one $15K pot; overlap
  counts as #522.
- **#687 = #536:** new pairs (first candle ≥ 2018-01-01), first 30 days, bid at previous close × 0.85, exit at the close.
- **Costs:** Binance spot 0.1% per side (2018 base fee), ×1.5 stress.
- **Size:** min($1,500, 1% of quote volume).

**Durability test (D1's):**
- pooled mean ≥ 0.3%, t ≥ 2;
- mean > 0 in **2018 and 2019** separately;
- BTC 90-day regime split with no regime ≤ 0.
- "Durable" only if all hold.

**Caveat:** mechanism evidence only (Binance not usable from Malaysia; spot fees were higher then).

**Script/output:** `scripts/batch_d4_20261128.py` → `docs/jx_runs/batch_d4_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d4_20261128.txt`, re-run identical): **#529 DURABLE in the 2018–19 spot era; #536 not**
- **Data:**
  - 1,265 spot pairs listed; 196 used (92 USDT pairs; BTC-quoted pairs where no USDT pair existed).
  - 2017-08..2019-12; delisted pairs included.
- **Label fix:** the printed pooled-window label was hard-coded to D3's window. It now prints the window used; D3 was re-run (numbers
  unchanged) and both outputs re-run identical.

| # | Rule (spot, 0.1%/side) | Pooled 2018–2019 | 2018 | 2019 | Bear / bull / flat | Verdict |
|---|---|---|---|---|---|---|
| 686 | **#529** | **+4.52%/fill (t 19.9)**, 2,156 fills | +5.61% | +2.93% | +3.68% / +5.72% / +3.53% | **DURABLE** |
| 687 | #536 new pairs | +2.50% (t 3.08), 296 fills | +3.78% | +0.19% | +2.06% / +3.47% / **−0.18%** | NOT DURABLE (flat regime) |

**Reading:**
- **#529 has now held in three independent settings:**
  - HL 2023–26 (backtest);
  - Binance perps 2020–23 (D1);
  - **Binance spot 2018–19, the crypto winter, before perps** (D4).
- The payer does not depend on one venue's liquidation engine: forced and panic selling wick through resting bids in every era tested.
- #536 is durable on 2020–23 perps but **not** in 2018–19 spot (flat-market and 2019 weakness). It stays a forward-tested add-on.
- Mechanism evidence only (Binance spot then had 0.1% fees and is not usable from Malaysia).
