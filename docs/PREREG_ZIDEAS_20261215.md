# PREREG ZIDEAS (2026-12-15): 21 ways to raise Z's profit on LucidFlex 50K, beyond more accounts or firms

**Why.** Jx (2026-12-15): "find more first ... think outside the box ... test all of them". This is the full list sent to
him, minus the ideas already tested:
- ROOMSIZE: evaluation sizing by room left.
- PHASERISK: fixed risk per phase.
- ZLEVERS: risk, account size and payout timing.
- ZLEV2: checkout toggles.
- FM1: stop after a bad month.
- ROTATEZ: rotation.
- PROL and DAILYZ: other Lucid plans.
- day-of-week filter (#33).
- EVALBUY: costs.

Jx lifted the "no strategy-parameter changes" rule for this search ("no constraints"). Lucid's rules still apply, so
there is no hedging across accounts. Every variant is judged on all three windows, so a change that only fits
2024–26 fails.

## Model (unchanged; PHASERISK / ZLEVERS path)
- **Account:** one LucidFlex 50K. Base price, 40% consistency, DLL $1,200 on open loss (`PC.capped_mae`), #842
  scaling plan, LOCK_FIRST payouts, move to live with live income (`L.plan(..., False, True, True)`).
- **Score:** $/yr after FX and CrossTrade, and worst cash.
- **Book:** Z trades at $1,300 risk, certain-only fills, Lucid micro commissions (`C850.recost(.., "A")`).
- **Timing:** every figure is the worse of on-time and 1-minute-late entry.
- **Windows:** SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
- **Baseline check:** the base row must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402), or the run is
  void.

## Variants and when each decision's inputs are known
| # | Variant | Rule | Known at |
|---|---|---|---|
| A1 | FUNDROOM | funded phase: half size when the room to the floor is under $2,600 (2 × risk) | balance and floor at the last close |
| A2 | STREAK | half size on the trade after a losing trade in the same account | last close |
| A3 | VOLSIZE | size × min(1, median of the last 60 days' NQ RTH range ÷ yesterday's range) | yesterday's close |
| B1 | FOMC | skip trades on FOMC decision days, scheduled and unscheduled (Fed pages: fomccalendars, fomchistorical 2016–20) | published in advance |
| B2 | HIVOL | skip days whose prior-day RTH range is above the 80th percentile of the last 60 days | yesterday's close |
| B3 | GAP | skip days whose 09:30 open gaps more than 1.0% from the prior 16:00 close | 09:30, before any Z signal |
| B4 | EQUITY | trade only when the last 20 shadow Z trades (all Z trades, closed before this entry) sum above 0 | entry |
| C1 | W→Z | W in the evaluation, Z in the funded and live phases | phase is known |
| C2 | Z→W | Z in the evaluation, W funded | phase is known |
| D1 | +ES | Z's rule also on ES; first fill of the day (NQ or ES) is taken, the other is skipped | fill time |
| D2 | +ES+YM | same, with NQ, ES and YM | fill time |
| E1 | TGT0.75 / 1.25 / 1.5 | Z with target_r 0.75, 1.25 or 1.5 (default 1.0) | order |
| E2 | PARTIAL | half off at 1R; the runner goes to 2R with its stop at entry (engine scale-out) | order |
| E3 | BE0.5 | stop moves to entry once price has gone +0.5R (from the bar after fill; worse case on a bar with both) | bar close |
| E4 | TIME60 / 120 | exit at the close of the bar 60 or 120 minutes after the fill | clock |
| F1 | RESTART | a new evaluation starts only when the last 10 shadow Z trades sum above 0 | entry |
| F2 | NOLIVE | decline the move to live (`live_income=False`) | event |

- **D1 and D2:** Z's default point parameters are used unchanged on ES and YM. Sizing uses each market's micro (MES,
  MYM) at $1,300 risk. Lucid treats these as correlated, but all trades are one-directional per day, so there is no
  hedge.
- **E3 and E4:** re-simulated on NQ one-minute bars from the stored trade. Both rules can only tighten an exit, so a
  trade where neither fires keeps its engine result.

## Pass (Stage 1, per variant)
1. $/yr ≥ 1.05 × base in **each** of SEARCH, VALIDATE and HOLDOUT. The base must be positive.
2. Worst cash ≤ 1.2 × the base cash ($2,882).

With 21 variants, a pass here is **not** adoption. Each survivor goes to **Stage 2**:
- 5 accounts and 118 monthly starts (BZ plan), compared with Z copies.
- Adopt only if the median 24-month net is ≥ 105% of copies and the 50% cash is no worse.
- Combinations of survivors are tested only in Stage 2.

Raw output goes to `docs/jx_runs/zideas_20261215.txt`. It is re-run once, and the output must be identical.

## Result (2026-12-15)
**Stage 1** (`docs/jx_runs/zideas_20261215.txt`, re-run identical): base reproduces ZLEVERS R1300. 20 of 21 variants
fail. Only **D1 +ES** passes: +6% / +97% / +13% $/yr in SEARCH / VALIDATE / HOLDOUT, worst cash $2,646 (limit $2,882).
D2 +ES+YM gains 23–28% in every window but fails the cash limit ($3,045). Every sizing, filter, exit, W/Z mix and
restart variant loses money relative to Z in at least one window.

**Stage 2** (`docs/jx_runs/zideas_stage2_20261215.txt`, re-run identical), 5 accounts, 118 monthly starts, copies
reproduce SEQZ: D1 median 24-month net $55,852 vs $40,134 (139%, passes), but 50% cash $4,627 vs $3,904 (fails "no
worse"). On 2024–25 starts (the headline regime) D1 is worse on every measure: 50% cash $6,381 vs $3,004, 24-month
net $43,836 vs $47,744, $/yr to end $45,212 vs $49,498.

**Verdict: D1 not confirmed; keep Z copies.** No ZIDEAS variant is adopted. D2 (info only, failed Stage 1 cash) is
the best on 2024–25 starts ($2,551 cash, $61,629 24-month net) but it did not pass the pre-registered gate and is
not adopted; any follow-up needs its own pre-registration with fresh out-of-sample data.
