# PREREG CFDMORE (2026-12-17): exits that make the trend days count more, and spreading accounts across markets

Question (Jx: "research further and find"): the CFD book lives on a few trend days a year. (A) Do exit rules
(break-even stop, trailing stop, midday time stop, adding a second unit to a winner) raise profit? (B) Does putting
some of the 6 accounts on S&P 500 (ES) or Dow (YM) CFDs instead of Nasdaq (NQ) raise profit or smooth the lean years?

Base: confirmed-rules book FundingPips 1-Step Flex x3 (1:5), Funded Squad x2, Goat x1; current settings
(docs/jx_runs/cfdbest_steady_choice.txt); official rules, CFDBEST cost, news rule. Data: Databento 1-min NQ, ES, YM
2015-2026 (licensed, not committed). Base book $129,105/yr 2024-26, cash $14,359.

## A. Exits (each program's current entry setting unchanged)
Variants (S = stop distance, all levels from bars already closed; on a bar touching both, the stop counts first):
BASE; BE(x): stop to entry once price has been +x*S (x 1, 2, 3); TR(x, y): once +x*S, stop trails y*S behind the best
price so far (x 2, 3; y 1, 2); TIME(m, z): at m minutes NY (12:00, 13:00) exit at the bar close if the trade is not
>= z*S in profit (z 0, 0.5; only 12:00 with 0.5); PY(x): at +x*S add a second unit (as much as the leverage cap
allows, up to the first unit's size) and move the stop of both to the entry price (x 1, 2, 3).
Decisions: per program, choose the variant by the best mean of the 3 worst calendar years (fresh account each year).
(i) walk-forward 2019-26 (choice from years before Y only) vs BASE; (ii) fixed choice on 2016-23, continuous windows.
BETTER only if (i) walk-forward 2019-26 average >= 1.10 x BASE and (ii) fixed 2024-26 >= 1.10 x BASE 2024-26 with cash
<= $15,000.

## B. Markets
For ES and YM, each program's setting is chosen by the CFDBEST steady rule (650 cells, 3 worst years 2016-23) on that
market; NQ keeps the current settings. Each account gets one market (FundingPips 3 accounts, Funded Squad 2, Goat 1:
180 assignments). Never-opposite rule across all 6 accounts (the indices are correlated; firms ban hedging between
accounts): trades are taken in entry-time order; a trade is skipped if another account holds an opposite position at
its entry minute (known at that moment). The all-NQ assignment is scored with the same rule.
Decisions: assignment chosen by the best mean of the 3 worst years 2016-23 of the book; walk-forward 2019-26 the same
way. BETTER only if walk-forward 2019-26 average >= 1.10 x the all-NQ walk-forward (same rule) and the fixed
assignment's 2024-26 >= 1.10 x all-NQ 2024-26 with cash <= $15,000. Reported also: book by calendar year (lean years).

Re-run once whatever passes. Command: `VMODE=A|B uv run python -u -m scripts.cfdmore_20261217`
-> docs/jx_runs/cfdmore_A_20261217.txt, cfdmore_B_20261217.txt
