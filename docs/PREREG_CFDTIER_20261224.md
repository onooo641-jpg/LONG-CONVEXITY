# CFDTIER (24 Dec 2026): FundingPips' real funded leverage for our lot size

Jx: at least 10% more profit, no more capital, no slower payout.

**Fact, not a fitted number.** Two official FundingPips pages (saved cfd63, edited 15 Dec 2026; cfd76):
- NDX100 contract size is 20 ($20 a point per lot).
- Funded index leverage is tiered by lots and cumulative: 0-0.05 lots 1:50, 0.05-0.10 1:30, 0.10-0.15 1:25, 0.15-0.25 1:20, 0.25-0.50 1:10, above 0.50 1:5.

The model and the bot (`InpMaxLev=5.0`) use a flat 5x. That was written for the $100K account on the belief that "our positions are many lots". A $10K account at 0.9% risk trades about 0.13 lots, which is in the high tiers.

**Rule tested.** Funded size = 0.9% risk at the stop (unchanged), capped where the tiered margin reaches two-thirds of the account size (their policy warns against "full margin"). Lots are turned into dollars at the last NQ price in the data. Challenge unchanged (1.5%, 20x). Second arm 0.8%, used only if 0.9% fails a check.
Known in time: price, stop width and account size, all before the entry.

- **Accounts:** 5K and 10K with the 2% limit ($52, $77); 25K, 50K, 100K with the 3% limit ($255, $353, $666). Both arms round lots down to 0.01 (step not confirmed; $0.20 a point).
- **Data and costs:** as CFDLAST: 66% of the edge, stop slips seen on ticks, 1 point worse fills, news rule on, 0.985 FX. Shuffle seeds 1, 5, 6; 2016-23 and 2024-26.
- **PASS for the $10K if in both markets:** profit a year at least 10% higher than today's 5x; median days to payout not longer; fees to a payout in 95% not higher; share paid within $750 not lower; typical out-of-pocket not higher; and also higher profit at the full edge.
- **Two stresses, which must not turn the gain into a loss (new arm at least equal to today's under the same stress, average of both markets):** (a) the 1% strike rule applied to our Bi-Weekly accounts as well (split 80% -> 40% -> 20% -> closed; written only for On Demand, unclear for Bi-Weekly); (b) 1% of stops lose 2.5 times the stop.
- Other sizes are adopted one by one on the same rule.
- Still open after a pass: the lot step and the tier margin in the live terminal (visible in the trial / first funded account). If the broker allows less, the bot's own margin check trades smaller, so today's figures are the floor.

## Result of the first run (seeds 1, 5, 6): FAIL on the strict rule
$10K, 66% edge, 2016-23 / 2024-26. Today 5x: $1,930 / $1,783. Tiers at 0.9%: +41% / +52%, but only -1% / +15% if strikes apply. Tiers at 0.8%: +22% / +33%; strikes +39% / +51%; bad stops +26% / +58%. The 0.8% arm fails two checks in 2016-23 only: fees to a payout in 95% $539 -> $616, paid within $750 98.5% -> 98.2%. $25K and $50K fail the same kind of check; $100K gains under 10%.

## Addendum B (written after seeing the above, before running): bigger only after the first payout
A hand-picked follow-up, so it is judged on **fresh shuffles only (seeds 7, 8, 9, 10)**.
- **Rule:** every funded trade before the first payout ever received uses today's setting (0.9%, 5x). Every funded trade entered after that payout uses 0.8% with the tiered cap. The switch is known at the time: the payout has arrived.
- Up to the first payout the account is identical trade by trade, so days, fees before it and its size cannot change (the script asserts this).
- **PASS per size (5K, 10K, 25K, 50K), both markets:** profit a year at least 10% higher at the 66% edge and higher at the full edge; typical out-of-pocket not higher; typical first year not lower; share in the red after year one not higher; both stresses (average of the two markets) at least today's.
- Shown for context, no verdict: 0.8% from the first funded day.

## Result of Addendum B (seeds 7-10): PASS at 10K, 25K, 50K; FAIL at 5K
Profit a year 2016-23 / 2024-26 at the 66% edge: 10K +21% / +29%, 25K +18% / +27%, 50K +13% / +22%. All other checks hold. The 5K fails on days (one day) and on the share in the red (0.1 point); it keeps today's setting.

## Addendum C (before running): with the bot's pause switched on
The live funded files pause at +5% (10K) or +3% (25K, 50K) until the payout; Addendum B had no pause in either arm. Fresh seeds 11, 12, 13, 14, 66% edge, three arms: today's size with the pause (the real present setup), bigger after payout 1 with the pause kept, bigger after payout 1 with the pause only until payout 1.
**The gain stands per size if the better of the two new arms (chosen on 2016-23, the same choice for all sizes) earns at least 10% more than today's setup in both markets, with days, 95% fees, paid within $750 and typical out-of-pocket no worse.** That arm's pause value goes into the settings file.

## Result of Addendum C (seeds 11-14, repeated identically): PASS at 10K and 25K
Chosen on 2016-23: bigger after payout 1 with the pause kept. 10K $2,062 -> $2,424 (+18%) / $1,874 -> $2,505 (+34%); 25K +13% / +24%; 50K +8% / +21%, FAIL on the 10% bar. Days, fees and out-of-pocket the same or better everywhere.
**Adopted for 10K and 25K** (`*_funded_after_first_payout.set`). 5K, 50K and 100K keep their setting.
The engine is a trade-by-trade replay: the size of a trade depends only on whether a payout has already arrived. Not verified live: the lot step and the margin the terminal charges.
