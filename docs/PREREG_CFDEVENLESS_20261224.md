# CFDEVENLESS (24 Dec 2026): even less money and less waiting for the first payout

Jx: "Even less" (after CFDSPEED5: FundingPips 1-Step Flex 10K, typical 53 days, $222 paid in). Read as: fewer days and less money.
New levers: **smaller accounts** (2.5K, 5K) and **account types with faster payout dates** at firms already read.
| Account | Fees used (list; saved pages) | Rules | Payout request |
|---|---|---|---|
| FundingPips 1-Step Flex | 10K 111, 5K 66 (estimate: a third party lists 59 on a list where the 10K is 99) | as the plan | after 14 days, 1% / 3%, pause 5%; challenge risk 1.5 / 2 / 2.5% |
| FundingPips 2-Step Pro (help centre) | 10K 64, 5K 35 (the 2-Step Flex price; Pro is cheaper at every size both list) | 6% + 6%, 3% daily, 6% static | **weekly**, 80% |
| FundingPips 2-Step Flex (help centre) | 10K 64, 5K 35 | 10% + 8%, 1 day, 4% daily, 12% static | after 14 days |
| BrightFunded 1-Step Daily (help centre) | 10K EUR 97, 5K EUR 49 | 10%, 3% daily, 6% trailing on equity until the start | **any day**, 1% stays inside, a new account after each payout |
| BrightFunded 2-Step Bright | 5K EUR 47 | as the plan | after 14 days |
| Finotive 1-Phase | 10K 110, 5K 70, 2.5K 40 | as the plan | **first on demand**, then 7 days |
| Finotive 2-Phase (third party) | 10K 100, 5K 55, 2.5K 30 | 7.5% + 5%, 4.5% / 9%, 2 days of 0.5% per phase and payout | the same |
| WSFunded Ultra | 5K 49, 2.5K 23 (minimum payout $100) | as the plan, 8x | after 15 days |
| Blueberry Flex | 5K 105 | as the plan | after 14 days |
Requests any day once due; next cycle 3 days longer than the firm's; payouts under $500 cost $15. +1 point spread, one account at a time, re-bought after a failure.
Risk grids: 2-Step Pro challenge 0.5 / 0.75 / 1%, funded 0.5 / 0.75%, pause none / 3%; 2-Step Flex 0.75 / 1 / 1.5%, pause none / 3%; Daily 0.5 / 0.75 / 1% and 0.5 / 0.75%, payout from 1 / 2 / 3%; Finotive 1-Phase 1.5 / 2%, 2-Phase 1 / 1.5 / 2%. First payout from 1 or 2%, later 1 or 3%.
**Choice** per account and size on 2016-23 (seeds 1-2): fewest typical days to the first payout among settings within 10% of that account's best $/yr.
**"Even less" = passes** if in all three confirmation cells (2024-26 seeds 1-2; fresh seeds 5-6 on both markets) money paid in is lower than FundingPips 10K's with the new rule, typical AND 4 in 5, typical days are not more than 10% above its days, $/yr is positive and at most 10% of histories lose.
Reported with it, because a smaller account earns less: $/yr. "No less profit" can therefore only hold for a 10K; a smaller one is a cheaper first step, not a replacement.
A winner is quoted only with a complete rules-gate entry.

## Result (`docs/jx_runs/cfdevenless_20261224.txt`)
- **FundingPips 1-Step Flex 5K: PASS.** The rule chose 2.5% challenge risk (37 days). **That risk is not adopted:** FundingPips' Responsible Trading Policy warns of "excessive leverage causing overexposure or full margin", and 2.5% on this stop is about 18x of the 20x leverage. (Amendment after the result, stricter than the rule.)
  At the present 1.5%: the same days as the 10K (58 / 53 / 52 / 47), money paid in 132 typical and 198-264 for 4 in 5 against 222 and 333-444; $/yr about 1,042 against 2,321. It meets every pass condition in all three confirmation cells. Its $66 fee is an estimate.
- FundingPips 10K at 2.5% (38 days, +10% $/yr) and 2.0% (43 days) are faster for the same money, but not adopted for the same policy reason (about 90% and 71% of the margin).
- FAIL: FundingPips 2-Step Pro (weekly payouts, but slower and dearer), 2-Step Flex, BrightFunded 1-Step Daily (loses money: 6% trailing limit), 2-Step Bright 5K, Finotive 1-Phase 5K / 2.5K (37 days, but 4 in 5 money or losing share too high), Finotive 2-Phase, WSFunded 5K / 2.5K (cheapest: 69 typical, 138-161 for 4 in 5, but about 99 days), Blueberry Flex 5K.
- Bug found and fixed on the way: with open requests the profitable-day count was reset every day; it only affected the Finotive 2-Phase row (re-run; a control row was identical).
- Not tested: a 5K as the first account inside the whole plan.
- **Correction (24 Dec, later):** the WSFunded 2.5K figures used a first payout from 2% ($50) although its minimum payout is $100 (4%). At 4%: 105 days, $80 typical / $161 for 4 in 5, first payout $144, $512/yr (`docs/jx_runs/cfdlowest5_20261224.txt`). Still a FAIL; the 5K row was right.
