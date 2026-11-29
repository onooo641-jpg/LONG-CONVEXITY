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

## Result (2026-11-28; `docs/jx_runs/batch_nf35_20261128.txt` and `batch_nf35_diag_20261128.txt`, both re-run identical)
- **As registered:** 7 of 11 venues PASS. Aster $56.3K/yr, dYdX $35.0K, Extended $25.4K, Pacifica $3.7K, GRVT $3.6K, Backpack $3.1K,
  Paradex $2.8K (Stage 2). Orderly, Apex, Bluefin and Hibachi FAIL.
- **Stale/thin-print diagnostic (required before acceptance, NF14 lesson):** each Stage 2 fill was checked against HL's same coin and
  day.
  - **dYdX:** fills on days HL also traded within 5% of the venue's low averaged **+0.00%** (n 764). Its P&L comes from **venue-only
    spikes** (n 256, +27.4%, $34.7K of $49K). 1,203 of 1,572 fills were on days with < $50K volume. **Not credible.**
  - **Paradex:** HL-confirmed fills **−0.08%** (n 88); profit from venue-only spikes. **Not credible.**
  - **Extended:** HL-confirmed +1.43% (n 601, $9.1K over 1.4 years); venue-only +18% ($12.3K); coins not on HL $14.3K.
  - **Aster:** HL-confirmed +1.51% (n 704, $7.0K); **$70.9K from coins HL does not list (unverifiable with daily data).**
  - **Backpack:** HL-confirmed +1.11% ($4.8K). **Pacifica:** +1.46% ($3.0K).
  - **GRVT:** nothing on HL (cannot verify; one coin 54% of P&L).
  - **Overlap:** 1,065 of 6,990 coin-days filled on ≥ 2 venues ($32K of $181K P&L).
- **Verdict:** the headline sums are mostly single-venue spikes whose executable size cannot be shown from daily bars.
  - **Credible part:** fills confirmed by an HL wick on Aster, Extended, Backpack and Pacifica: +1.1–1.5%/fill, about **$17K/yr
    combined**. It is correlated with HL's own #529 (same crash days).
  - dYdX, Paradex and GRVT passes are recorded **invalid/unverifiable**.
- **Forward:** radar **N18** paper-logs #529 daily fills on Aster, Extended, Backpack and Pacifica from 2026-12-01. Each fill is tagged
  HL-confirmed or venue-only, so live data shows whether the venue-only and non-HL fills are real.

## Addendum 1 (2026-11-29, before any forward data): dYdX added to the N18 forward log
- **Why:**
  - R9 (`docs/PREREG_BATCH_R9_20261129.md`) found the #529 rule on dYdX robust under harsh fills ($27.7K/yr; mean +7.23%/fill)
    and nearly uncorrelated with HL month to month.
  - dYdX is not on the SC Malaysia alert list and does not restrict Malaysia.
- **Rule:** identical to N18 (#389 + #522 on daily candles; costs 0.02% + 0.05%), on every dYdX perpetual market, from the indexer's
  1DAY candles. Fills are logged from 2026-12-01 with the other N18 venues.
- **Judged with N18 at the 2027-01-26 review**, plus R10's minute-level realism result.
