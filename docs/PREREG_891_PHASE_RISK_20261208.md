# PREREG #891 (2026-12-08): different risk in the evaluation and the funded phase at Lucid (never tested)

**Why (Jx: research ways to increase profits).** Every Lucid figure so far uses one risk for every phase.
- **Evaluation:** a loss costs at most the reset fee.
- **Funded:** a loss can end an account that pays out.

So the best risk may differ by phase. #877/#879 tested only one risk for all phases.

## Rules gate
The existing LucidFlex 50K own-streams entry in `backtest/rules_register.py`: 0 unknown. Sizes stay inside Lucid's
evaluation maximum and funded scaling plan, as already modelled (`L.RULES`, `L.FUNDED`, `L.LIVE`). Nothing new.

## Rule (fixed now)
- **Streams and model:** the #829 streams on 5 LucidFlex 50K, the #879 S50 pipeline:
  - through entries;
  - Lucid costs `C850.recost(…, "A")`;
  - per-trade loss cap $1,200 (`M.capped`);
  - `L.plan` with reserve off;
  - after FX and CrossTrade.
- **Grid:** evaluation risk E ∈ {$900, $1,300, $1,800, $2,400} × funded and live risk F ∈ {$900, $1,300, $1,800}: 12
  pairs. (1,300, 1,300) is S50.
- **Implementation:** each phase function (`eval_phase`, `funded_phase`, `live_phase`) gets the same trades scaled to its
  own risk.
- **When inputs are known:** the risk of a trade depends only on the phase the account is in when the trade is entered,
  which the account state knows in real time. No outcome is used.
- **Windows:** SEARCH / VALIDATE / HOLDOUT / JUDGED, plus max cash.

## Decision (same rule as #879)
A pair replaces S50 only if all of these hold:
- it is the best pair on SEARCH;
- its SEARCH, VALIDATE and HOLDOUT are each ≥ S50's;
- max cash ≤ $10,000.

Otherwise S50 stays. All 12 pairs are reported.

Command: `uv run python -m scripts.phase_risk_891_20261208 | tee docs/jx_runs/phase_risk_891_20261208.txt`. Re-run once
and confirm identical output.

## Result (`docs/jx_runs/phase_risk_891_20261208.txt`): keep $1,300 in both phases
- **Best on SEARCH: (1,300, 1,300)**, which is S50 (reproduced exactly: $4,476 / $13,104 / $19,123 / $16,370).
- **No pair beats it on SEARCH.** Higher evaluation risk is worse in every window: the $1,200 per-trade cap and the
  evaluation contract maximum bind, and more evaluations fail.
- **Information:** E $900 / F $1,300 earns $15,784/yr JUDGED on $3.8K max cash (S50: $16,370 on $5.8K), but is lower on
  SEARCH and HOLDOUT. It is a cash-saving option, not a profit lever.
