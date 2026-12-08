# PREREG LEVERSZ (2026-12-08): raise Z's start-up coverage while keeping cash low (one LucidFlex 50K)

**Question (Jx).** Can more start months be covered for less cash?

**Levers tested** (Z, one LucidFlex 50K, certain-only fill bar, 1 minute late, the stricter view):
- **Risk per trade:** $600 / $900 / $1,100 / $1,300.
- **CrossTrade:** with it ($49/mo) or without it (NinjaTrader-native).

Book: `C875._book(bars, {}, risk, late=True)` with direct sizing at each risk, Lucid micro costs, $1,200 per-trade cap.

**Measures, per risk:**
- Share of the 118 monthly starts (2016-01..2025-10) whose deepest cumulative cash stays within $500 / $750 / $1,000 /
  $1,500, with and without CrossTrade.
- The same for the 2024–25 starts only.
- Cash covering 50% and 75% of starts.
- Median days to first payout.
- One-account $/yr for 2024–26 (Jx's headline period) and 2016–20, after FX, with and without CrossTrade (`L.plan`).

**Decision (fixed now):** none is automatic. The table goes to Jx. A risk level is called a "better start" only if its
2024–26 $/yr is at least 80% of $1,300's while coverage at $1,000 is higher.

Command: `uv run python -m scripts.levers_z_20261208 | tee docs/jx_runs/levers_z_20261208.txt`. Re-run once and
confirm identical output.
