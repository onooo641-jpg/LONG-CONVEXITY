# ROLLSTART2: start-up cash by start month, all shortlisted firms (information, 2026-12-09)

**Question (Jx):** "continue with the other firms as well". This repeats ROLLSTART for every firm on the shortlist:
how much cash one account needs, how long until it pays, and how much that is per month.

**Cells.** One account each, using each firm's already-chosen strategy and risk:

| Firm | Cell | Model |
|---|---|---|
| Lucid | W $1,300 and Z $1,300 | firmfit Lucid path |
| Topstep | Session $1,300 | firmfit; API $14.50/mo |
| DayTraders $99 | Z $900 | firmfit |
| TTP | Z $1,300 and Session $1,300 | TTPREOPEN model; Daily Pause in both phases |
| Elevate X | Z $1,300 | nearmiss9 E1 |
| FTMO Pro | Session $900 | nearmiss9 F1 |

**Rule.**
- **Starts:** the same 58 monthly starts as ROLLSTART, 2021-01 to 2025-10, each run to 2026-10.
- **Fees:** CrossTrade $49/mo from day 1 everywhere except Topstep, which charges its API fee of $14.50/mo instead.
- **Session on one account:** the single stream with the best result in the last full window before the start.
  Starts before 2024 use 2016–20; starts from 2024 use 2021–23. Only past data is used.
- **First payout:** the first day the account's cash rises, because payouts are the only inflows.
- **Metrics:** hole, months to first payout, months back to zero for good, and out-of-pocket per month to the bottom.
  Each start takes the worse of on-time and 1-minute-late. The report gives median, 75%, 90% and worst, plus the
  average net by start year.
- **Run modes:** Lucid, Topstep, DayTraders and TTP run in `ff` mode; Elevate and FTMO run in `nm` mode, a separate
  process, as in ONEACCT.

**Output.** `scripts/rollstart2_20261209.py`, written to `docs/jx_runs/rollstart2_20261209.txt`. Run twice and
check the two outputs are identical.
