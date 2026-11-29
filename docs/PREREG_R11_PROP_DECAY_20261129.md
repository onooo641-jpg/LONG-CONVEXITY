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
