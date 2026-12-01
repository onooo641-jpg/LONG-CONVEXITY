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

## Result (2026-12-01; `docs/jx_runs/plan_834_20261201.txt`)
| Topstep accounts (friend) | PL4: Lucid 5 own | No-NY: Lucid 3 own | Verdict |
|---|---|---|---|
| 1 | $17,653/yr, holdout $18,775, worst dip −$3,440 | $12,500, $11,436, −$4,214 | PL4 stands |
| 3 | $22,020, $26,766, −$4,596 | $24,797, $26,070, −$9,918 | PL4 stands (holdout) |
| 5 | $26,386, $34,757, −$6,866 | **$37,094, $40,704, −$15,622** | **No-NY is better** (but worst dip −$15.6K) |

- **Reading:**
  - With 1–3 Topstep accounts, keep all 5 own Lucid streams.
  - With 5 Topstep accounts, the friend's trades matter more than the own NY streams. Dropping those streams gains $10.7K/yr,
    but the worst start dip grows to −$15.6K, because 5 identical Topstep accounts fail together.
  - Which to choose is Jx's cash decision, and it is only open if Topstep allows the friend's strategy (support question 1).
