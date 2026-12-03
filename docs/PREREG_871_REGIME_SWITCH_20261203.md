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

## Result (`docs/jx_runs/regime_871_20261203.txt`): FAIL; the switch is not worth it
| One account, $/yr | EARLY 2010–15 | SEARCH 2016–20 | VALIDATE 2021–23 | HOLDOUT 2024–26 |
|---|---|---|---|---|
| Lucid, no switch | −$245 | $3,659 | $11,007 | $15,796 |
| Lucid, switch N=40 | −$115 | $2,195 | $9,406 | $13,251 |
| Topstep, no switch | −$715 | $2,379 | $7,379 | $14,192 |
| Topstep, switch N=40 | −$661 | $1,624 | $7,099 | $14,054 |

- **Lucid:** the switch costs 15% of 2021–26 (limit 10%) and lowers 2016–20. Fails.
- **N = 20 and 60 (information):** worse.
- **Useful finding:** with no edge (2010–15), a prop account loses only about $250–700/yr, because the loss is capped
  at fees. The forward log is a sufficient guard; no automatic switch is needed.

**Re-run (2026-12-03):** identical output confirmed (diff empty).
