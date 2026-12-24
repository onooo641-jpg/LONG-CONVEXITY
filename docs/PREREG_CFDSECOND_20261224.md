# CFDSECOND (24 Dec 2026): what to buy second

Base: the best plan so far (FundingPips first; the bot's 3% pause on FundingPips up to 50K in every cycle, as in the settings files; one Lucid Flex 50K with Z after the first payout; then FXIFY 50K, Finotive 1-Phase 100K, Blueberry Flex 100K, one more account per payout, reserve 2x open fees; full sizes above $10K cash). List prices, +1 point.
Why: account two is FXIFY 50K ($350 all in, about $6K/yr). A second FundingPips 50K costs $353 and makes about $14K/yr. All earlier small-start tests allowed one account per firm. FundingPips (official pages, read 17-19 Dec): copying between own accounts allowed, $400K in total.
Earlier result to respect: copies from the start of a big plan were not adopted because one firm would then have to pay a lot (CFDBIG C, E).

## Part A: second account
Orders after the first payout: **base** FP, FXIFY, Fin, Flex; **F2** FP, FP, FXIFY, Fin, Flex; **F3** FP x3, FXIFY, Fin, Flex; **F2late** FP, FXIFY, FP, Fin, Flex; **F2only** FP, FP, Fin, Flex (no FXIFY).
Known at each purchase: cash, open accounts, payouts received.
**Choice** (one order for all starts), 2016-23, mean of seeds 1 and 2: highest average first-year profit over the starts $1,000 / 1,500 / 3,000 / 5,000 among orders whose big loss, averaged over those starts, is at most 1 point above base.
**Adopted** if on 2024-26 (seeds 1 and 2) the average first-year gain over base is above 2 error margins in the average of those starts, big loss (same average) is not higher, and it still gains if FundingPips never pays more than **$25,000** in total (payouts beyond are lost in both plans).

## Part B: Venus 100K ($450) right after the first payout (information for Jx)
Two worlds: Venus pays as promised; Venus refuses the first payout (then never bought again). Result: gain, loss and the break-even chance that it pays = loss / (gain + loss), on average first-year and two-year profit.

## Results of the first run (24 Dec)
**Part A: FAIL.** The rule chose F3 (2016-23 average first year +12.7K, big loss 18.1% against 18.6%). On 2024-26 it gains +16.4K and big loss falls 9.8 -> 8.4%, but if FundingPips stops paying at $25,000 it loses 0.7K and 2.1K. F2 is about even in that world (+0.6K, +0.2K; two years -0.9K, -2.2K).
**Part B:** Venus right after the first payout pays off if the chance that it really pays is above about 12-24% (first year, all starts and both periods).

## Addendum F2 (written after the results above, so F2 is a hand-picked idea; before running it)
Fresh shuffles (seeds 3 and 4), orders base and F2, FundingPips paying at most 10K / 25K / 50K / 100K / everything, both pools. F2 becomes an **option for Jx** (not the default plan) if the average first year (starts $1,000 to $5,000) is
not lower than base minus one error margin at 25K, higher by more than two at 50K, and big loss (same average) is not higher, on both pools. Otherwise it is dropped.

**Addendum F2 result: PASSES as an option** (`docs/jx_runs/cfdsecond_caps_20261224.txt`, re-run identical). Average first year against base, mean of the two fresh shuffles:
everything paid +7.2K (2016-23) / +9.0K (2024-26); cap $50K +4.5K / +6.5K; cap $25K -0.2K / +0.5K; cap $10K -3.6K / -3.9K. Big loss (starts $1,000-5,000) 18.1 against 18.8% and 8.9 against 9.9%.
Weak points: at the $5,000 start alone big loss is higher (9.0 against 7.5%, 3.8 against 2.2%); at a $25K cap the two-year profit is 2.5-2.9K lower; both accounts depend on one firm, take the same trade and fail together.
FundingPips asks for about 1% risk per trade idea as a guideline; the page does not say whether two accounts are counted together (2 x 0.9%).
Side finding (not a registered comparison): the base with the pause in every cycle, as the bot does it, against pausing only until the first payout (CFDCOAST J, same seeds) gives at $1,000 21.5% / 32.5K against 24.5% / 27.9K on 2024-26 and 35% / 12.9K against 38% / 9.4K on 2016-23. Leave the pause on.
