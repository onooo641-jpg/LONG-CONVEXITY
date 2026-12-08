# PREREG STAGGERZ (2026-12-08): start Z with 1–2 LucidFlex 50K accounts, add the rest at the first payout

**Question (Jx).** Raise the share of start months covered while keeping start-up cash low.
**Why:** lower risk did not help (LEVERSZ: keep $1,300). The remaining lever is not buying all 5 at once.

**Book:** Z, $1,300, certain-only fill bar, entries 1 minute late, Lucid micro costs, $1,200 cap (as BUDGETZ).

**Plans, from each of the 118 monthly starts s0 (2016-01..2025-10):**
- **A:** 5 accounts at s0 (the BUDGETZ plan).
- **B:** 1 account at s0. The other 4 start on the first month start after account 1's first payout.
- **C:** 2 accounts at s0. The other 3 start the same way.

**When each input is known:** the add-on date depends only on the first payout of the accounts already running.
That payout is known on its date, so the replay is executable. All accounts trade the same book. A group's rows are
therefore `plan_from([t], start) × k`. If there is no payout by 2026-10, nothing is added.

**CrossTrade:** $49 per active account per month, added as monthly cost rows from each account's start to the end of
data. "No CrossTrade" omits them.

**Measures per plan, with and without CrossTrade:**
- Deepest cumulative cash; share of starts covered by $1,000 / $1,500 / $2,000 / $3,000 / $5,000.
- Cash covering 50% and 75% of starts.
- Median net after 12 and 24 months.
- Accounts running at month 12 (median).

All starts are reported, plus the 2024–25 starts.

**Decision (fixed now):** information for Jx. Plan B or C is called the "better start" if both hold:
- its 75% cash need (with CrossTrade) is at most half of plan A's;
- its median 24-month net is at least 70% of plan A's.

Command: `uv run python -m scripts.stagger_z_20261208 | tee docs/jx_runs/stagger_z_20261208.txt`. Re-run once and
confirm identical output.

## Addendum A (2026-12-08): CrossTrade is per user, not per account (correction)
CrossTrade Pro is $49/month per user (AUDITW C4; #860 correction), so 5 accounts pay $49/month in total, not $245.
"With CrossTrade" now adds $49/month once from the first start. The "no CrossTrade" figures are unchanged. Re-run once,
identical.
