# PREREG ZIDEAS2 (2026-12-15): 18 more out-of-the-box ways to raise Z's profit on LucidFlex

**Why.** ZIDEAS (21 variants, same day) adopted nothing. Jx: "Find more ideas outside the box and test them too".

**Left out (already tested):**
- Z's own rule settings (levels, fake-out size, confirmation, entry point in the gap, timing, stop limits) were varied
  one at a time in #867.
- The #868 guided search tried 1,000 settings.
- Everything in ZIDEAS and in the list there.

This batch tries other kinds of change: trading the mirror image, other sessions and markets, market-split accounts,
regime filters, calendar filters, and the market by phase. Jx lifted the strategy-parameter rule for this search.
Lucid's rules still apply: no hedging across accounts, so every multi-market plan uses the #12 anti-hedge filter.

## Model (identical to ZIDEAS)
- **Account:** one LucidFlex 50K. Base price, 40% consistency, DLL $1,200 on open loss, #842 scaling, LOCK_FIRST, move
  to live with live income.
- **Book:** Z at $1,300 risk, certain-only fills, Lucid micro commissions.
- **Timing:** each figure is the worse of on-time and 1-minute-late entry.
- **Windows:** SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
- **Baseline check:** the base must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402), or the run is
  void.
- **Code:** reuses `scripts/zideas_20261215.py` (book builder, `job`, first-fill merge).

## Stage 1 variants (one account) and when each decision's inputs are known
| # | Variant | Rule | Known at |
|---|---|---|---|
| I1 | INVERSE | Mirror every Z trade: opposite direction, gross P&L negated, worst/best open P&L swapped, plus 1 tick ($0.50/micro) slippage on each inverse loss (it exits on a stop order) | same as Z |
| H1 | ES ONLY | Z's rule on ES instead of NQ | order |
| H2 | YM ONLY | Z's rule on YM instead of NQ | order |
| H3 | +LDN | Z's rule on NQ in London hours (sweeps 03:00–08:00 ET, entry by 08:20, flat 09:25), first fill of the day with RTH Z | fill time |
| H4 | LDN ONLY | the London book alone | order |
| J1 | TREND | take a trade only if its direction matches sign(prior RTH close − 20-day SMA of RTH closes, up to the prior day) | prior close |
| J2 | COUNTER | only trades against that sign | prior close |
| J3 | ONMOVE | only trades in the direction of the overnight move (09:30 open vs prior 16:00 close) | 09:30 |
| J4 | ONFADE | only trades against the overnight move | 09:30 |
| K1 | WEEKPAUSE | skip the rest of the week once 2 shadow Z trades in that week have closed at a loss before this entry | entry |
| K2 | NR7 | skip days whose prior RTH range is the narrowest of the last 7 | prior close |
| L1 | OPEX | skip the third Friday of each month (monthly options expiry; exchange holidays ignored) | calendar |
| L2 | NFPPROXY | skip the first Friday of each month (proxy for the jobs report; BLS dates differ in some months) | calendar |
| N1 | ES→Z | ES book in the evaluation, Z funded and live | phase |
| N2 | Z→ES | Z in the evaluation, ES funded and live | phase |

**Stage 1 pass** (same as ZIDEAS):
1. $/yr ≥ 1.05 × base in each of SEARCH, VALIDATE and HOLDOUT.
2. Worst cash ≤ 1.2 × base cash ($2,882).

## Stage 2 (5 LucidFlex 50K, 118 monthly starts 2016-01..2025-10, CrossTrade $49/month; BZ.plan_from)
Stage 2 runs three account mixes, which only make sense across several accounts and so go straight here, plus every
Stage 1 survivor run as 5 copies. The anti-hedge filter (#12 `no_cross_hedge`) drops any trade opposite to a position
still open in another market.

| # | Plan | Accounts |
|---|---|---|
| M1 | 4NQ+1ES | 4 accounts Z on NQ, 1 account Z on ES |
| M2 | 3NQ+2ES | 3 on NQ, 2 on ES |
| M3 | 2NQ+2ES+1YM | 2 on NQ, 2 on ES, 1 on YM |

**Stage 2 adopt.** All of the following against plain Z copies:
- Median 24-month net ≥ 105% of copies.
- 50% cash no worse.
- (Added after ZIDEAS, set before this run, because Jx's headline period is 2024–26.) Median $/yr to end on 2024–25
  starts ≥ copies.

Copies must reproduce SEQZ ($3,904 / $6,901 / $40,134), or the run is void.

## Outputs
- Stage 1: `docs/jx_runs/zideas2_20261215.txt`.
- Stage 2: `docs/jx_runs/zideas2_stage2_20261215.txt`.
- Each is re-run once, and the output must be identical.

## Result (2026-12-15)
**Stage 1** (`docs/jx_runs/zideas2_20261215.txt`, re-run identical): base reproduces ZLEVERS. **No variant passes.**
- ES or YM alone loses money on one account (H1 −147/−131/−98%, H2 −122/−136/−104%).
- The London book helps 2016–20 (+57% added as first fill) but loses money in 2024–26 (−102%).
- Trend, overnight-move, week-pause, NR7, OPEX and NFP filters each lose in at least one window. Only J3 ONMOVE, K1
  WEEKPAUSE and L1 OPEX gain in 2024–26 (+11% to +17%), and each loses 35–186% in 2016–20.
- Inverse Z loses in every window.
- Using a different market per phase (ES→Z, Z→ES) fails.

**Stage 2** (`docs/jx_runs/zideas2_stage2_20261215.txt`; copies reproduce SEQZ). Market-split accounts cut profit:

| Plan | 24-month net vs copies | 50% cash | 2024–25 $/yr |
|---|---|---|---|
| copies | 100% | $3,904 | $49,498 |
| M1 4NQ+1ES | 59% | $4,196 | $34,443 |
| M2 3NQ+2ES | 45% | $4,340 | $27,546 |
| M3 2NQ+2ES+1YM | 24% | $3,429 | $17,101 |

**Verdict: nothing adopted; keep Z copies.**

**Run notes:**
- The first Stage 2 run also printed three junk "(x5)" rows: model flags read from the command line as names, each
  identical to copies. The argv parsing was fixed afterwards.
- Stage 2 was not re-run, by Jx's instruction (2026-12-15): no repeat runs for ideas that fail.
