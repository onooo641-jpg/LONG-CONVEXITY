# PREREG CFDSWEEP2 (2026-12-16): CFD/perp prop firms again, with the lessons from CFDSWEEP / CRYPTOSTOCK

Jx: "Try again with lesson learnt." Lessons carried in:
1. **Lucid's paying feature is the breach basis** (loss limit checked on closed balance / end of day, not open equity).
   CFDSWEEP's best realistic shapes for W were close-only; CFD firms mostly check equity. So the search targets
   **balance-based (closed-trade) drawdown** CFD/perp firms only.
2. **Rules from the firm's own pages only** (Addendum B priced Blue Guardian on a review site's wrong rules). Review
   sites may only be used to find firm names.
3. **Real leverage and per-trade rules** (index leverage cap, minimum hold, risk-per-trade caps, auto-close "shields",
   news bans) are modelled before any verdict.
4. **Out-of-sample kill:** Z's 2021-26 profit at instant CFD firms reversed in 2016-20. Every candidate must also make
   money on **2016-01..2020-12** (and at 2× cost there). W was chosen on data including 2016-20, so for W this check is
   weaker (stated with any result).
5. One account unless the firm's own page allows copying one's own trades across accounts.

## Stage 1 (template kill check, before any firm hunting)
Data and engine: as CFDSWEEP (`scripts/cfdsweep_20261216.py`, `scripts/cryptostock_price_20261216.py`): worse of on-time
and 1-minute-late books, US100 cost 1.5 pts/round trip/micro-equivalent (2× = 3 pts), FX 1.5%, leverage cap applied.
Grid: shapes A–I of CFDSWEEP, **close-only breach** (`realtime_mll=False`: balance-based, both daily and max), size 100K,
template prices (eval $500, instant $1,000), **payout every 14 days** (typical first-payout wait; immediate was optimistic),
leverage **1:20 and 1:50 reported separately** (a firm must offer at least the leverage of the row that passes),
risks 0.25–3% (below the daily limit), strategies Z and W, one account.
Selection: per (strategy, shape, leverage), risk = best 2021-23 ROI among risks with 2021-23 ≥ 0. Then read once:
2024-26 $/yr, 2016-20 $/yr, both at 1.5 and 3 pts.
**Stage 1 survivor (kill-only):** 2024-26 ≥ $3,000/yr, ROI ≥ 49% (Topstep baseline), 2× cost 2024-26 > 0, 2016-20 > 0,
2016-20 at 2× cost > 0. No survivors → CFDSWEEP2 KILL (no balance-based CFD firm can pay; no firm hunt needed).
Inputs known at each decision: trade size fixed before entry from risk %; breach checked at each trade close
(balance-based) and day close; payouts on the 14-day clock; selection uses 2021-23 only.

## Stage 2 (only for surviving shapes): firm hunt
Firm names from balance-based-drawdown lists (render `bal40`), then each firm's own rule pages: breach basis (wording must
say floating/open P&L does not count, for daily and max), EAs/bots on indices, Malaysia, index leverage, minimum hold,
per-trade risk caps, copy rules, price, payout timing. Then rules gate (22 categories), then price on the firm's exact
rules with the Stage 1 bar, judged per firm. Results appended here.

## Stage 1 result (`docs/jx_runs/cfdsweep2_20261216.txt`): 0 survivors → CFDSWEEP2 KILL
All 36 (shape × strategy × leverage) rows lose money on 2016-20, and all lose at 2× cost there. Closest: W, instant
6% static, 1:20: 2024-26 $9,216/yr (56%) but 2016-20 −$618/yr (2× cost −$15,615); Z, same shape, 1:20: 2024-26
$27,338/yr (51%) but 2016-20 −$1,757/yr (2× cost −$21,367). With real leverage (1:20/1:50) and 14-day payouts, the
2-step and 1-step shapes give W only $500–$5,000/yr in 2024-26 and lose in 2016-20.
So even a CFD firm with Lucid's feature (loss limit on closed balance) would not pay for Z or W. Stage 2 (firm hunt)
is not run; the `bal40` render of balance-based-drawdown lists stays unread for this test.
Why futures firms differ (interpretation, not tested here): futures firms charge ~$100-200 for an account that
trades Z at full size, while CFD firms add spread cost (1.5 pts per round trip), leverage caps and 8-10% targets,
which Z and W only cleared in the 2021-26 regime.
