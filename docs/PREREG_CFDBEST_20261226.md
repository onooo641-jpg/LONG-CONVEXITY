# CFDBEST: the fastest possible first payout with the bot's own trade (26 Dec 2026)

**Question (Jx):** a faster first payout at one FundingPips 1-Step Flex $10K, counted from the purchase; no less profit, no more own cash, no buying before the trial is finished.
**New:** earlier tests used one challenge risk or four balance bands with no more risk after a loss (CFDSTATE), one target, and a fixed pause. Here trade size AND target are chosen for every closed balance (0.1% steps), for clean and messy mornings apart, and in the funded account also for the days left until the first request date.
**How:** exact dynamic programming on the 2016-23 trades (edge 57% + 1 point): minimise expected days to the first request + L x fees paid - M x dollars of the first payout. L = 0, 3, 6, 10, 15, 25, 40 days a fee; M = 0, 1, 3 days per 1% of the account. Sizes 0, 0.5, 0.8, 1.0, 1.2, 1.4, 1.55, 1.7, 1.8% (the same size cap 15.8x); targets 2, 3, 4, 5, 6, 8 stops. L = 0, M = 0 is the lower limit for the days: no rule with this trade can be faster.
The rule applies until the first request; afterwards the plan is unchanged.
**Known at the decision:** closed balance, the 09:30-09:36 move, the request date.
**Stage 1** (full account simulator, 2016-23, slow, seeds 1471-1472): an arm goes on if the mean first-payout day is at least 3 days sooner, mean profit not lower, `cfdfair.worse()` empty. Pick: fewest mean days.
**Stage 2** (seeds 1481-1484, both pools, slow and quick; edges 66, full, bad): the same in every edge-66 cell; profit at full and bad no more than 1% lower. A pass is repeated, checked against the conduct rules (a size that rises after a loss is "risk") and then built into the bot. No second look.

## Correction (written before the corrected run)
The first stage 1 run is void (`cfdbest_s1_stallbug_20261226.txt`): the calculated fastest rule averaged 114 days in the simulator against 40 calculated. Cause: a balance just under 1% was rounded to 1%, where the rule expects the request and may stop trading, but the account cannot request yet, so it waited for ever. Fixed: balances are rounded down and a request counts from the first step above 1%. **Self-check:** with L = 0, M = 0 the simulator's mean request day must be within 5 days of the calculated value.
Changed at the same time: M = 0, 3, 6 (1% of payout is worth about 5 to 6 days of the plan's profit, so 1 was too low and 6 was missing) and L = 0, 3, 6, 10, 15 (higher L only got slower). Same seeds and same bars. No further change after this.

## Result: FAIL at stage 1, PICK none (self-check holds: 40.9 calculated, 45 in the simulator)
The fastest rule: typical day 42, mean 52 (plan 51 / 66), first payout $93, profit -4.7%, more own cash. Best at unchanged typical and bad-case cash (L 6, M 0): day 43, mean 54, first payout $94, profit -3.3%, losing first years 3.2% against 1.8%. No rule keeps the profit and is sooner. This bounds every size, target and skip rule that uses this trade with sizes up to 1.8% and targets up to 8 stops. Closed.

## Second correction and rerun (27 Dec 2026, see PREREG_CFDAFTER corrections 1 and 2): still FAIL, PICK none
Fastest rule: typical day 39 (plan 51), mean 49 (66), first payout $94, profit -3.8%, own cash 222 / 946 against 149 / 656. Unchanged own cash (L 10, M 0): day 45, mean 57, $93, profit -3.1%, losing first years 2.5% against 1.8%. `docs/jx_runs/cfdbest_s1_20261227.txt`.
