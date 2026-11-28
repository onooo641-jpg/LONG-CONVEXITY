# Batch NF35 (#688–#698): the durable #529 combined rule on every other usable venue with daily data — pre-registered 2026-11-28, before running

**Why:**
- D1 showed **#529's combination** (#389 + #522 on one pot) is durable 2020–23, while the single rules are not.
- On the other usable venues only the single #520 rule was tested (NF14, NF16; it failed). The combination was never run there.
- Each venue where #529 pays adds dollars to the main edge (HL backtest $26.7K/yr).
- **Capacity floor (Jx):** ≥ $1K/yr per venue; ≥ $10K/yr is the target.

**Venues (daily data on disk):** Aster (`wickscale_aster_1d`), dYdX (`wickscale_dydx_1d`), Orderly (`batchb_orderly_1d`), Apex,
Backpack, Bluefin (×1e-9 fixed point, NF14 addendum 2), Extended, Pacifica (`batchnf14_*`), GRVT, Hibachi (`batchnf16_*`), Paradex
(daily from hourly, NF23 addendum 1).
- All are wallet/DEX venues; Backpack needs KYC; Malaysia country lists are unverified.

**Rule (D1's #529, unchanged):**
- #389 bid at previous close × 0.85 plus #522 (4σ30 bid, clipped 5–30%, exit next close), on one $15K pot per venue.
- On a coin-day where both fill, it counts as #522. Fill if the low trades 0.5% through.
- Size min($1,500, 1% of the day's USD volume). Market listed ≥ 30 days.
- **Costs:** maker 0.02% + taker 0.05%; Paradex 0 (stress 0.07%); ×1.5 stress elsewhere.

| # | Venue |
|---|---|
| 688 | Aster |
| 689 | dYdX |
| 690 | Orderly |
| 691 | Apex |
| 692 | Backpack |
| 693 | Bluefin |
| 694 | Extended |
| 695 | Pacifica |
| 696 | GRVT |
| 697 | Hibachi |
| 698 | Paradex |

**Split:** Stage 1 = before 2025-07-01 (kill only); Stage 2 = 2025-07-01..2026-11-25.

**Stage 1 KILL:** ≥ 30 fills and mean ≤ 0.3% (NF14's rule).

**Stage 2 PASS:** all of
- ≥ 30 fills;
- mean ≥ 0.3%;
- t ≥ 2;
- $/yr ≥ $1,000;
- positive without the best day;
- stress mean > 0.

**Multiple testing:** 11 venues. Only a pass with Stage 2 t ≥ 2.5 goes to the forward log (as NF14).

**Script/output:** `scripts/batch_nf35_20261128.py` → `docs/jx_runs/batch_nf35_20261128.txt`, re-run identical.
