# PREREG CFDBIG (23 Dec 2026): a much bigger profit from the same firms (Jx: "improve profits by a huge margin, think out of the box")

Entry rule, stop and target of the bot stay as they are unless a part says so. Data, costs and engine as CFDBOOT: 200 resampled histories,
2016-23 pool chooses, 2024-26 pool confirms, +0 and +1 point. Checked against earlier tests first: risk grids, regime sizing, press/protect/cushion
sizing on ONE history, second trades, other indices, exits, payout delays were all done and are not repeated.

**Part 0 (kill-only ceiling).** Trades drawn independently from the pool; average-reward dynamic programme over (phase, balance, day in payout cycle).
Best flat sizes vs the best possible state-dependent size, unrestricted and "never larger than base below the start" (the firms' rule), and with the
choice to leave profit in the account. If the best allowed policy beats the best flat policy by < 15% on 2016-23 at a firm, sizing policies are dead there.

**Part A: close at the target (challenge only).** The bot closes the trade as soon as closed balance + open profit reaches the pass target + 0.05%
(a take-profit order fixed at entry from the known balance). Needs min days: if already past the target, trade minimum size until the days are met.
Inputs known: balance and price at entry; the trade's best price is used only to know whether the order was hit. Adopt per firm if mean $/yr is
>= 1.05x current on BOTH pools at +1 point and cash 90% <= 1.1x.

**Part B: scaling plans** (official pages via search). Venus: +15% profit within 3 months -> +30% of the initial size (limits scale with it).
Blueberry: 10% net profit over 3 months and >= 4 payouts -> +25%. FXIFY: 10% over 3 months, 2 of 3 months profitable -> +25%, up to 4 times (Pay Later
eligibility unread: "risk"). Finotive: not reachable (needs 50 trades and no trade > 5% of profit). FundingPips Flex: none published. Nothing to choose:
reported as an add-on; counted in the headline only where the page names the plan.

**Part C: fill the firms' own account limits from payouts.** Start $5,000, V5 order, no Venus beyond one account; after every type is open, keep adding
copies while cash after the purchase >= 2x the fees of all open accounts, up to the published limits (FundingPips $400K, Finotive Pro $600K and Challenge
$600K, FXIFY Pay Later one of each size). Same trades on all copies, bought on different days. Compared with V5 without copies: median and 5% profit at 1, 2, 3 years,
wipe-out share. Stress: each firm stops paying and closes everything after it has paid $25K / $50K / $100K in total. Adopt as the growth plan if
wipe-out is no higher than V5 + 2 points on both pools at +1 point and the 2-year median is >= 1.5x. Copying between own accounts must be allowed on the firm's page.
