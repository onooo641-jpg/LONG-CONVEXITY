# PREREG #871 (2026-12-03): a regime switch-off for the friend's strategy

**Why.** #869: the strategy had no edge in 2010–15, and it lost in 2016–20. The largest risk to the plan is trading
through a dead period. A rule that pauses new trades when the strategy's own recent results fall below breakeven, and
resumes when they recover, could protect the plan whatever the market does next.

**Rule (fixed before any run):**
- The strategy's signals are always generated and recorded on paper (its own trades, $1,300, 0.75R).
- Before each trade: compute the win rate of the previous **N = 40** paper trades (only trades closed before this
  entry; knowable).
  - Breakeven BE = 1 / (1 + target_r) = 57.1% at 0.75R.
  - **Pause** (skip real trades) when the rolling win rate < BE.
  - **Resume** when it reaches ≥ BE + 3 percentage points.
- Paused trades are not taken in the prop accounts; paper tracking continues.
- Information rows only: N = 20 and N = 60.

**Model:** one account, Lucid (scaling plan, DLL on open loss) and Topstep 50K Consistency. Windows: EARLY
2010-06..2015-12, SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26.

**PASS (both firms):**
- with the switch, EARLY and SEARCH $/yr are each ≥ without it (it protects in the dead periods); and
- VALIDATE + HOLDOUT $/yr with the switch is ≥ 90% of without (it costs at most 10% in the good regime).

**Command:** `uv run python -m scripts.regime_871_20261203 | tee docs/jx_runs/regime_871_20261203.txt`; re-run once.
