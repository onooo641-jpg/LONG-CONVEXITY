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
