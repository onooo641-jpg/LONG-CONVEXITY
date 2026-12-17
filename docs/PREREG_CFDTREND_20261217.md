# PREREG CFDTREND (2026-12-17): can we tell trend days in advance?

Question (Jx: "based on the trend days could we find an even better strategy?"): the CFD book earns on the few days when
the morning move runs to the close. Do day filters known at entry time (skip likely chop days, or fade in choppy
regimes) raise the book's profit?

Base: confirmed-rules book (FundingPips 1-Step Flex x3 at 1:5, Funded Squad x2, Goat x1), each program's current
setting (docs/jx_runs/cfdbest_steady_choice.txt) unchanged. NQ 1-min, official rules, CFDBEST costs.

Filters (per program; inputs and when known):
- NONE.
- TS(N, q): trade only if the share of trend days among the previous N trading days (N 20, 60) is >= q (0.30, 0.35,
  0.40). Trend day = |15:55 close - 09:30 open| > 60% of the 09:30-15:55 range. Known: previous days only.
- VOL(v): trade only if median RTH range of the previous 20 days / previous 250 days >= v (0.8, 0.9, 1.0, 1.1). Previous days.
- DRV(d): trade only if |signal-bar close - 09:30 open| >= d x median 20-day range (d 0.05, 0.10, 0.15, 0.20, 0.30).
  Known at the signal bar (entry is at its close).
- GAPHI(g) / GAPLO(g): trade only if |09:30 open - previous 15:55 close| >= g (0.10, 0.25, 0.50) / <= g (0.25, 0.50)
  x median range. Known at 09:30.
- SW(N, q): as TS, but on days below q take the opposite direction (fade) instead of skipping.

Scoring: each program's $/yr per calendar year 2016-2026 with a fresh account each year (as CFDWF); book year =
sum of weight x program $/yr.
Decisions:
1. Walk-forward: for each test year Y in 2019..2026, each program picks its filter by the best mean of its 3 worst years
   among 2016..Y-1 (tie: higher mean), using only years before Y. Compared with the same walk-forward where NONE is the
   only option (= current settings, no filter).
2. Fixed pick on 2016-23 (same rule), reported on the continuous windows 16-20 / 21-23 / 24-26 with cash.
Verdict: BETTER only if BOTH (a) walk-forward book 2019-26 average >= 1.10 x the no-filter walk-forward, and
(b) the fixed pick's 2024-26 continuous $/yr >= 1.10 x 129,105 with cash 2024-26 <= $15,000. Otherwise no change.
Re-run once if BETTER.

Command: `uv run python -u -m scripts.cfdtrend_20261217` -> docs/jx_runs/cfdtrend_20261217.txt
