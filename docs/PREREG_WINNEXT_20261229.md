# WINNEXT (29 Dec 2026): can the coming win rate be seen in advance? (information only, no rule comes from it)

**Question (Jx):** how to know if the market will be above or under 18% winners.
- **Data:** the engine's full trades since 2016, in date order.
- **Shown:** (1) spread of the yearly win rates against the spread pure chance gives at one constant win rate (10,000 shuffles, seed 1); (2) win rate and average result of the next 60 and 125 trades after the last 60 and 125 trades had under 18% or at least 18% winners, with the correlation and its share of shuffles at least as large. Non-overlapping blocks for the correlation.
- Any filter from this would need its own pre-registration. **Command:** `uv run python -u -W ignore -m scripts.winnext_20261229`

## Result (29 Dec 2026): not predictable from past wins
Yearly rates 16 to 22% (spread 1.8 points) are no wider than pure chance around one constant 19.6% (2.3 points, usual range 16 to 23%). After 60 trades under 18%: next 60 win 20.5%; otherwise 19.3%. After 125 under 18%: 20.1% against 19.5%. Correlations -0.16 and +0.04, both within chance. `docs/jx_runs/winnext_20261229.txt`.
