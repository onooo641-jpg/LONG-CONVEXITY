# PREREG #842 (2026-12-01): model correction — LucidFlex funded scaling plan

**Found.** Lucid's own page (support.lucidtrading.com 12945808, captured in `data/public/prop4_pages.json.gz`) says LucidFlex
funded accounts follow a scaling plan:
- 50K: 20 micros below $1,000 simulated profit, 30 below $2,000, then 40;
- updated at the end of each session;
- payouts lower the tier;
- "There is no scaling plan in the evaluation phase."

The model (`lucidflex()`, `funded_scaling=False`) allowed 40 micros from the first funded trade. This is a mechanical fix
(the firm's stated rule), not a strategy change.

**Fix.** New `XFARules.funded_ladder` (funded-only; evaluation keeps `combine_max_contracts`). Tested in `tests/test_recycle.py`.
Lucid 50K ladder: ((1000, 20), (2000, 30), (inf, 40)). The model applies it on the balance before each trade (end-of-session
update ≈ one trade a day for #829).

**Re-run (both with and without the ladder, same code otherwise):**
1. #829's five streams on 5 LucidFlex 50K accounts (40% rule), touch and through fills: 2021–26 $/yr, holdout $/yr, cash.
2. #839b with reserves (touch and through), same.
3. The friend's strategy on 1 LucidFlex 50K account: 2016–26 and 2021–26 net.

**Rule.** Any headline that moves by more than 5% is marked superseded in the ledger and replaced by the corrected figure.
Smaller moves are recorded as "unchanged within 5%". No pass/fail is re-judged unless a figure crosses its registered bar;
if one does, the verdict changes and that is stated.

```
uv run python -m scripts.lucid_scaling_842_20261201 | tee docs/jx_runs/lucid_scaling_842_20261201.txt
```
