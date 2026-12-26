# CFDDROP: faster first payout by dropping a losing challenge early, or by an instant account (26 Dec 2026)

**Question (Jx):** the first payout is still too slow. One FundingPips 1-Step Flex $10K account; profit must not fall and own cash must not rise.
**Data / engine:** the bot's own NQ trades (`COSTLIM=1`, edge "66"), pools 2016-23 and 2024-26, 200 shuffled histories a seed.

## Part A: drop a losing challenge
After a challenge loss one full win no longer reaches +12%. Rule: once the closed challenge balance is at or below -D, stop using that account and buy a new one for the next evening.
- D = 1.5%, 3%, 4.5%, 6%, 8%, 10%. Mode "first": only until the first payout has arrived. Mode "always". Today's rule (drop only by breach) is the base.
- A dropped account is replaced at the full fee ($77, no reset discount), because the reset is only confirmed for a failed account.
- Known at the decision: the closed balance after the day's trade.
- Rules point: FundingPips bans "churning and burning accounts". If a version passes it is "risk" and goes to Jx as a question before use.

**Stage 1 (pool 2016-23, seeds 1431-1432):** kill if no version has mean first-payout day at least 3 days sooner, mean profit not lower and `cfdfair.worse()` empty.
**Stage 2 (only the fastest survivor; seeds 1441-1444, both pools, slow and quick official times, edges 66/full/bad):** the same three conditions in every edge-66 cell; profit no more than 1% lower at full and bad.

## Part B: instant accounts that allow bots (official pages, 26 Dec; list prices, no codes)
| | Finotive Instant Standard | Blueberry Instant Elite |
|---|---|---|
| $10K price | $500 ($2.5K $150, $5K $275) | $400 |
| Loss limit | 7% static, 3.5% a day | 10% trailing on open equity, stops at the start balance; no daily limit |
| Trade limit | 1.5% open loss (strike), 30x notional | 1.5% per idea (closes the account), 1:10 on indices |
| First payout | on demand from 1% profit, then every 7 days | 5 days of +0.5% or more, every 14 days, from $100 |
| Other | no payout while one trade is 60% or more of the cycle's winning total | profit on high-impact news days counted as zero |
| Split | 75% | 80% |

Out before pricing: AIFO (best day under 20%), BrightFunded (15%), Blueberry Instant Lite (15%), WSFunded (15%, no bots), FXIFY Instant Lite (20%, no bots), Finotive Lite (5 profitable days on top of the 60% rule).
Trade: the bot's own entry, risk 0.7%, 1.0%, 1.35%, target 2, 3, 4, 6 or 8 stops, request from 1%, 3% or 5% profit. Two working days to open, the same slow processing and arrival times as FundingPips; a new account is bought as soon as one closes.
**Pass (kill-only here):** first payout sooner than FundingPips, profit not lower, own cash (typical and 1 in 20) not higher, in both pools. The up-front price alone ($400-500 against $203 / $145 typical own cash) makes the cash condition unlikely; the run is to know the speed and the cost of it.

**Results. Part A: FAIL at stage 1, PICK none.** Every version that is at least 3 days sooner needs more own cash and earns less (-3% "first": 8.0 days sooner, cash $308 / $1,140 against $149 / $583, profit -1.7%). **Part B: PASS none.** Finotive Instant $10K best $983 / $1,791 a year with $2,836 / $2,000 typical cash; its fastest (day 22) and Blueberry's fastest (day 36) lose money. Closed; no second look.
**Description only (`fp_speedprice_20261226`, repeated identically):** price of each day saved and the chance of a payout by day 25-90.
