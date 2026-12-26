# CFDBEST: the fastest possible first payout with the bot's own trade (26 Dec 2026)

**Question (Jx):** a faster first payout at one FundingPips 1-Step Flex $10K, counted from the purchase; no less profit, no more own cash, no buying before the trial is finished.
**New:** earlier tests used one challenge risk or four balance bands with no more risk after a loss (CFDSTATE), one target, and a fixed pause. Here trade size AND target are chosen for every closed balance (0.1% steps), for clean and messy mornings apart, and in the funded account also for the days left until the first request date.
**How:** exact dynamic programming on the 2016-23 trades (edge 57% + 1 point): minimise expected days to the first request + L x fees paid - M x dollars of the first payout. L = 0, 3, 6, 10, 15, 25, 40 days a fee; M = 0, 1, 3 days per 1% of the account. Sizes 0, 0.5, 0.8, 1.0, 1.2, 1.4, 1.55, 1.7, 1.8% (the same size cap 15.8x); targets 2, 3, 4, 5, 6, 8 stops. L = 0, M = 0 is the lower limit for the days: no rule with this trade can be faster.
The rule applies until the first request; afterwards the plan is unchanged.
**Known at the decision:** closed balance, the 09:30-09:36 move, the request date.
**Stage 1** (full account simulator, 2016-23, slow, seeds 1471-1472): an arm goes on if the mean first-payout day is at least 3 days sooner, mean profit not lower, `cfdfair.worse()` empty. Pick: fewest mean days.
**Stage 2** (seeds 1481-1484, both pools, slow and quick; edges 66, full, bad): the same in every edge-66 cell; profit at full and bad no more than 1% lower. A pass is repeated, checked against the conduct rules (a size that rises after a loss is "risk") and then built into the bot. No second look.
