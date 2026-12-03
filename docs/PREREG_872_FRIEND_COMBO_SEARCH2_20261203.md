# #872 Second combination search around W (pre-registered 2026-12-03, before any #872 result)

## Question
Is there a setting of the friend's ltf_sweep rules that beats W (#868's robust pass) by a margin that is not luck?

## What #868 taught (why this design)
1. W's target (0.5R), max stop (60 pt) and stop buffer (0.5) were each the smallest value tested, so the optimum may lie
   past the grid edge.
2. Small targets are most flattered by touch fills, so #872 scores everything with strict fills (entry and target need
   one tick beyond: `entry_fill_mode` = `exit_fill_mode` = "through").
3. Three rules were never varied: sweep cut-off (`session_end`), minimum stop (`min_risk_points`) and `require_choch`.
4. 2024–26 has been looked at once (#868 step 3). It is looked at once more here, only for the top 3, with a higher bar.

## Data and costs
- **Data:** NQ 1m (`data/raw` shards). Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10-29, EARLY
  2010-06..2015-12.
- **Costs and accounts:** MNQ commission and 1-tick stop slippage as in the engine, $1,300 risk, one account. Lucid
  (scaling ladder, DLL on open loss, 40% consistency) and Topstep 50K Consistency (`better_865.FIRMS`).

## Search space
All other rules stay as his.

| Setting | Values |
|---|---|
| lookback_candles | 3, 4, 5, 6, 7, 8 |
| min_penetration | 0.5, 1, 1.5, 2, 3, 4 |
| confirm_within_bars | 30, 40, 45, 50, 60, 75 |
| min_fvg_size | 0.25, 0.5, 0.75, 1 |
| entry_at | mid, shallow, deep |
| stop_buffer_points | 0, 0.25, 0.5, 1 |
| target_r | 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6 |
| max_risk_points | 30, 40, 50, 60, 75 |
| min_risk_points | 1, 3, 5, 8 |
| session_end (ET) | 13:00, 14:00, 15:00 (never 11:00) |
| require_choch | yes, no |

## Sampling (1,000 combinations, deterministic, as #868 addendum H)
- **Round 0 (1–250):** 70% drawn from a prior, 30% uniform.
  - The prior is the per-value mean 2016–23 score over #868's 1,000 results.
  - Values #868 never tested get the best tested value's score (optimism, so the grid edge is explored).
  - Seed 3.
- **Rounds 1–2 (251–750):** re-learned from all results so far (min over firms of SEARCH + VALIDATE; never HOLDOUT).
  70% guided, 30% explore. Seeds 2 and 4.
- **Round 3 (751–1,000):** every unevaluated one-step neighbour of the top 10, then guided. Seed 5.

## Selection (decisions use only data before 2024; HOLDOUT is read once)
- **Benchmark:** W, under the same strict fills.
- **Step 1:** top 20 by VALIDATE (min over firms) with VALIDATE ≥ W's at both firms. Plateau flag as #868 E.
- **Step 2 (vet):** SEARCH ≥ W's SEARCH at both firms, and EARLY ≥ his original rules' (0.75R) EARLY at both firms.
- **Step 3:** HOLDOUT for the top 3 vetted, looked at once. **PASS** if HOLDOUT ≥ 1.10 × W's HOLDOUT at both firms.
- **Jx's list (as #868 F):** every combination whose 2021–26 time-weighted $/yr is ≥ W's at both firms and whose
  SEARCH ≥ W's, with phase, plateau flag and held-out flag.

## When inputs are known
Each combination is a fixed rule set. Every order uses only bars up to its signal (the `generate_orders` replay);
selection reads only windows before 2024.

## Robustness (only if there is a PASS; kill-only)
Same as #868 addendum J, against W:
- entry 1 minute late;
- touch fills;
- coin flip, full 2016–26, must beat its median at both firms.

## Execution and reproducibility
- **Where:** GitHub Actions (`combo868.yml`, generalised; 20 runners). Results go to `data/combo872/`.
- **Merge:** `uv run python -m scripts.friend_combo_872_20261203 | tee docs/jx_runs/friend_combo_872_20261203.txt`; re-run
  once and confirm identical output.
- **Caveat:** HOLDOUT is now on its second look. Any pass still needs the forward log before Jx changes the live
  rules.
