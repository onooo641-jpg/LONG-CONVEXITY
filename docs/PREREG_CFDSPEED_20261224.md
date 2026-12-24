# CFDSPEED (24 Dec 2026): a faster first payout without less profit or more capital

Jx: "Find a way to speed up first payout without losing profit or increase capital?"
**Two modelling points found on FundingPips' own pages (saved renders):**
1. The model asks for a payout only on fixed 14-day dates; short on that day = 14 more days. The pages of its sibling models say "Once the cycle is complete, it stays available until you request. The cycle resets only after a Reward is processed." The 1-Step Flex page says "Requests can be made every 14 calendar days after the first executed trade" and does not repeat that line (assumed the same dashboard: **risk**, to be seen on the dashboard's Rewards page). FTMO: "on the 14th or any following day" (verified).
2. The $500 minimum applies to bank transfer and Rise. Crypto (USDT/USDC) and card: 1% of the account (card: "selected regions"). The model uses $500 = 5% of a 10K.

**Rule tested, FundingPips 10K / 25K / 50K / 100K:** request on the first trading day after day 14 on which closed profit is at least m1 (first payout) or m2 (later ones), m1 and m2 in 1, 2, 3, 5%; the next cycle starts 3 days after the request (processing), so 17 days between requests. Payout shares under $500 cost $15 (network/exchange, assumption). Pause, risk and everything else unchanged. Known at the request: closed profit up to yesterday, days since the first funded trade.
**Stage 1, choice per size** on 2016-23, seeds 1-2 (200 shuffles each, list price, +1): among the 16 pairs with $/yr not below the present, losing histories not above, and money paid in until the first payout not above: fewest typical days to the first payout; ties to the higher $/yr.
**Stage 2, the whole plan** (CFDMORE, `grow`) with the chosen pairs, starts $350/500 (10K first), $1,000/1,500/3,000 (50K first), $5,000 (100K first): on both markets, seeds 1-2 and 3-4: group averages of typical first-year, typical two-year and unlucky two-year profit not lower, big loss not higher. Adopted per group only if every figure holds in all four cells.
Also shown: the same with the bank minimum kept ($500), because crypto may not suit Jx; FTMO Swing with "any following day" (account level only).

## Result (`docs/jx_runs/cfdspeed_choice_20261224.txt`, `cfdspeed_plan_20261224.txt`): FAIL as registered
Chosen pairs 10K (1%, 3%), 25K and 50K (1%, 5%), 100K (1%, 2%). Single accounts: faster everywhere with the same money and not less profit. The whole plan: every group has at least one lower figure, so not adopted. The 50K group is lower on 2016-23 (smaller first payout delays the next purchases); 100K is higher on all but one unlucky figure; 10K is mixed.

## Amendment 1 (written after seeing that, before running; hypothesis picked from those results, so judged on fresh shuffles only)
25K and 50K keep the present habit (fixed 14-day dates). The new rule only at 10K and 100K: **A** = 10K (1%, 3%), 100K (1%, 2%); **B** = 10K (2%, 3%), 100K (2%, 2%). Seeds 5, 6, 7 on both markets.
The per-cell zero tolerance above is dominated by shuffle noise of medians; here each figure is the mean over the three fresh shuffles. Adopted per group (10K first; 50K first; 100K first) if typical year 1, typical two years, unlucky and average two years are all not lower and big loss is not higher, on BOTH markets. A is taken if it holds, else B, else nothing. No further variants.

**Amendment 1 result (`docs/jx_runs/cfdspeed_amend_20261224.txt`): FAIL for A and B in every group.** Near misses, fresh shuffles, A: $5,000 start better on every profit figure in both markets (typical year 1 +10-14%) but big loss 0.5% -> 1.0% on 2024-26 (3 against 6 of 600 histories); $1,000-3,000 all better except unlucky and big loss on 2016-23 (8,518 -> 7,980; 20.9 -> 21.1%); $350-500 better on 2016-23, typical year 1 lower on 2024-26 (4,360 -> 3,185, average two years -2%). Nothing changes in the plan; no further variants. The bot is not affected (payouts are requested by hand).
Open point: whether the 1-Step Flex dashboard lets an unused request date stay open.
