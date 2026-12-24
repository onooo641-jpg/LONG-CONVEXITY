# CFDSURVIVE (24 Dec 2026): how much of OUR setting's edge survives?

Jx: verify "53% may be too harsh for us". Data, 210 settings and 3,432 splits as CFDPROOF (NQ bars 2013 - Oct 2026). The bot's setting does not change.

- **Method 1, settings like ours.** On all 14 years our setting ranks 7th by its own t value and 4th by the average t of itself and its neighbours. In every split, take each setting that ranks at least as well on the picking half (own rank <= 7 **and** neighbour rank <= 4) and measure it on the other half. Survival = average other half ÷ average picking half over all splits.
- **Method 2, regression to the middle.** In every split, slope of the other half's averages on the picking half's averages over the 210 settings = share of the *distance from the middle setting* that is real after 7 years. For 14 years the noise is half as large: slope14 = 2b / (1 + b), b the average slope. Our true average = middle + slope14 x (ours - middle). Survival = that ÷ our 14-year average. Range: leave out one year at a time.
- **Headline, fixed now: the lower of the two.** Reported next to it, not used: our setting was chosen on 2016-23, so its average on NQ 2010-15 ÷ its average on 2016-23 (with 5-95% range from 4-week blocks).
- **Then price it:** the six ready accounts (200 histories per market, engine of CFDLUCK) with winners shrunk so that the average trade keeps the headline share.
- **Reading:** "53% too harsh" is confirmed if the headline is at least 60%; not confirmed if below.
- Limits: the ranks 7 and 4 were seen before this was written; all of it is past data from one market; other kinds of strategies tried in the project are not counted.

## Result (24 Dec, repeat run identical): confirmed, 53% was too harsh
- Method 1: +0.218 -> +0.144, **66%** (1.5 settings a split). Method 2: slope 0.68 on 7 years, 0.81 on 14; true average +0.149 = 85% (80-85% leaving out a year). Headline = the lower, 66%.
- Context: 2010-15 / 2016-23 = 117%, but the range is 4% to 340%, so it says little.
- Six accounts at 66%: 129,958 (2016-23) / 144,442 (2024-26) a year; full edge 162,067 / 182,733; half 115,398 / 121,500.

**Correction (24 Dec, later):** the account totals above are too high; use CFD10K66 (107,564 / 132,701 at 66%). The 66% itself is unaffected.
