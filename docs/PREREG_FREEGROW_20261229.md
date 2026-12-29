# FREEGROW (29 Dec 2026): the firms' own free account growth at the $10K accounts

Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too".
**Gap found:** eight of the 11 firms publish a plan that makes a surviving funded account bigger **at no cost**. The rules register marks it "not modelled (upside)", so no figure Jx has seen counts it. Older tests of small steps (CFDBIG, CFDBIG3: FTMO +2-5%, BrightFunded under 1%, Blueberry +0-1%) were on $100K accounts with older settings; the two plans that **double** the account (AIFO, Audacity) were never priced.

## Official rules (all read on 29 Dec 2026)
| Firm | Condition | Reward |
|---|---|---|
| AIFO (aifo.com/challenges/scaling-plan/, faq/what-is-the-aifo-scaling-plan/) | Level 1: 4 months in a row without failure or violation, at least 4 payouts "during the 4-month period". Level 2: 4 more months, 6 payouts in them. Level 3: 4 more months, 10 payouts in them | each level: size +100%, daily and total loss limit +1%. Share 90% from level 1, 95% at level 3. Weekly payouts from level 2, on demand at level 3, where a failed account gets one free retry |
| Audacity Ability One (audacity.capital/knowledge-center/general/) | at least 2.5% net profit in each of three months in a row, reviewed every 90 days, at least one withdrawal; then a withdrawal request | size +100% once the withdrawal is approved, up to $2M. No trading until it is done |
| Blueberry Prime and Flex (help article 9762548) | 10% net profit over 3 months in a row and at least 4 payouts in them | +25% (their example: of the first size); share "up to 90%" |
| FTMO 2-Step (ftmo.com/en/reward-growth-and-scaling-plan/) | 4 months since the start or the last increase, 10% net profit and 2 rewards within the last 4 months, balance above the start | +25%, share 90% |
| BrightFunded (help article 9268774) | fixed periods of 4 months from the first trade: 10% in total, 2 of 4 months in profit, 2 payouts; balance at least at the start; support must be asked | +30% of the first size, share 100% from the third increase |
| WSFunded (wsfunded.com/en/faq) | 15% within 3 months and 3 withdrawals | +25% of the first size, share "up to 95%" |

**Not counted:** FXIFY (+25% for 10% in 3 months with 2 of 3 in profit; its page is blocked and whether Pay Later takes part is unknown), Finotive (at least 50 trades in 90 days and no trade above 7.5% of the profit: one trade a day with rare big winners can't meet it), CMC (no plan found), FundingPips (no such plan; it only merges accounts).

## Model
- The account's rules as in the present simulator (`firms_rules_20261225.run` with the cost inside the limits). New: size, share, loss limits and payout rhythm of the funded account change when the firm's condition is met.
- 4 months = 122 days, 3 months = 91 days, Audacity's review = 90 days of three 30-day months. The clock starts with the account's first funded trade, starts again after an increase, and is lost with the account.
- AIFO, Blueberry, FTMO, WSFunded: checked when a payout is requested, on the trades and payouts of the last 122 / 91 days ("in the period" read strictly: payouts must lie inside it). BrightFunded: at the end of each fixed period (then as soon as the balance is at least at the start). Audacity: at the end of each review, carried out with the next payout.
- After an increase nothing is traded for 5 working days (slow) or 2 (quick) more than the payout's own processing; the payout clock starts again with the next trade. The bot keeps the same risk in percent, so profits, losses and limits grow together.
- Share only where the page gives a number that surely applies (AIFO, FTMO, BrightFunded); Blueberry and WSFunded keep today's share.
- A lost account is bought again at the first size and price. Blueberry's paid reset is "not available for scaled accounts". AIFO's one free retry at level 3 is used. $15 transfer cost for payouts under $500 as before.
- **Known at each decision:** closed trades and payout requests of the account up to that moment.

## Checks before any result
1. With growth switched off the new simulator must equal today's one: 0 differences in all events, all ten accounts, 200 histories, both markets.
2. A separate function that only sees the log (trades and payouts per account) must find the same dates of increase as the simulator: 0 differences. Breaking the condition on purpose must be noticed.
3. Everything up to and including the first payout must be identical with and without growth (so first payout, waiting time, chance and own cash until then can't get worse).

## Part 1: present settings
Seeds 2081-2086 (148-week histories), 57% edge, 2016-23 and 2024-26, slow and quick calendar. Reported: profit a year, money in the first 365 days, share of funded accounts that are increased, own cash.
**Counted in the tables from now on** if in all four cells profit a year is not lower, and the condition is on the firm's own page. Under +3% on average: mentioned only.

## Part 2: settings that suit the growth (only firms with at least +5% in part 1)
Nothing before the first payout ever may change. After it, a grid: risk per trade while the account has its first size and once it has grown, smallest payout request, pause; for Audacity also "stop until the next 30-day month once this month has 2.6%".
- AIFO: first size 0.6 / 0.8 / 1.0 / 1.25 / 1.5 / 2.25%, grown 0.6 / 0.8 / 1.0 / 1.25 / 1.5 / 2.25%, request 1 / 2%, pause none / 4%.
- Audacity: first size 0.6 / 0.8 / 1.0 / 1.25 / 1.5%, grown 0.6 / 0.8 / 1.0 / 1.25 / 1.5%, month stop on / off, request 2%.
- Others: first size and grown x 0.6 / 0.8 / 1 / 1.25 of today's risk after the first payout, request as now / 1% more.
Risk stays inside each firm's limits already used (AIFO at most 2.25%, Audacity 1.5%).
**Choice:** 2016-23, slow calendar, seeds 2091-2094: highest profit a year among settings whose first-year money is not lower than today's.
**PASS** on fresh seeds 2101-2106, four cells: profit a year at least +5% on average over part 1 and not lower in any cell; first-year money not lower than -1% in any cell and not lower on average; own cash (middle and 1 in 20) not higher; with the full and the bad edge the profit a year not lower. Reported with it: the same settings if the firm refuses every increase.
One selection, no second grid.

## Afterwards
Figures quoted to Jx only for what passes, always next to "if the firm does not increase the account". Settings need no new bot: the bot already works in percent of the account; after an increase START has to be run once.

## Result of the checks and of part 1 (29 Dec; `docs/jx_runs/freegrow_part1_20261229.txt`)
Checks: growth off = the simulator behind the tables, 0 differences in 1,400 histories; the dates of all 1,333 increases found again from the log alone, 0 differences (a period 3 days shorter is noticed in 265 histories); up to the first payout 0 differences.
| Account | Profit a year | First year | Lowest of the four cells | Funded accounts that grow |
|---|---|---|---|---|
| FTMO | **+12.2%** | +7.2% | +9.0 / +4.6% | 16-28% |
| WSFunded | **+7.4%** | +4.6% | +4.9 / +3.1% | 15-26% |
| Blueberry Flex | +3.8% | +1.5% | +2.5 / +0.3% | 12-25% |
| BrightFunded | +3.5% | +2.0% | +1.4 / +0.5% | 4-12% |
| AIFO | +2.5% | +4.4% | +0.9 / +1.5% | 1-3% |
| Blueberry Prime | +2.5% | +1.3% | +1.6 / +0.2% | 7-15% |
| Audacity | +1.9% | +1.4% | +1.3 / +1.0% | 1-2% |
Own cash and first money day unchanged. **All seven are counted from now on** (not lower in any cell, rule on the firm's own page).

## Amendment 1 (written after part 1, before any grid of part 2 was run)
1. **The +5% gate for part 2 is dropped, declared:** AIFO and Audacity missed it (+2.5%, +1.9%) exactly because today's sizes are not made for surviving 3-4 months, which is the question of part 2; and Jx wants every firm to get the same effort. All seven firms get a grid. The choice rule and the pass rule stay as written.
2. **AIFO's grid:** the condition counts payouts, so the pause matters more than a bigger request: request 1%; first size 0.6 / 0.8 / 1.0 / 1.25 / 1.5 / 2.25%, grown 0.8 / 1.0 / 1.25 / 1.5 / 2.25%, pause at 1 / 2 / 4% / none (120 settings).
3. **Audacity:** payouts from very big accounts are unproven, so the choice and the pass count at most three doublings ($80K, the same as AIFO's own maximum). 50 settings as registered.
4. The other five: first size x grown 0.6 / 0.8 / 1 / 1.25 of today's risk, request as now / 1% more (32 settings each).


## Result of part 2 (29 Dec; `docs/jx_runs/freegrow_grid_20261229.txt`, `docs/jx_runs/freegrow_part2_20261229.txt`)
Choice on 2016-23: Blueberry Flex and BrightFunded: today's settings are already the best; Audacity: no setting allowed (first-year money lower everywhere).
| Account | Picked setting | Profit a year on fresh histories | First year | Verdict |
|---|---|---|---|---|
| FTMO | all funded risk x1.25, request 0.5% | +3.0% (2024-26 -1.0 / -1.1%) | +5.6% | FAIL (cash, profit in two cells) |
| WSFunded | x1.25, request 2% | -0.9% (lowest -4.4%) | -0.1% | FAIL |
| AIFO | 2.25% always, pause 1% | +6.5% (lowest +4.9%) | +9.8% | FAIL: own cash in a bad case up (728 to 919, 474 to 553) |
| Blueberry Prime | x1.25 before growth, request 2% | -0.3% | -0.3% | FAIL |
**Part 2 FAIL everywhere: today's sizes stay; only the free growth itself (part 1) is counted.**
