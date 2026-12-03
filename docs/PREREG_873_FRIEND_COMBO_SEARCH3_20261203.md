# #873 Third combination search around W, robust by construction (pre-registered 2026-12-03, before any #873 result)

## Question
Is there a setting of the friend's ltf_sweep rules that beats W (#868) by a **wide margin (≥ 20%)**, under the
harshest execution we model?

## Lessons applied
- **From #872:** W2 won on strict fills but collapsed with a 1-minute-late entry.
  - So every combination, and W itself, is scored in every window as the **worse of**:
    - strict fills (entry and target need one tick beyond);
    - strict fills with every order's `valid_from` moved 1 minute later.
- **Also from #872:** without CHoCH the setups repaint, so `require_choch` is fixed to yes.
- **Max stop range:** 40–90. The 30-point max stop that made W2 fragile is out.
- **Sweep cut-off:** 14:00 or 15:00 ET (never 11:00).

## Data, costs, firms, windows
Same as #872: $1,300 risk, one account, Lucid and Topstep (`better_865.FIRMS`). Windows: SEARCH 2016–20, VALIDATE
2021–23, HOLDOUT 2024-01..2026-10-29, EARLY 2010-06..2015-12.

## Search space
lookback 3–8; penetration 0.5/1/1.5/2/3; confirm 30/40/45/50/60/75; FVG 0.25/0.5/0.75/1; entry mid/shallow/deep;
buffer 0.25/0.5/1/2; target 0.4/0.45/0.5/0.55/0.6/0.75; max stop 40/50/60/75/90; min stop 1/3/5; cut-off 14:00/15:00;
CHoCH yes.

## Sampling (1,000, deterministic)
- **Round 0 (1–250):** uniform random, seed 3. The #872 prior is not used because it favours the fragile region.
- **Rounds 1–2:** re-learned from all results so far (worst-case SEARCH + VALIDATE; never HOLDOUT), 70% guided and
  30% explore, seeds 2 and 4.
- **Round 3:** one-step neighbours of the top 10, then guided, seed 5.

## Selection
Every figure is worst-case.
- **Step 1:** top 20 by VALIDATE with VALIDATE ≥ W's at both firms. Plateau flag.
- **Step 2:** SEARCH ≥ W's and EARLY ≥ his original rules' (0.75R) EARLY, at both firms.
- **Step 3:** HOLDOUT for the top 3 vetted, looked at once (the third look at 2024–26 across #868–#873). **PASS** if
  HOLDOUT ≥ **1.20 ×** W's HOLDOUT at both firms.
- **Jx's list:** every combination with 2021–26 time-weighted $/yr ≥ W's and SEARCH ≥ W's, at both firms.

## After a PASS (kill-only)
- **Replay gate:** the live engine (`forward_822.run_model`) must send exactly the whole-day replay's orders on each
  of the last 60 sessions.
- **Touch fills:** the combination must be ≥ W in VALIDATE and HOLDOUT at both firms.
- **Coin flip:** strict fills, full 2016–26; the real result must beat the coin-flip median at both firms.

## Execution
- **Where:** GitHub Actions (`combo868.yml`, search=873), results in `data/combo873/`.
- **Merge:** `uv run python -m scripts.friend_combo_873_20261203 | tee docs/jx_runs/friend_combo_873_20261203.txt`. Re-run
  once and confirm identical.
- **Caveat:** HOLDOUT is on its third look. Any pass still needs forward-log sessions before Jx switches the live rules.

## Result (2026-12-03): FAIL (W stays best)
**Benchmark.** W, worst case (strict fills, or strict + 1 min late, whichever is worse):

| Window | Lucid | Topstep |
|---|---|---|
| SEARCH | $2,246 | $1,055 |
| VALIDATE | $18,393 | $21,496 |
| HOLDOUT | $14,454 | $9,834 |

**Steps 1–2.** 5 combinations vetted.

**Step 3.** HOLDOUT for the top 3 (third look at 2024–26). All fail; none comes close to the 1.20 × bar at both firms.

| lookback | pen | confirm | target | max stop | Lucid | Topstep |
|---|---|---|---|---|---|---|
| 6 | 0.5 | 45 | 0.5 | 40 | $13,109 (−9%) | $10,769 (+10%) |
| 8 | 1.0 | 45 | 0.5 | 50 | $11,877 | $8,338 |
| 5 | 1.0 | 45 | 0.55 | 50 | $10,041 | $6,496 |

**Jx's list (addendum F).** 95 of 1,000 combinations beat W over 2021–26 at both firms. The best is lookback 6,
pen 1, confirm 40, FVG 0.5, target 0.4, max stop 60: Lucid $19.3K vs $16.5K (+17%), Topstep $19.8K vs $15.8K (+25%).
Its HOLDOUT is about equal to W's (Lucid $15.9K, Topstep $11.7K), so its gain comes from 2021–23, the window it was
chosen on.

**Conclusion.**
- Over three searches (3,000 combinations), no setting beats W by ≥ 20% on the held-out years under harsh execution.
- W is near the top of what these rules can do.
- A +50% gain would need a new signal or more accounts, not a new setting.

Merge: `docs/jx_runs/friend_combo_873_20261203.txt`. The re-run identity check is recorded in FIGURES_LEDGER COMBO873.
