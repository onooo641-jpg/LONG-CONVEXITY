# Batch NF34 (#682–#685): new perp listings, first 72 hours, hourly — pre-registered 2026-11-28, before running

**Why:**
- #536 (new-listing wick bids, daily, first 30 days) is durable (D3).
- The biggest dislocations in a new listing come in its first hours, which daily bars cannot see.
- Data on disk:
  - Binance hourly 2020-01..2023-05 (D3, 205 symbols, delisted included);
  - HL hourly 2026-04..2026-11 (`wickscale_hl_1h`).

**New listing:**
- **Binance:** a symbol whose first hourly bar is ≥ 2020-01-08.
- **HL:** first hourly bar ≥ 2026-04-26 (two days after the file starts).
- The window is its first 72 hours.

**Common:**
- **Traded hour:** high > low and quote volume ≥ $20,000.
- **Exit** at the close 4 hours later (next traded hour up to +8h, NF15 engine), unless stated.
- **Size** = min($1,500, 1% of the hour's volume). One open trade per listing.
- **Costs:**
  - Binance: maker entry 0.02% + taker exit 0.05% (bids), 2 × 0.05% (market entries);
  - HL: 0.015% + 0.045%;
  - ×1.5 stress.

| # | Rule |
|---|---|
| 682 | **Binance**, first 72 h: resting bid at previous hour's close × 0.92, filled if the low ≤ bid × (1 − 0.2%); fill = min(bid, open); exit +4h |
| 683 | same as 682, exit at the **same hour's close** |
| 684 | **HL** new perps, the #682 rule |
| 685 | **Binance**, first 72 h: an hour with return ≤ −10% → buy at its close, exit +4h (market entry; one-hour-delayed check applies) |

**Split:**
- Binance: Stage 1 = listings in 2020–2021 (kill only); Stage 2 = listings 2022-01..2023-05.
- HL (#684): one window (2026), judged on Stage 2 rules with n ≥ 30 or reported as too few.

**Stage 1 KILL:** ≥ 30 fills and mean ≤ 0.

**Stage 2 PASS:** all of
- ≥ 30;
- mean ≥ 0.3%;
- t ≥ 2;
- positive without the 3 best;
- stress mean > 0;
- for #685, the delayed entry also positive.

**Multiple testing:** four tests in the #536 family. Only a pass with t ≥ 2.5 goes to the forward log.

**Script/output:** `scripts/batch_nf34_20261128.py` → `docs/jx_runs/batch_nf34_20261128.txt`, re-run identical.
