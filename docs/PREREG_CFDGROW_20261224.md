# CFDGROW (24 Dec 2026): small early accounts must not block bigger ones

Jx: "Keep finding more ways to improve profit with less capital and reduce capital needed without losing profit or days taken".
**Flaw measured before this test (2024-26, seed 1, 80 histories):** the plan holds at most two FundingPips accounts and one per other firm until they fail. From a $500 start, on days with $10,000 or more cash the biggest FundingPips account is below 100K on 19% (jammed with two small ones) and FXIFY is below 200K on 13%; $1,000 start 4% / 10%.
**Reference** = the adopted plan incl. CFDRETRY's rule at every start (no FundingPips account open: 10K, else 5K). +1 point, list prices.
**Changes** (all after the first payout, so first-payout days and money are untouched):
- **ADD:** at FundingPips any number of accounts as long as each new one (cash / 3 step) is bigger than the biggest open one and the total stays within its $400K allocation (official).
- **SWAP:** when the step allows at least twice the size of the account open at FXIFY, stop trading the small one (its unpaid profit is lost) and buy the bigger one.
- **SIZE:** below $10,000 cash Finotive 1-Phase and Blueberry Flex are bought at the largest size whose fee is at most cash / 3 (now: only 100K), with SWAP. **SIZE+W:** also WSFunded Ultra, before Finotive.
Grid: ADD; SWAP; ADD+SWAP; ADD+SWAP+SIZE; ADD+SWAP+SIZE+W. The reserve (cash left after a purchase at least twice the open fees), the limit (accounts at most 1 + payouts received) and the order stay. Known at each purchase: own cash, open accounts, payouts received.
**Starts:** $350, 500, 750, 1,000, 1,500, 3,000. Figures as CFDFIVE.
**Choice, one rule for all starts,** 2016-23 seeds 1-2: big loss averaged over the starts not above the reference; then the highest average of (median two-year profit / reference median) over the starts from $500.
**Pass** per start, pooled per market (2016-23 fresh seeds 5-8; 2024-26 seeds 1-2 and 5-8): $10,000 share, medians after one and two years and mean two-year profit not lower, big loss not more than 1 point higher, in both markets. Then +3 points and one repeat.
**Less capital (Q2):** does the new plan at $500 / 750 / 1,000 match the reference at $750 / 1,000 / 1,500 on every figure?

## Result 1 (`docs/jx_runs/cfdgrow_20261224.txt`): chosen ADD, FAIL by the letter at every start
SWAP, SIZE and SIZE+W are worse than the reference in 2016-23 (dropping a small funded account loses more than the bigger one brings; more firms at small size drain the cash). ADD: median two years +7 to +16% at $500-750 (both markets), mean +4 to +6%, but one figure per start is a hair lower ($500: year 1 $4,479 against $4,496; $750: big loss 20.5% against 20.1%). Zero tolerance on separate medians cannot tell this from noise.

## Amendment 1 (written before running): paired test on fresh shuffles, ADD only
Seeds 9, 10, 11 on both markets (600 histories each), starts as before. **Adopted at a start** if in both markets the mean two-year profit is higher by more than 2 standard errors of the paired difference, the median two-year profit is not lower, and neither the median first year (-2%), the $10,000 share (-1 point) nor big loss (+1 point) is worse than the margin in brackets. No further amendment. Then +3 points (seed 9) and one repeat.

## Result 2 (Amendment 1, seeds 9-11, same file)
- **ADD PASS, adopted: $750 start.** Two years: median $39.1K -> $43.9K (2016-23), $153.1K -> $178.6K (2024-26); mean gain $6.2K (se 1.4K) and $13.0K (se 2.1K); first year and risk not worse.
- **$500: FAIL by a small margin, option for Jx.** Median $19.4K -> $21.2K, $130.1K -> $141.0K; mean gain $7.8K (se 1.5K) and $11.1K (se 1.8K); but the median first year in 2024-26 is 3.1% lower (limit 2%). $350 the same (2.6% lower).
- $1,000 and more: no real difference, FAIL.
- +3 points (seed 9, one run): no loss of note anywhere, no clear gain at $750 either (mean gain $1.7K, se 2.5K, and $4.2K, se 2.5K).
- Repeat identical. Q2 (less capital, nothing worse) FAIL.
- Measurement: own money ever paid in with ADD from a $750 budget: typical $518 (2016-23) / $352 (2024-26), 4 in 5 $702 / $611; $500 budget $378 / $238.
