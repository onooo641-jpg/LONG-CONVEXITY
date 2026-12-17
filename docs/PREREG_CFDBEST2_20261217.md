# PREREG CFDBEST2 (2026-12-17): best CFD book under the confirmed rules

Question (Jx: "can we find a better config or setup based on these?"): with the rules read on the firms' own pages
(FundingPips Master effectively 1:5; TFW out; Finotive allowed: its 7.18 bans hedging between accounts and copying
between different users, not same-direction trading by one trader), which settings and which mix of accounts give the
best book, and is it better than the current confirmed-rules book ($98,379/yr 2024-26, cash $8,527)?

Data/costs/rules: as CFDBEST (NQ 1-min, official rules via `B.setup_rules()`, same cost), FundingPips leverage 5.
Programs: FundingPips 1-Step Flex, Funded Squad 1-Step Lite, Goat Premium 2-Step, Finotive 2-Phase Pro.

Decisions and when their inputs are known (all chosen on 2016-23 only):
- A. Setting per program: CFDBEST grid (650 cells), best mean of the 3 worst calendar years 2016-23 (tie: higher mean).
  Only FundingPips can change (its leverage changed); the others are re-derived by the same code as a check.
- B. Mix: counts FundingPips 0-3, Funded Squad 0-3, Goat 0-1, Finotive 0-2 (at least one account). Feasible if the
  book's start-up cash (worst cash need, `book_line`) is <= $15,000 in each of 2016-20 and 2021-23. Choose the mix with
  the best mean of the 3 worst calendar years 2016-23 of book $/yr (fresh accounts each year; tie: higher 2016-23 mean).
  Assumption flagged: firms allow up to these account counts (FundingPips x3 already in plan; Funded Squad "up to $800K").

Reported: chosen settings and mix; book $/yr 16-20 / 21-23 / 24-26 (continuous windows) and cash; calendar years
2016-26; same for the current confirmed book (FP x3 + FS + Goat, current settings).
Verdict: BETTER if the chosen book's 2024-26 $/yr >= 1.10 x the current confirmed book on the same code and its
cash 2024-26 <= $15,000; otherwise the current book stays. 2024-26 is out-of-sample for every choice. Not run beside Z.
Re-run once if BETTER.

Command: `uv run python -u -m scripts.cfdbest2_20261217` -> docs/jx_runs/cfdbest2_20261217.txt
