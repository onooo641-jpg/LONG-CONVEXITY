# PREREG ZSEARCH2 (2026-12-08): a statistical second search on Z's code

**Question (Jx, 2026-12-08).** Re-run the search on Z's code with the lessons learnt, more statistically. Is there a
*procedure* that beats Z (default settings, $1,300) on 5 LucidFlex 50K in 2024-01..2026-10?

## Lessons applied

| Lesson | Where it came from | How it is applied here |
|---|---|---|
| The engine can be gamed | Fill-bar flaw | Every figure uses certain-only fills. Every figure is the worse of on-time and 1 min late. |
| Picking the best backtest mostly picks luck | Selection haircut (48%); 3,000-setting searches | The test asks whether **selection has skill** before trusting any pick. Probability of backtest overfitting (PBO) is measured. |
| Lone peaks fail | Plateau checks in the earlier searches | Choices are made on neighbourhood-averaged scores. |
| 2024–26 is Jx's headline | Jx | It is never used to choose anything. Each method is judged on it once. |

## Data

- The 1,000 settings of the corrected-engine search (cache `data/cache/combo875`). Space: lookback, penetration,
  confirm, FVG, entry point, stop buffer, target 0.5–1.5R, max/min stop, cut-off 14:00/15:00, CHoCH on, risk $900/$1,300.
- Z = default settings at $1,300.
- Model: corrected AUDITW model, Lucid micro costs, $1,200 cap.

## Stage 0: does picking settings have any skill? (existing results; minutes; KILL-ONLY)

Uses the stored per-window one-account $/yr (worse of on-time and late) of the 1,000 settings.

**Measures:**
- Spearman ρ between the 2016–23 score (time-weighted SEARCH+VALIDATE, Lucid) and 2024–26 (Lucid), with a
  permutation p-value (2,000 shuffles, seed 1).
- The 2024–26 mean of the top 50 by the 2016–23 score, against the mean of all 1,000 and against Z.

**Stage 0 kills "pick one best setting" (methods B1 and B2 below) if either holds:**
- ρ < 0.10;
- the top-50 mean in 2024–26 is at or below the all-settings mean.

The neighbour ensemble (A) does not rely on selection and runs regardless.

## Stage 1: build monthly books for every setting (compute; no decisions)

For each of the 1,000 settings, plus Z and Z's one-step neighbours, store trades for on-time and 1 min late at the
setting's risk:
- columns: entry_ts, exit_ts, net_pnl, mae_usd;
- cache: `data/cache/zsearch2`, gitignored.

Monthly net $ per setting (worse-of not possible per trade, so both books are kept).

**PBO** by combinatorially symmetric cross-validation:
- 2016-01..2023-12 monthly net (late book), split into 16 blocks, all C(16,8) splits;
- the in-sample best by mean monthly $ is ranked out of sample;
- PBO = share of splits where it falls below the out-of-sample median.

PBO is reported, never tuned.

## Stage 2: methods, each an executable year-by-year replay (inputs known before each year starts)

- **A. Neighbour ensemble (no selection).** Z plus its one-step neighbours, each at $1,300 / k. Neighbours are settings
  differing from Z in one value by one step, within the space. This spreads Z's entries over nearby rules to reduce
  dependence on exact fills.
- **B1. Walk-forward best.** Each 1 January from 2019, pick the setting with the best trailing-36-month Lucid
  one-account $/yr. Lucid $ is computed with `M.series` on that setting's late book, over the 36 months ending
  31 December. The score is neighbourhood-averaged: the setting's own score averaged with its evaluated one-step
  neighbours'. Trade the pick for that calendar year.
- **B2. Walk-forward top-5 ensemble.** The same ranking; the top 5 each at $1,300 / 5.
- **C. Z itself.**

For each method, the yearly picks are joined into one book. The on-time and 1-min-late versions are each run through
the 5-account LucidFlex S50 pipeline (`L.plan`, FX, CrossTrade) for VALIDATE 2021–23 and HOLDOUT 2024–26. The worse
of on-time and late is reported.

## Pass (fixed now; all must hold)

1. The method's worse-of 2024–26 $/yr (5 Lucid accounts) ≥ 1.20 × Z's, AND its 2021–23 ≥ Z's.
2. For B1/B2: Stage 0 not killed, and PBO < 0.30.
3. Max cash in the S50 pipeline ≤ 1.25 × Z's.

A pass makes the method a candidate for the forward log (NinjaTrader Sim), not for money. Otherwise Z stays.

## Commands

- Stage 0: `uv run python -m scripts.zsearch2_20261208 --stage 0 | tee docs/jx_runs/zsearch2_stage0_20261208.txt`
- Stages 1–2: `uv run python -m scripts.zsearch2_20261208 | tee docs/jx_runs/zsearch2_20261208.txt`

Re-run once and confirm identical output.
