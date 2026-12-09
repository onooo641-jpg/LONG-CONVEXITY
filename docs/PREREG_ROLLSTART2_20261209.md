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

## Result (`docs/jx_runs/rollstart2_20261209.txt`)

One account each, across 58 monthly starts.

| Firm / cell | Hole: median | Hole: worst | First payout: median (mo) | First payout: worst (mo) | Out-of-pocket per month: median | Mean net to 2026-10, 2024 starts | Mean net to 2026-10, 2025 starts |
|---|---|---|---|---|---|---|---|
| Lucid W $1,300 | $668 | $2,018 | 3.1 | 11.8 | $177 | $11,198 | $3,632 |
| Lucid Z $1,300 | $1,148 | $2,697 | 4.1 | 12.5 | $207 | $17,172 | $10,830 |
| TTP Z $1,300 | $2,534 | $5,135 | 8.2 | 17.0 | $200 | $10,574 | $9,712 |
| Elevate X Z $1,300 | $2,466 | $7,551 | 6.9 | 27.5 | $286 | $12,703 | $10,175 |
| FTMO Pro Session $900 | $1,671 | $4,795 | 3.7 | 18.9 | $231 | $10,091 | $851 |
| Topstep Session $1,300 | $1,585 | $4,853 | 5.0 | 15.2 | $309 | $9,192 | **−$1,830** |
| DayTraders Z $900 | $3,579 | $8,358 | 12.0 | 28.6 | $262 | $3,682 | $1,983 |
| TTP Session $1,300 | $4,205 | $8,098 | 12.4 | 31.9 | $194 | $5,610 | −$3,667 |

**Below zero at 2026-10:**
- Topstep: 9 of 58 starts below zero; 2 never paid.
- TTP Session: 47 of 58 below zero; 9 never paid.
- FTMO Pro: 3 of 58 below zero.

**Reading.**
- **Since 2025, Z holds up and the Session streams and W fade.** 2025 starts had about 1–1.8 years to run. In that
  time Lucid Z made about $10.8K against W's $3.6K, TTP Z $9.7K and Elevate Z $10.2K, while Topstep Session lost
  money.
- This is information only. No verdict changes, and the choice of strategy is not re-made on this data.
