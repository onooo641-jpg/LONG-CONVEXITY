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

## Result (2026-11-28; `docs/jx_runs/batch_nf34_20261128.txt`, re-run identical): **#682 and #683 PASS (forward log); #684, #685 too few**

| # | Rule | Stage 1 (listed 2020–21) | Stage 2 (listed 2022–23H1) | Verdict |
|---|---|---|---|---|
| 682 | Binance first-72h bid −8%, exit +4h | n 193 on 73 listings, +1.73% (t 1.89) | **n 67 on 33 listings, +2.49% (t 2.89, win 69%)**, positive without the 3 best; stress +2.45% | **PASS (forward log)** |
| 683 | same, exit same-hour close | n 287, +1.28% (t 3.81) | **n 82, +0.84% (t 2.65, win 67%)**; stress +0.81% | **PASS (forward log)** |
| 684 | HL new perps 2026, #682 rule | — | n 23 on 8 listings, +4.32% (t 1.50) | FAIL (too few) |
| 685 | Binance −10% dump hour → buy close | n 45, +3.55% (t 1.06) | n 9 | FAIL (too few) |

**Reading:**
- The #536 mechanism (bids under new-listing panic) also works hour by hour in a listing's first 72 hours, on both Binance stages.
- **Capacity is small:** about 30–70 fills a year at $1,500 per fill. It is an add-on to #536 and #529, not a stand-alone income.
- **Forward log:** radar **N17** (`scripts/radar_nonprop.py: n17_new_listing_hourly`), from 2026-12-01. New perp listings on Aster and
  Hyperliquid, first 72 hours, both exits logged (#682, #683). Binance is not usable from Malaysia.
- Judged with the other forward tests (2027-01-26 / 2027-03-31): positive mean and positive without the 3 best fills.
