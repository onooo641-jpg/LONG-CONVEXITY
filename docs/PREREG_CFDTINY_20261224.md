# CFDTINY (24 Dec 2026): the same profit from less starting cash

Jx: "I said with less capital to gain more profit". Starts **$100, $200, $350, $500, $750, $1,000**; below $500 nothing was ever tested. List prices, +1 point, no discounts, no events.
**Stage 1 (until the first payout):** FP = FundingPips 10K (50K from $1,000), smaller if that is all the cash covers (present); FPmax = largest FundingPips up to 50K the cash covers; X = FXIFY Pay Later only, $5, largest size (10/25/50K; $79/184/345 only after passing) the cash covers;
XF = FXIFY as X but keeping $111 free, plus a FundingPips 10K with what is left; W = WSFunded Ultra, P = Blueberry Prime, largest size up to 50K the cash covers.
**Stage 2 (after it; one more account per payout, reserve 2x open fees, as adopted):** T0 = present sizes (FundingPips stays at the start's size until $10K cash; FXIFY 50K); T1 = step up: FundingPips at the largest size whose fee is at most half of the cash (50K at most below $5,000), also when a smaller one is still open; FXIFY at the largest size whose activation is at most a third of the cash.
**Lucid Flex 50K with Z** after the first payout: never / at once / once cash is $1,000 / $2,000.
Known at each decision: own cash, open accounts, payouts received, list prices. The bot's pause is on at FundingPips up to 50K.
**Present plan:** FP, T0, no Lucid below $1,000; FP, T0, Lucid at once at $1,000.
**Success** = own profit of at least $10,000 after two years. **Choice per start:** highest success on 2016-23 (mean of seeds 1 and 2), big loss (down more than half) at most the present plan's.
**Adopted** at $500, $750, $1,000 if on 2024-26 success is at least 3 points higher on both seeds and big loss, mean of both, is not higher. Below $500 there is no present plan: the chosen one is shown as information.

**Note before any result:** the first run stopped at its own check against CFDSECOND: the old code does not reserve the FXIFY activation on the day of purchase if the challenge passes that same day. The new code reserves it (stricter, right). The check now runs with the old rule, the test with the strict one, for the present plan too.

## Result of the first run (24 Dec, `docs/jx_runs/cfdtiny_20261224.txt`): nothing adopted at $500, $750, $1,000
At $500 and $750 the rule keeps the present plan, at $1,000 it chose FXIFY first with step-up and Lucid from $2,000 cash, which fails on 2024-26 (77 against 78%). Stepping up came close at $750 (success 53 -> 62% on 2016-23, 67 -> 75% on 2024-26, big loss 33.8 -> 34% and 21 -> 22%), helps at $350 (42 -> 46%, 56 -> 58%) and is too risky at $500 (big loss 39 -> 45%).

## Addendum G: a gentler step (written after the above, before running)
After the first payout the next FundingPips fee may be at most **1/2, 1/3 or 1/4** of the cash (rest as T1), Lucid never or from $2,000 cash; first account FP as now. Starts $350, $500, $750.
Choice per start on 2016-23, seeds 1 and 2: highest success with big loss at most 1 point above the present plan. **Adopted** per start if on the fresh shuffles (seeds 3 and 4), on 2016-23 and on 2024-26 each, mean success is at least 3 points higher and mean big loss at most 1 point higher.

**Addendum G result (`docs/jx_runs/cfdtiny_G_20261224.txt`): the 1/3 step with Lucid from $2,000 cash is ADOPTED at $350 and $500.** Fresh shuffles, success / big loss: $350 41 / 47% -> 50 / 33% (2016-23), 60 / 29% -> 66 / 21% (2024-26); $500 50 / 36.5% -> 54 / 37%, 63 / 26% -> 71 / 24.5%.
At **$750** the rule chose the 1/2 step, which fails by 0.3 points of big loss (31.8 against 30.5% on 2016-23), so formally nothing is adopted there. The 1/3 step with Lucid from $2,000, not chosen by the rule, is better on all four cells (fresh: 58 / 30.5% -> 66 / 27.5% and 71 / 21.5% -> 81 / 15%); Jx may use the same rule there.
**Repeat (`docs/jx_runs/cfdtiny_H_20261224.txt`): identical.** Information: $250 with the new rule 38 / 45.5% and 53 / 34%; $1,000 with the new rule 64 / 34% (present 63 / 36%) and 82 / 17% (present 79 / 20%), not tested by a rule.
Limits: every payout is paid; FundingPips and FXIFY sell the small sizes at the list prices used; most of the profit at $350 to $750 comes in the second year.
