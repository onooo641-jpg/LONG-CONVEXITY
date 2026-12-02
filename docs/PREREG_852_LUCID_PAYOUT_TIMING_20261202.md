# PREREG #852 (2026-12-02): ask for Lucid payouts as soon as eligible, or after the drawdown locks?

**Why.**
- Lucid (12945815): "Once you request a payout from LucidFlex, your MLL automatically adjusts to the Locked MLL Balance"
  ($50,100 on a 50K).
- Requesting early takes money out sooner but leaves only a thin cushion above the floor. Waiting until profit passes
  $2,100 (when the trail locks by itself) keeps the account alive longer.
- The model always waited (LOCK_FIRST). This is Jx's choice when to press the payout button; the strategy is unchanged.

**Rule.**
- #829's book, 5 accounts, #843 move-live model (#842 ladder), Lucid's real micro commission (#850 A).
- Sim funded accounts use LOCK_FIRST or IMMEDIATE (request as soon as eligible: 5 days of $150+, ≥ $500 allowed).
- Live accounts are unchanged.

**Selection and judging (as #844).**
- The policy is chosen on SEARCH (2016–20, touch).
- **PASS** if IMMEDIATE is chosen and, against LOCK_FIRST:
  1. VALIDATE is higher;
  2. HOLDOUT is higher;
  3. JUDGED ≥ 1.05 ×;
  4. cash ≤ $10,000.
- Otherwise LOCK_FIRST stays. Through fills are reported as a check.
- The LOCK_FIRST rows must reproduce #850 A ($13,926 touch JUDGED); that verifies the policy switch changes nothing else.

```
uv run python -m scripts.payout_timing_852_20261202 | tee docs/jx_runs/payout_timing_852_20261202.txt
```
