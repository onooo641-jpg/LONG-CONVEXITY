# PREREG CFDWF (2026-12-17): how much of the CFD book is selection optimism? (walk-forward)

Question (Jx: "test 1 2 5", concern 2): the steady book picks each account's setting from 650 candidates
(docs/PREREG_CFDBEST_20261217.md Addendum A, chosen on 2016-23). How much lower is the profit when every choice can only
use years that were already over?

Data: NQ 1-minute (same as CFDBEST), 2015-12..2026-10. Rules: official rules as in CFDBEST (`B.setup_rules()`), costs as
CFDBEST. Grid: CFDBEST's 650 cells (13 OD/ODF/ODT/ORB/GAP families x f {.075,.10,.125,.15,.20} x k {2,3,4,6,8}).

Executable replay (what is known when):
- Each program's result per calendar year Y is a fresh account bought on 1 January of Y (the same yearly scoring the steady
  choice used); 2026 runs to 2026-10-29 and is annualised as in every other window.
- Choice for year Y (made on 31 December of Y-1): for each program, the cell with the best mean of its 3 worst calendar
  years among 2016..Y-1 (tie: higher mean), i.e. the steady criterion on past years only. First test year 2019
  (3 training years). The choice uses no information from year Y or later.
- Book = $15K book weights (FundingPips x3, Funded Squad, TFW, Goat). Year value = sum of the programs' $/yr.

Reported, per test year 2019-2026 and as averages for 2019-23 and 2024-26:
1. WF: the walk-forward book.
2. FIXED: the current steady choice (picked on 2016-23; in-sample for 2019-23, out-of-sample for 2024-26).
3. NO SKILL: per program the median cell of the grid that year (what a random pick earns).
Haircut = 1 - WF / FIXED (2019-26 and 2024-26).

Interpretation fixed now: this is a measurement, not a pass test. The WF figure becomes the planning figure for the CFD
book (before CFD-price and payout risks). If WF 2024-26 is below 50% of FIXED 2024-26 (161,503), the note says the
selection optimism is large and the book should be planned on WF. Not repeated if it is only recorded (it is a
measurement, re-run once if adopted as the planning figure).

Command: `uv run python -u -m scripts.cfdwf_20261217` -> docs/jx_runs/cfdwf_20261217.txt

## Addendum A (2026-12-17, before running): same walk-forward on the confirmed rules
After the rules check (FundingPips Master effectively 1:5, TFW out), re-run the identical walk-forward with
`RULES=confirmed`: FundingPips leverage 5 in every year, book = FundingPips x3 + Funded Squad + Goat. Same choice rule,
years, scoring and outputs. Measurement only.
