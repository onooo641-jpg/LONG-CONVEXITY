# PREREG #864 (2026-12-02): risk per trade for Jx's own five streams (#829) at Lucid

**Why.** #863 found the friend's strategy earns far more at Lucid and Topstep with $1,300 risk per trade than with
$900. The own streams were only tested on target and range length (#863 B), never on size.

**Rule (same as #863 A).**
- Each stream on its own Lucid account (scaling plan `funded_ladder` 20/30/40, DLL $1,200 applied on open loss
  `mae_usd`, 40% evaluation consistency).
- Risk per trade ∈ {$500, $700, $900 (current), $1,100, $1,300}, trades scaled by risk/900. The 5-account portfolio is
  the sum.
- **Pick:** the risk with the best portfolio VALIDATE (2021–23) $/yr among those whose cash ≤ 1.5× the $900 cash.
- **Adopt only if** HOLDOUT (2024–26) ≥ 1.15 × the $900 HOLDOUT, SEARCH (2016–20) ≥ the $900 SEARCH, and the $900 →
  pick coin flip does not fall.
- Info rows at $1,500 and $2,000 (no selection from them).

**Command:** `uv run python -m scripts.own_risk_864_20261202 | tee docs/jx_runs/own_risk_864_20261202.txt`; re-run
once, identical.

## Result (2026-12-02; `docs/jx_runs/own_risk_864_20261202.txt`, identical on re-run): keep $900 (by the rule)
| Risk | SEARCH $/yr | VALIDATE $/yr (cash) | HOLDOUT $/yr |
|---|---|---|---|
| $900 (current) | 5,875 | 14,732 ($2,025) | 14,875 |
| $1,100 | 6,252 | 14,172 ($2,732) | 18,230 |
| $1,300 | 7,869 | 20,299 (**$4,968**) | 19,419 |
| $1,500 [info] | 5,432 | 14,595 ($5,446) | 11,562 |

- **Pick: $900.**
  - $1,300 is excluded by the cash filter: its cash is $4,968, above 1.5 × $2,025.
  - $1,100 has a lower VALIDATE.
- **Information, not adopted:** $1,300 is higher in every window and still within the plan's $5,000 cash bar. A
  re-registered test could consider it, but this rule keeps $900.
- **The curve turns after $1,300**, unlike the old DLL artefact.
