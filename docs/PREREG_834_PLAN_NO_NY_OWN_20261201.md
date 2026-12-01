# PREREG #834 (2026-12-01): own streams outside New York + the friend's strategy at Topstep

**Why.** In the plans after #829, the anti-hedge filter skipped 865 of the friend's trades: they faced the other way from Jx's
own NY streams at the same moment. Removing the own NY streams (NQ NY 15m, ES NY 15m) clears the conflict. Jx then runs:
- 3 Lucid accounts: NQ ASIA 30m, NQ LONDON 30m, ES LONDON 30m;
- n Topstep accounts on the friend's strategy (identical trades).

**Compared with the matching PL4 plans** (Lucid 5 own + Topstep n friend; n = 1, 3, 5), 2021-01..2026-10, anti-hedge across
all accounts.

**Verdict, per n:**
- **"No-NY is better"** if net/yr ≥ PL4's net/yr **and** HOLDOUT net/yr ≥ PL4's.
- Otherwise PL4 stands.
- Also reported: cash on hand and the worst start-month dip.

```
uv run python -m scripts.plan_834_20261201 | tee docs/jx_runs/plan_834_20261201.txt
```
