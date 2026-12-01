# PREREG #840 (2026-12-01): a reserve Trading Combine beside the friend's Topstep XFA

**Why.**
- #839b showed a reserve evaluation cuts downtime at Lucid by 28–35%.
- Topstep's own page (8284217) lets passed Combines wait for activation: "multiple passed Trading Combines". With 5 XFAs
  active, the activation button is greyed out until one closes.
- A passed Combine's subscription is cancelled automatically, so a waiting reserve costs nothing.

**Design.** As #839b's slot simulation (validated pieces from `backtest/recycle.py`), for **one** Topstep 50K Consistency
account on the friend's strategy (`TS_CONS`, real-time loss limit), 2021-01..2026-10:
- Evaluation phase: `recycle()` from t; first `passed`; money = cash − cost.
- Funded phase: `instant_funded`, Combine fees zeroed. **The $149 activation fee is charged at each funded start** (as the
  plain model charges it).
- No reserve (validation) must reproduce plain `recycle()` within 1%.
- With a reserve: a reserve Combine starts when an XFA starts. Once passed, it waits (its subscription stops) and activates
  when the XFA ends.
- Friend's trades as in the plans (no anti-hedge needed for one account).

**PASS (#840)** — all of:
1. validation within 1%;
2. net/yr ≥ 1.2 × no-reserve;
3. HOLDOUT > no-reserve;
4. cash ≤ $10,000.

**Usable only if** the friend's strategy is allowed at Topstep for Jx (support questions 1 and 2).

```
uv run python -m scripts.reserve_840_20261201 | tee docs/jx_runs/reserve_840_20261201.txt
```

## Addendum A (2026-12-01, before any run): how the subscription is charged
- Plain `recycle()` charges the $49 subscription for the whole run, including funded time.
- Topstep's own page says a passed Combine's subscription is cancelled automatically. So the pieces charge it only while an
  evaluation runs; a reserve Combine pays its own subscription while it evaluates.
- **Validation (check 1)** chains the pieces with no reserve and also charges $49/30.4 a day during funded phases (plain's
  convention). It must match plain `recycle()` within 1%.
- **Checks 2–4** compare reserve and no reserve under the same, realistic convention (subscription only while evaluating).
  The realistic no-reserve figure is also reported.
