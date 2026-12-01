# PREREG #844 (2026-12-01): when to ask Lucid for a payout (own streams, after #843)

**Why.**
- #843: Lucid moves every paid account live after any account's 5th payout, and closes all sim accounts.
- Each LucidFlex payout is 50% of profit, up to $2,000 (Lucid page 12945796); there are 5 per account.
- Asking as soon as $500 is available (the model so far) spends the 5 payouts on small amounts and brings the event sooner.
- Asking only once a larger amount is available gets more out per payout, but leaves profit exposed for longer.
- This is a payout-timing choice Jx makes by hand; the strategy is unchanged.

**Rule.**
- #843's simulator, variant A (move live), #842 scaling plan, #829's five streams, no reserves.
- The only change: Jx asks for a payout only when the allowed amount is at least X.
- Modelled as `payout_min = X` on the funded rules (recycle skips a payout below it). Live accounts unchanged.
- X ∈ {$500 (current), $1,000, $1,500, $2,000}.
- **Knowable at decision:** the payout amount allowed today depends only on the balance so far.

**Selection and judging.**
- X is chosen on SEARCH (2016-01..2020-12, touch fills) by $/yr.
- **PASS** if, against X = $500, the chosen X ≠ $500 and:
  1. VALIDATE (2021–23) $/yr is higher;
  2. HOLDOUT (2024–26.10) $/yr is higher;
  3. JUDGED (2021–26) $/yr ≥ 1.05 × X = $500;
  4. cash on hand ≤ $10,000.
- Through fills are reported as a check (not judged).

```
uv run python -m scripts.payout_threshold_844_20261201 | tee docs/jx_runs/payout_threshold_844_20261201.txt
```
