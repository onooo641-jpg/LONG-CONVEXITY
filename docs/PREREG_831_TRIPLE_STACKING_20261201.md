# PREREG #831 (2026-12-01): three session streams per Lucid account (registered before running)

**Why.** #830 doubled the trades per account and income rose from $15.0K to $24.7K a year, as #826's frequency effect
predicts. Does a third stream per account add more, or do the per-day rules (40% largest day, $1,200 daily cap) start to bite?

**Fixed design.** Every account trades one ASIA, one LONDON and one NY stream, so no two are ever open at once:

| Account | Streams |
|---|---|
| T1 | NQ ASIA + NQ LONDON + NQ NY |
| T2 | NQ ASIA + NQ LONDON + ES NY |
| T3 | NQ ASIA + ES LONDON + NQ NY |
| T4 | NQ ASIA + ES LONDON + ES NY |
| T5 | NQ ASIA + NQ LONDON + NQ NY |

NQ ASIA is the only ASIA stream, so it is on all 5 accounts (correlated by design; that is part of the test).

- Same streams, anti-hedge filter, per-day merge and LucidFlex 40% model as #830.

**PASS (#831), 2021–26** — all of:
1. net/yr ≥ 1.15 × #830's $24,723;
2. HOLDOUT net/yr > #830's $25,855;
3. cash on hand ≤ $10,000;
4. with entries 1 minute late, net/yr > #830's late figure ($13,670).

```
uv run python -m scripts.stacking_831_20261201 | tee docs/jx_runs/stacking_831_20261201.txt
```

## CORRECTION addendum (2026-12-01): see #830's correction addendum
- The first #831 run printed PASS ($40,709/yr), but on the day-merge that overstates multi-trade days. It is withdrawn.
- #831 is re-run with "stop for the day after the first losing trade" and judged against the corrected #830. The same four
  checks apply, with #830's corrected figures in place of $24,723 / $25,855 / $13,670.

## Corrected result (2026-12-01): #831 FAIL (`docs/jx_runs/stacking_831_corrected_20261201.txt`)
- $5,819/yr; cash on hand $13,682; holdout $2,299/yr; 1 minute late −$1,247/yr. Every check fails.
- The first figure ($40.7K/yr) was the same day-merge artifact and is withdrawn.
