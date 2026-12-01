# PREREG #529 executor replay (2026-12-01): does the live program reproduce the backtest?

**Why.** #529 has a planner (`tools/wick529/planner.py`) but nothing that places bids, exits at the close, cancels stale bids
or enforces the pot. Before 2027-01-26 (forward-test go/no-go) a live program has to exist, and the backtest figure is only a
fair estimate of it if the program, run day by day, makes the same trades. This replay checks that.

**Program under test.** `tools/wick529/executor.py` (new). One daily cycle just after 00:00 UTC:
1. cancel all of its own resting bids from the previous day;
2. close every lot whose exit is due (reduce-only IOC);
   - a #389 fill exits at the close of its fill day;
   - a #522 fill exits at the next day's close;
   - every lot in a coin where a #522 bid filled that day exits at the next close (the planner's documented deviation);
3. stop placing new bids if equity has fallen more than the kill threshold below its high-water mark (default $3,150, the
   reserve from `docs/PREREG_529_START_RISK_20261129.md`);
4. plan the day's bids with the planner's own functions (`levels`, `plan_for`), then:
   - round prices down to Hyperliquid's tick rules (5 significant figures, at most 6 − szDecimals decimals);
   - round sizes down to szDecimals;
   - drop orders under $10;
5. place the bids: post-only (ALO), or a plain limit if the bid is at or above the best ask at placement;
6. write every action to a journal.

**Replay.** The same cycle, run day by day on Hyperliquid daily candles with a paper exchange.
- **Data:** `data/public/uncharted_385_candles.parquet`.
- **Window:** 2024-02-01..2026-10-31, the window of R12/R13.
- **Fills:** harsh terms as in the engine: a bid fills only if the day's low is ≥ 2% through it; the fill price is
  min(bid, open); costs × 3 (`R9.HL_COST`).
- **Pot:** $15,000 of notional (equity × leverage), constant, as in the engine.
  - **Live-like margin:** carried #522 lots use margin too. Fills beyond the pot are rejected one by one, in a random order
    within each day (seed 1), since daily bars do not show which wick came first.
- **Sizes:** each bid is min($1,500, 1% of the previous day's USD volume), as the planner does. The engine used the fill day's
  volume, which is not known when the bid is placed.
- **szDecimals:** not in the candle file. The replay rounds prices only (5 significant figures, rounded down) and leaves sizes
  unrounded; it says so.
- **Not modelled here** (already measured in R13): open-gap post-only rejection, funding and delisting. Exit slippage beyond the
  costs × 3 is not modelled either.

**Reference.** The engine's book for the same window and terms: R12/R13 = **$15,118/yr**, reproduced in the same run.

**Reported.**
- Replay $/yr, fills, and the ratio to the engine.
- The effect of each deviation alone, starting from the engine:
  - previous-day sizing;
  - both bids filling on deep days;
  - margin with carried lots, first come first served;
  - price rounding;
  - the $10 minimum.
- The worst month and the largest drawdown of the replay, and the kill switch's effect if it ever triggers.

**Pass criteria (registered now):**
- **PASS:** replay ≥ **80%** of the engine's $/yr **and** ≥ **$10,000/yr** on the $15K pot. The backtest figure is then a fair
  estimate of the program.
- **FAIL:** otherwise. Report which deviation costs most, change the executor's design to remove it (e.g. pro-rata sizing), and
  re-register before re-running. The rule (#389 + #522) is never changed.

**Unit tests (before the replay):** lot accounting and exit timing, idempotent re-runs (no double placement on the same day),
cancellation of stale bids, the kill switch, tick rounding, and the ALO / plain-limit choice.

```
uv run pytest -q tests/test_wick529_executor.py
uv run python -m scripts.replay_529_executor_20261201 | tee docs/jx_runs/replay_529_executor_20261201.txt
```
