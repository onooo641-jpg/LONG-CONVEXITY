# CFDFRISK (25 Dec 2026): FundingPips funded risk per trade after the first payout, now that the 5x cap is gone

Jx: at least 10% more profit, no more capital, no slower payout. This is on top of CFDTIER (0.8% after the first payout, pause kept), which is the baseline here.

**Why it is new.** Every earlier funded-risk grid ran under a flat 5x size cap, which cut the bigger risks back to about 0.7%. The official tiers allow about 13x on a $10K.
**Rule facts (saved official page 34501697434385, edited 15 Dec 2026):** the 1% striking system stands under "On Demand 100% Split", and says which version applies "depends on the date the account's Reward cycle was set to On Demand". Our cycle is Bi-Weekly 80%, whose section has no such rule. Daily limit 2% ($10K) or 3% ($25K). "Full margin" is discouraged: margin stays capped at two-thirds of the account.

- **Accounts:** $10K (2% limit, $77), $25K (3% limit, $255).
- **Until the first payout ever: today's setting, trade for trade** (0.9%, 5x, pause 5% / 3%), so days, fees before it and its size cannot change (asserted in code).
- **Arms after it:** risk 1.0%, 1.2%, 1.4%, each with the pause kept or switched off after payout 1.
- **Inputs known in time:** price, stop width, account size, whether a payout has arrived. All before the entry.
- **Data and costs:** as CFDTIER, at the corrected 57% share (`SHARE`), news rule on, 1 point worse fills, stop slips from ticks, lots rounded down to 0.01.
- **Stage 1 (choose, seeds 31, 32):** the arm with the highest 2016-23 profit relative to the baseline, averaged over both sizes, among arms that pass the bad-stops stress there (1% of stops lose 2.5 times the plan: profit at least the baseline's under the same stress). One arm for both sizes.
- **Stage 2 (judge, fresh seeds 33-38, chosen arm only), per size, PASS if in BOTH markets:** profit at least +10%; typical and bad (95%) out of pocket not higher; first year typical not lower; share in the red after year 1 at most 1 point higher; full edge higher; half the edge not lower; bad-stops stress not lower (average of both markets).
- Shown, no verdict: what happens if FundingPips did apply strikes to Bi-Weekly accounts.
