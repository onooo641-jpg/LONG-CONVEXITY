# PREREG CFDBOOT: re-tune risk sizes on 200 resampled histories, and grow from small cash (23 Dec 2026)

**Why.** FINPRO showed one shifted payout moves a single-history figure by $8K/yr. The current risk sizes were chosen on single
histories, so some may be luck. Resampling the same trades 200 times ranks settings much better.

## Part 1: risk sizes
**Accounts:** the six ready ones: FXIFY Pay Later 200K, FundingPips 1-Step Flex 100K, Finotive 1-Phase Pro 100K (with perks, FINPRO
replay), Venus 1-Step 100K, Finotive 1-Phase 100K, Blueberry 1-Step 100K (no trade on red-news days). Audited rules and engine, US100 ticks
2024-26, bars before; list prices.
**Histories:** 200 per pool, blocks of 4 whole weeks from the pool's own weeks, laid on the 2024-01..2026-10 calendar, seed 1,
the same histories for every cell and account. Pools: 2016-23 (choose) and 2024-26 (confirm).
**Grid:** challenge risk 0.5, 0.75, 1, 1.25, 1.5, 2%; funded risk 0.25, 0.375, 0.5, 0.75, 1, 1.25, 1.5%; within each firm's caps (FXIFY funded
<= 0.75%, FundingPips funded <= 1%, Blueberry funded <= 1.25%, Finotive funded <= 1.5%). Finotive only: position cap 10x (now) or 11.5x
(official limit 12.5x of balance; 11.5x of the starting size stays inside it down to the loss limit). First pass on 60 of the histories,
then the best 3 cells per account and the current cell on all 200.
**Choice:** highest mean $/yr on the 2016-23 pool at +1 point extra cost (sturdy to cost).
**Adopt** if, on the 2024-26 pool at normal cost AND at +1 point: mean >= 1.10x the current cell with 90th-percentile cash <= 1.25x,
or mean >= 0.95x with 90th-percentile cash <= 0.75x. Otherwise keep the current cell.
**Knowable:** size uses only the 20-day range at 09:30 and the price; the rest is the unchanged bot.

## Part 2: growing from small cash (whole book)
Same histories, all accounts on the same days. Jx starts with $1.5K, $3K, $5K or $10K. Rule: buy accounts in the order FXIFY, FundingPips,
Venus, Finotive 1-Phase, Blueberry, Finotive Pro; buy (or re-buy) only when the cash in hand, after the fee, still covers R x the
fees of all accounts then open (R = 1 or 2); FXIFY's activation fee is reserved while its challenge is open. No borrowing: if cash is
short, the account waits. Compared with "buy all six at once and re-buy always".
Report: median and 5% profit after 1 and 2 years, chance the starting cash is gone (cannot buy the cheapest account and none is open),
worst own-cash loss. Decision rule: recommend the smallest start with <= 5% chance of being wiped out within 2 years on BOTH pools at
+1 point cost. Payouts reach Jx after 5 days (assumed).
