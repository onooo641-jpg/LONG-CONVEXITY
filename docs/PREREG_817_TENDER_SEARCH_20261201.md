# PREREG #817 (2026-12-01): configuration search on odd-lot tender offers (#804), with time splits

**Why.** #804 is the most structural near-miss: the issuer pays the premium, and odd-lot priority shuts out large players. Over
114 deals 2015–26 it made +$258/deal (t 3.70), positive in 11 of 12 years. It failed the ROI condition only because of very
expensive stocks (WTM). This is the second near-miss search under the #816 safeguards. #804's single registered setting was seen
on all years. The other 26 settings are new.

**Settings (27, fixed now):**
- **Entry delay** E ∈ {1, 3, 5} trading days after the filing.
- **Minimum room to the maximum offer price** P ∈ {0%, 2%, 5%}: skip if (max offer − entry) ÷ entry < P.
- **Per-deal capital cap** C ∈ {$2,000, $5,000, none}: skip if 99 shares cost more than C.

**Everything else as #804:**
- same parsers and data (`nf58_tender_*`);
- 99 shares, $2 commissions, **$50 tender fee**;
- exit at the final price;
- holding = entry to 5 days after the results.

**Decision-time table:** the filing, offer terms, entry close, room and cap are all known at entry. The final price is the
outcome.

**Time splits by filing date:** SEARCH 2015–2020, VALIDATE 2021–2023, HOLDOUT 2024-01..2026-10 (one look).

**Selection (fixed now):**
1. **Search:** among settings with ≥ 30 search deals, pick the highest t of P&L per deal.
   - **Bar:** t ≥ 2.5 (27 settings).
   - **Plateau:** the median t of the neighbours (one step in E, P or C) must be ≥ 1.5.
2. **Validate:** mean > 0 and t ≥ 1.5.
3. **Holdout:** mean > 0.

**PASS needs all of:**
- steps 1–3;
- on VALIDATE + HOLDOUT together: ≥ $1,000/yr;
- profit ÷ peak capital ≥ 50%/yr;
- top deal < 30% of profit.

**If step 1 fails:** FAIL, and no second grid.

```
uv run python -m scripts.search_817_20261201 | tee docs/jx_runs/search_817_20261201.txt
```

## Result (2026-12-01, `docs/jx_runs/search_817_20261201.txt`, re-run identical): FAIL (ROI and concentration); the edge is consistent
- **Chosen on search:** E1, P0%, no cap (the #804 setting). 61 deals, +$253/deal, t 3.05. Neighbour median t 2.71.
- **Validate 2021–23:** 38 deals, +$285, t 1.90 → passes step 2.
- **Holdout 2024–26 (one look):** 14 deals, +$231 → passes step 3.
- **2021–26:** $2,409/yr. But ROI is 2%/yr on peak capital (WTM at $1,350 × 99), and the top deal is 35% of profit
  → **FAIL** on the registered PASS conditions.
- **Reading:**
  - Positive in all three periods: a durable, issuer-paid edge of about $2.4K/yr.
  - The capped settings (C $5,000) fix capital use but had lower search t (2.2–2.4), so the rule did not choose them.
  - The capped version is being tested forward (#804b, live since 2026-12-01).
  - The holdout was not re-examined for any other setting.
