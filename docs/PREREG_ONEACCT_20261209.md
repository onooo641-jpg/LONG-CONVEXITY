# ONEACCT: one account per firm (information, 2026-12-09)

**Question (Jx):** what does each shortlisted firm make, and how much cash does it need, on just one account?

**Cells.** No new pass or fail; each firm keeps its already-chosen strategy and risk.

| Firm | Cell |
|---|---|
| Lucid | W $1,300 |
| Topstep | Session $1,300 |
| DayTraders $99 | Z $900 |
| FTMO Pro | Session $900 |
| Elevate X | Z $1,300 |
| TTP | Z $1,300, and Session $1,300; both from the TTPREOPEN 1-account table, already run |

**Rule.**
- Each firm is priced on one account with the same model as its source script:
  - Lucid, Topstep and DayTraders use `firmfit_20261208.price`;
  - Elevate and FTMO use `nearmiss9_20261209.price`.
- Session on one account means the single stream with the best 2021–23 result, which is knowable at the start of
  2024.
- Each figure takes the worse of on-time and 1-minute-late entry.
- $/yr covers 2021–23 and 2024–26. Cash is the maximum over those two windows, fees included.
- ROI is 2024–26 $/yr divided by cash.
- Every input is known at the decision time, as in the source tests.

**Output.** `scripts/oneacct_20261209.py`, written to `docs/jx_runs/oneacct_20261209.txt`. Run twice and check the
two outputs are identical.

## Result (`docs/jx_runs/oneacct_20261209.txt`)

| Firm | Cell | 2021–23 | 2024–26 | Cash | ROI |
|---|---|---|---|---|---|
| Lucid | W $1,300 | $6,280 | $4,339 | $1,442 | 301% |
| FTMO Pro | Session $900 | $3,973 | $4,553 | $2,399 | 190% |
| Topstep | Session $1,300 | $4,847 | $3,846 | $2,960 | 130% |
| TTP | Session $1,300 (from TTPREOPEN) | $3,218 | $2,786 | $3,423 | 81% |
| TTP | Z $1,300 (from TTPREOPEN) | $1,875 | $3,291 | $5,135 | 64% |
| Elevate X | Z $1,300 | $2,068 | $3,877 | $7,551 | 51% |
| DayTraders $99 | Z $900 | $368 | $1,073 | $6,957 | 15% |

These are information only; each firm's pass or fail is unchanged.
