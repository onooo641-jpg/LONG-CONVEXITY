# PREREG #848 (2026-12-02): inactivity limits at Lucid (30 days) and TTP (21 days)

**Found:**
- Lucid's Active Status Policy (11404632): an account not traded "resulting in at least a net profit or loss of $1 within
  30 calendar days" is "deemed abandoned and will be permanently deleted".
- TTP Futures Prime (836071): "Inactivity (21 days) … Hard — Breach".
- #829's streams since 2021 (`docs/jx_runs/gaps_829_20261202.txt`):
  - ES LONDON has 5 gaps over 30 days and 9 over 21;
  - NQ ASIA has 5 over 21 (longest 29);
  - the others stay under 21.

**Rule modelled:** `XFARules.activity_*` with `activity_day_min = -1e9` (any trade counts), 1 trade per rolling window, in
both phases.
- Lucid: 30 days, #843 move-live model with the #842 ladder.
- TTP: 21 days, #837 addendum B rules.
- 5 accounts, touch fills, JUDGED and HOLDOUT. Information, no pass/fail.
- With a keep-alive trade (one micro contract placed by hand when an account nears the limit) the original figures apply;
  this shows the cost of forgetting.

```
uv run python -m scripts.inactivity_848_20261202 | tee docs/jx_runs/inactivity_848_20261202.txt
```
