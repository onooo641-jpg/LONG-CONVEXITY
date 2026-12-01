# PREREG #824 (2026-12-01): Jx's own setups with prop-shaped targets at Lucid (the fallback if Lucid refuses the friend's strategy)

## Question
- #822 failed after the correction: the repo's own setups, with their published 2R targets, make winning days too big for
  LucidFlex's 40% evaluation consistency rule.
- The friend's 1:1 trades never break it.
- If Lucid does not allow the friend's strategy (support question 3), can Jx's **own** setups, with a smaller target fixed in
  advance, fill Lucid's 5 accounts profitably?

## Configurations (15, the full grid)
- **Setups:** silver_bullet, turtle_soup, ob_retest, breaker_retest, sfp_reversal (the 5 that passed #822's replay gate). Entry
  and stop rules are unchanged.
- **Target:** `target_r` ∈ {0.75, 1.0, 1.25} × risk; turtle_soup with `target_mode="fixed_r"`.
- Changing the target only moves the exit price, which is fixed at signal time, so the replay-gate result carries over. A
  2-day spot check per setup is re-run anyway.

## Data, product, costs
- NQ 1m/5m 2016-01..2026-10; $900 risk; `simulate` as #822.
- LucidFlex 50K DLL ON, **with the 40% evaluation consistency rule** (`combine_consistency=0.40`, addendum C of #822).
- Anti-hedge across Jx's accounts; coin flip 200 runs, seed 1.

## Decision-time table
| Decision | Input | Known when |
|---|---|---|
| Entry, stop, exit | the setup's rules; target = entry ± target_r × risk | signal bar close |
| Choice of target_r per setup | SEARCH 2016-01..2020-12 only: the target_r with the highest Lucid real net among those with real > 0 **and** coin-flip median > 0 | 2020-12-31 |
| Setup kept | it has at least one qualifying target_r on SEARCH | 2020-12-31 |
| Anti-hedge | positions open in Jx's other accounts at the entry minute | entry minute |

## Windows
- SEARCH 2016–20 (choice).
- VALIDATE 2021–23 and HOLDOUT 2024-01..2026-10 (judged together; holdout also alone).

## PASS (#824), P-own at Lucid, 2021-01..2026-10 — all of:
1. ≥ 3 setups kept;
2. net ≥ $8,000/yr;
3. cash on hand ≤ $10,000;
4. HOLDOUT net > 0;
5. every kept setup has a positive coin-flip median on VALIDATE (the structure still pays it out of sample).

**No comparison with the friend's strategy:** this is the fallback for when that strategy cannot be used at Lucid. The B-5
figure is reported for information.

```
uv run python -m scripts.own_targets_824_20261201 | tee docs/jx_runs/own_targets_824_20261201.txt
```

## Result (2026-12-01): FAIL (`docs/jx_runs/own_targets_824_20261201.txt`)
- **Selection:** on SEARCH most configurations have a negative coin-flip median, so only turtle_soup 1.0R qualifies.
- **P-own:** 1 account, $2,394/yr. It fails "3+ setups" and "≥ $8K/yr".
- **Observation, data-selected, NOT a result:** at 1.0R the real P&L is positive in all three windows for silver_bullet
  ($15.4K / $18.8K / $22.1K), ob_retest ($13.8K / $11.0K / $20.9K) and breaker_retest ($5.3K / $22.1K / $30.3K).
  - This was seen after the run, so it can only be tested on new data. Pre-registered as forward-only #825 (below).

## #825 (forward-only, registered 2026-12-01 before any forward data)
- **What:** the 1.0R versions of the 5 setups go into the daily forward log (`scripts/forward_822.py`, live engine, Yahoo NQ).
- **Judged on 2026-12-02 onward only,** at the first check after each setup has 40 forward trades:
  - mean net per trade > $0 at $900 risk;
  - and over the forward window, a LucidFlex (40% rule) recycle path for the setup that is net positive.
- Pass needs ≥ 3 setups. Nothing before 2026-12-02 counts. No money before a pass.
