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

## Part 1 result (23 Dec) - `docs/jx_runs/cfdboot_<account>_20261223.txt`
Reproduction check on the real 2024-26 history: FXIFY, FundingPips, Finotive 1-Phase, Venus and Blueberry all equal the audited
figures to the dollar. No account meets the adoption gate, so **no setting changes**. Mean of 200 histories, 2024-26 pool, current
settings: FXIFY $22,994 (cash 90% $5,190), FundingPips $26,689 ($5,056), Finotive Pro $42,688 with perks ($13,326), Venus $48,320
($2,250), Finotive 1-Phase $27,801 ($8,450). The single-history figures were not lucky draws.
Venus at 2%/1.5% earns 1.9x on both pools ($91,557 vs $48,320) but its 90% cash is 1.6x ($3,600 vs $2,250): it misses the cash clause.

## Addendum A (before running): Venus size under payout stress - information for Jx, not an adoption
Venus's current 1%/1% vs 1.5%/1.25% vs 2%/1.5%, both pools, +0 and +1 point, with payouts capped at (a) none, (b) $10K, (c) $5K each (the
profit above a cap is forfeited), (d) only the first 3 payouts of each account, then the account ends. Purpose: does bigger size still
pay if a small firm resists big payouts? Its reviews are few, so large payouts are the weakest assumption.

## Part 2 result (23 Dec) - `docs/jx_runs/cfdladder_grow_20261223.txt`
**Decision rule not met by any start up to $10K** (<= 5% wiped out within 2 years at +1 point, both pools). Share wiped out at +1 point
(2016-23 / 2024-26 pools): start $1.5K 51% / 33%; $3K 27% / 20%; $5K 20% / 14%; $10K 16% / 9% (reserve 2x). Without Venus: $3K 51% / 35%,
$5K 34% / 22%. All six at once with unlimited re-buying is never wiped out but needs up to ~$31K / $24K in the 90% case (median ~$10K).
Medians after 2 years are large ($100K-$300K), so the outcome is "either the start is lost, or it takes off".

## Addendum A result - `docs/jx_runs/cfdladder_venus_20261223.txt` (first run had a leaked setting between jobs in the "none" rows; fixed)
2%/1.5% beats 1%/1% in every case on both pools: no cap $91.6K vs $48.3K, payouts <= $10K $59.1K vs $39.7K, <= $5K $33.2K vs $25.1K, account
ended after 3 payouts $81.3K vs $37.0K; cash 90% about $1.4K-1.8K higher. Stays information: the setting is not changed.

## Addendum B (before running): lower the chance of losing the start
Same replay, start $3K and $5K, +1 point (and +0 as context), 200 histories. Variants:
- V0 base order, reserve 2x. V1 order Venus, FundingPips, FXIFY, Finotive 1-Phase, Blueberry, Finotive Pro. V2 FundingPips first, then Venus,
  FXIFY, rest as V1.
- V3 "one by one": at most 1 + (number of payouts received so far) accounts open. V4 half/small sizes while cash is under $10K (FundingPips 50K
  $353, FXIFY 50K $5 + $345), full sizes after; a life scales with size. V5 = V3 + V4 with order V2. Each also without Venus (V0n..V5n).
Choose by the lowest wipe-out share on the 2016-23 pool at +1 point (mean of $3K and $5K). **Adopt as the buying plan** if on the 2024-26
pool it also has a lower wipe-out share than V0 (V0n for the no-Venus list) and its 2-year median is >= 0.5x V0's.

## Addendum B result (23 Dec): V5 ADOPTED as the buying plan - `docs/jx_runs/cfdladder_plans_20261223.txt` (repeat identical)
Mean wipe-out share of $3K/$5K, 2016-23 at +1 point: V0 25%, V1 17%, V2 28%, V3 18%, V4 17.5%, **V5 12.5%**; no Venus: V0 33%, V1/V2 39%, V3 21%, V4 28%, **V5 20%**.
Confirmation, 2024-26 at +1: V5 3% vs V0 19% (median 2y profit $210-214K vs $211-251K); no Venus 10% vs 27% ($130-136K vs $138-165K). Both lists pass.
Jx's page uses the no-Venus list (Venus's payout record is unproven). The 5% wipe-out target is met only in the easiest cases ($5K, 2024-26).
Limits: payouts always honoured, half-size account = half of everything (CFDSIZE: 50K keeps 82-94% of ROI), unlimited re-buys.
**Blueberry (Part 1):** current kept; mean $15,397 (2024-26), $8,913 (2016-23, 9.5% losing).
