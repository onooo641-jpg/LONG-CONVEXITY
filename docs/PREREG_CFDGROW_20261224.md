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
