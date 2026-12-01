# PREREG #816 (2026-12-01): configuration search on the new-listing hourly bid family (#683/#733), with time splits

**Why.** #733 (#683's rule: bid at the previous hour's close × 0.92 during a new perp's first 72 h, exit at the same hour's close)
held on 713 unseen Binance listings 2023-06..2026-10: +0.46%/fill (t 3.38, 2,054 fills), positive in every listing year, about
$4.2K/yr. It was set aside as a small add-on and never searched over settings. Jx asked for proper multi-setting searches, as in
the prop work. This is the first one, under safeguards that tell a real winner from a lucky one.

**Mechanism (G3/G5).**
- **Who pays:** forced and impatient sellers in a new listing's first days (airdrop recipients, unlock sellers, liquidations
  on thin books), plus the maker side of thin books.
- **Durability:** this happens with every new listing, whatever the market regime. Every listing year was positive.

**Decision-time table (G7).**
| Decision | Input | Known when |
|---|---|---|
| Eligible | hour is within the first W hours since the coin's first hourly bar; the bar traded (high > low) and had volume ≥ $20K | listing time: known; volume: only at the hour's end, as in #683; a live version uses the previous hour's volume (reported) |
| Bid | previous hour's close × (1 − D) | start of the hour |
| Fill | low ≤ bid × (1 − 0.2%); price = min(bid, open) | during the hour |
| Exit | close of the hour X hours after entry (X = 0: the same hour) | fixed clock |

**Grid (54 settings, fixed now).** D ∈ {4, 6, 8, 10, 12, 15}% × X ∈ {0, 1, 2} hours × W ∈ {24, 72, 168} hours.
- **Size:** min($1,500, 1% of the hour's dollar volume).
- **Costs:** 0.07% per round trip (maker entry, taker exit).
- **Stress:** fill only if low ≤ bid × (1 − 1%), and costs ×2.

**Data:** `data/public/batchr3_binance_new_1h.parquet`: every Binance USDT perp first listed 2023-06..2026-10, delisted
included (Binance's own archive), first two months of hourly bars.

**Time splits, by listing date:**
- **SEARCH:** 2023-06..2024-12.
- **VALIDATE:** 2025-01..2025-12.
- **HOLDOUT:** 2026-01..2026-10, looked at **once**, for the single chosen setting only.
- **Honesty note:** the base setting (D 8%, X 0, W 72) was already seen on all years (R3). The holdout is untouched only for the
  other 53 settings.

**Selection (fixed now).**
1. **Search:** among settings with ≥ 200 search fills, pick the highest t.
   - **Multiple-testing bar:** search t ≥ 3.0.
   - **Plateau:** the median t of the neighbours must be ≥ 2.0. Neighbours are the settings one step away in D, X or W.
2. **Validate (the chosen setting only):** mean > 0, t ≥ 2, and > 0 under stress.
3. **Holdout (one look):** mean > 0, t ≥ 1.5, and > 0 under stress.

**PASS needs all of:**
- steps 1–3;
- $/yr ≥ $1,000 at the registered size, on the validation and holdout years together;
- profit ÷ peak capital ≥ 50%/yr (peak = the largest total of positions open in the same hour);
- the top 10 fills < 50% of profit.

**If no setting clears step 1:** the base setting is reported with its year split, and the search is a FAIL. No second grid on
the same data.

**Even a PASS goes to a forward test** on venues Jx can use: Hyperliquid and Aster listings, radar N17, before money.

```
uv run python -m scripts.search_816_20261201 | tee docs/jx_runs/search_816_20261201.txt
```

## Result (2026-12-01, `docs/jx_runs/search_816_20261201.txt`, re-run identical): FAIL at validation
- **Search** (2023-06..2024-12 listings): a strong, broad area. 39 of 54 settings have t ≥ 2. The best with ≥ 200 fills is D 10%,
  X 0 h, W 168 h: +1.23%/fill, t 4.87, 325 fills. Neighbour median t 4.21, so it clears the t ≥ 3 bar and the plateau check.
- **Validate** (2025 listings): +0.22%/fill, **t 0.98** (1,016 fills). Under stress (1% through, costs ×2): **−0.65%** (t −2.43).
- **Verdict: FAIL at step 2.** The holdout was not looked at, and there is no second grid on this data.
- **Reading:**
  - The edge was large in 2023–24 listings and largely gone in 2025.
  - The base #733 figure (+0.46%, t 3.38, all years) depends on lenient fills (0.2% through).
  - This is the same structural decay found in #522: wick edges are being competed away.
  - **The time split did its job:** without it, the search winner (t 4.87) would have looked like a strong edge.
