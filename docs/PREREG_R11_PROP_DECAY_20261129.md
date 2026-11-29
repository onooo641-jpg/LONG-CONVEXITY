# R11 (#772): prop recycling robustness — by era and under strategy decay — pre-registered 2026-11-29, before running

**Why:**
- The prop income rests on the friend's NQ strategy keeping its edge.
- Execution stress was done in `docs/AUDIT_PRE_LIVE_20261126.md`. **Time stability and decay** were not.

**Data and rules:**
- The friend's NQ trades at $900 risk (`scripts/portfolio_my_20261123.T`).
- Real-time loss-limit model (`realtime_mll=True`).
- Products:
  - Topstep 50K Consistency path;
  - LucidDaily 50K (EOD evaluation, intraday-funded default, $85.40).

**Checks:**
1. **By era:** run `recycle` separately on trades in 2016-01..2019-12, 2020-01..2022-12 and 2023-01..2026-10. Net $ and $/yr.
2. **Decay:** scale each trade's **gross** P&L and its open-P&L excursions by 0.75 and by 0.50, keep commissions, and run over
   2016–26.
3. **Recent window:** 2024-01..2026-10 alone.

**Robust if:**
- net > 0 in **every era** and in the recent window, **and**
- net > 0 at 0.75 decay.
- The 0.50-decay result is reported as the stress floor.

**Script/output:** `scripts/r11_prop_decay_20261129.py` → `docs/jx_runs/r11_prop_decay_20261129.txt`, re-run identical.

## Amendment (2026-11-29, before running): decay defined as an edge shift, not a scale
- Scaling every trade by 0.75 would also shrink losses, which makes prop accounts safer, not decayed.
- **Decay is therefore a per-trade shift:**
  - c = d × mean gross P&L ($47.78 per trade over 2016–26), for d = 0.25, 0.50 and **1.00** (zero gross edge);
  - gross and net each fall by c;
  - the adverse excursion `mae_usd` (a positive magnitude) rises by c, and the favourable `mfe_usd` falls by c (floored at 0).
- **Robust if:** net > 0 in every era and in the recent window, and net > 0 at d = 0.25.
- d = 0.50 and d = 1.00 are reported as stress floors. d = 1.00 shows how much of the income is structural, i.e. does not depend on
  the strategy's edge.

## Result (2026-11-29; `docs/jx_runs/r11_prop_decay_20261129.txt`, re-run identical)

| | Topstep 50K Consistency | LucidDaily 50K ($85.40, intraday-funded) |
|---|---|---|
| Full 2016–26 | $39,949 (41 payouts) | $30,467 (63 payouts) |
| 2016–2019 alone | **−$3** (break-even, 5 payouts) | +$2,562 ($641/yr) |
| 2020–2022 alone | +$4,488 ($1,497/yr) | +$2,499 ($833/yr) |
| 2023–2026 alone | **+$35,416 ($9,246/yr)** | +$25,322 ($6,611/yr) |
| Recent 2024–26 | +$20,181 ($7,129/yr) | +$16,622 ($5,871/yr) |
| Edge −25% | $29,622 | $23,735 |
| Edge −50% | $26,204 | $20,916 |
| **Edge −100% (zero gross edge)** | **$13,763** | $3,351 |
| Verdict (registered) | **NOT ROBUST** (2016–19 net −$3, i.e. break-even) | **ROBUST** |

**Reading:**
- **Topstep fails by $3** in 2016–19, a break-even era, so read it as flat. **The income is concentrated in 2023–26**, which
  matches the friend's strategy doing better recently. Recent years make $6–9K/yr per account.
- **Much of Topstep's income is structural.** With the strategy's gross edge set to zero, Topstep still nets $13.8K over 10 years.
  That is the prop structure paying: losses capped at fees, payouts on winning streaks. Lucid depends more on the edge (zero edge:
  $3.4K).
- **Decay tolerance:** losing 25–50% of the edge costs about a quarter to a third of the income. It stays positive on both firms.
- **Risk to watch:**
  - if the market behaves like 2016–19 again, Topstep income can fall to about zero for years (not a loss, just fees in, payouts out);
  - the live comparison gates (fill, slippage, timing) remain the main check.
- **Ledger note:** the current audit output gives LucidDaily $30,467. The $27,301 in AUD1/AUD3 rows of the figures ledger is an older
  run of the same script.
