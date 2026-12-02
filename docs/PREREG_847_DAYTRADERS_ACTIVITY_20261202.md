# PREREG #847 (2026-12-02): DayTraders' minimum activity rule, applied to #836 and #841

**Found (DayTraders help, crawled 2026-12-01, `data/public/help_crawl.json.gz`):**
- Minimum Activity Policy (17704072): "a minimum number of trading days that meet the minimum daily profit … in every
  rolling 30-day window". Lifetime (one-time) billing needs **4** such days; Monthly billing needs **1**. Missing it closes
  the account ("Inactive"; no reactivation). The window starts at purchase.
- Minimum daily profit on a 50K: $200 (EOD and S2F; 17704097).
- Billing (17704104): evaluations and S2F can be Monthly (rebill the price every 30 days) or Lifetime. Pro accounts: Monthly
  (rebill the $5 activation every 30 days) or Lifetime.

**Not in #836 / #841's model.** Added as `XFARules.activity_*` (tested; off by default).
- Check at each trade: a closure between trades is caught at the next trade, since the count can only fall in between.

**Judged setups (chosen before the run, by cost):**
- **DayTraders EOD 50K (#836):**
  - Lifetime evaluation (4 days / 30);
  - Monthly Pro account (1 day / 30), +$5 every 30 days;
  - prices $99 (the #836 pass price) and $149;
  - real-time reading, as #836.
- **DayTraders S2F 50K (#841):** Lifetime (4 days / 30) throughout (Monthly would rebill $199 every 30 days); prices $199
  and $342.
- Everything else as the original scripts (#829 streams, 5 accounts, risk scaling).

**Re-judged on the original bars:**
- #836: ≥ $8,000/yr, holdout > 0, cash ≤ $10,000, VALIDATE coin-flip median > 0 (200 runs, seed 1), at $99.
- #841: ≥ $5,000/yr, holdout ≥ $3,000/yr, cash ≤ $5,000, at $199.

A figure more than 5% below its old value supersedes it. The friend's strategy on 1 EOD account is reported for
information.

```
uv run python -m scripts.dt_activity_847_20261202 | tee docs/jx_runs/dt_activity_847_20261202.txt
```
