# PREREG BUDGETZ (2026-12-08): start-up cash for Z on LucidFlex 50K

**Question (Jx).** For 5 LucidFlex 50K accounts on Z (the friend's strategy), how much cash covers more than half of
the start months until the first payout?

**Book.** Z at $1,300 as in the comparison:
- `C875._book` (AUDITW model), certain-only fill bar, strict fills;
- on time, and 1 minute late (`late=True`);
- Lucid micro costs, $1,200 per-trade cap.

**Method:** the BUDGETW / own-stream start-up cash method, unchanged.
- One start per month, 2016-01..2025-10. 2024–25 starts are also reported (Jx's headline regime).
- For each start: the deepest cumulative cash from that start (fees, resets, commission; payouts count once they
  arrive). One account, and the 5-account plan (5 copies, `L.plan` logic from that start).
- "With CrossTrade" adds $49/mo per account up to that point. The NinjaScript route has no CrossTrade.
- Reported: cash covering 50 / 55 / 75 / 90% of starts, worst start, median days to first payout, net after 12 months.

**Decisions and timing:** none. This is a cash planning figure, with no pass or fail.

Command: `uv run python -m scripts.budget_z_20261208 | tee docs/jx_runs/budget_z_20261208.txt`. Re-run once and
confirm identical output.

## Addendum A (2026-12-08): CrossTrade is per user, not per account (correction)
CrossTrade Pro is $49/month per user (AUDITW C4; #860 correction), so 5 accounts pay $49/month in total, not $245.
"With CrossTrade" now adds $49/month once from the first start. The "no CrossTrade" figures are unchanged. Re-run once,
identical.
