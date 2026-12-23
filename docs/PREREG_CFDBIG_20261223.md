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

**Details fixed before running A and B.** A: if the account is past the target but still lacks profitable days (Finotive, Blueberry), that day's take-profit is +0.55% of
the account. A2: with the lock on, the challenge risk is chosen again from the CFDBOOT grid on 2016-23 at +1 point (60 histories, top 3 on 200); the funded risk stays. Same adoption bar as A.
B: checked every 90 days from the first funded trade on the profit of that window; limits and trades scale together; a lost account starts again at base size.

**Part D (written before running it; Venus A result seen): profitable-day finisher, funded phase.** FXIFY pays after 7 days of >= +0.5% (and 2.5% profit), Blueberry
after 3 such days per 14-day cycle. When the funded balance above the start is >= X of the account and profitable days are still missing, that day's take-profit is +0.55%
of the account (order fixed at entry from the known balance and day count); otherwise the normal trade. X in {0, 1.25%, 2.5%, 4%, 6%} (FXIFY), {0, 1%, 2%} (Blueberry), and finisher
risk per trade in {the funded risk, 1.5x it within the firm cap}. Chosen on 2016-23 at +1 point (60 histories, top 3 on 200), with A's result switched on if A passes. Adoption bar as A.

**Results so far and correction (before Part C).** Part 0: size-by-state policies are dead at FundingPips, Finotive (both) and Blueberry (ceiling 1.02-1.08x); Venus 1.25x (its own size increase
is already on hold). Part A passes everywhere, A2 fails the cash clause at Venus (2016-23 $3,600 vs $3,150) and Blueberry. Part D fails at both firms (<= 1.04x choosing pool, < 1.0x confirming pool).
Found while checking: on 1-minute bars (to 2023) the best price of a stopped trade included the whole minute of the stop. Fixed (`cfdbig_mfe`): 113 of 2,990 trades change; 2024-26 uses ticks and
is unaffected. Final figures for A use the strict best price AND need the price to go 1 point beyond the order. FundingPips: 2% is better on paper, but the firm asks for about 1% per idea, so
its challenge stays at 1.5% (1.0% shown). A separate simple simulator (`cfdbig_check`) must agree on the pass rate gain on the real 2016-26 history.

**Part C result and Addendum E (written before E).** With one Venus account the copy plan passes its bar (wipe-out 4% vs 3% and 2% vs 0%; 2-year median 2.3x / 2.7x) but that needs one firm to pay
$0.8-1.1M. If each firm stops paying at $25K or $50K, copies earn LESS than one account each (more fees at firms about to stop) and only win from about $100K per firm. Without Venus the wipe-out is 3 points
higher on 2016-23. So copies from the start are NOT adopted. E: no Venus; a firm gets copies only after it has already paid at least $10K / $20K in total (known at that moment).
Adopt if, on both pools at +1 point: wipe-out <= one-each + 1 point; 2.8-year median >= 0.97x one-each when firms stop at $50K; and >= 1.5x when they do not stop.

**Addendum E result: FAIL.** When firms stop at $50K the 2.8-year median is 0.83-0.86x of one account each (bar 0.97x); wipe-out passes only with the $20K gate. Copies stay a later choice for a firm that has
already paid a lot; worth about 3x only if firms go on paying hundreds of thousands. How much each firm really pays matters more than the number of accounts.

**Final Part A result (strict best price, 1 point beyond the order; repeat identical; `cfdbig_final`): ADOPTED.** 24-26 +0 / 24-26 +1 / 16-23 +1, vs current: FundingPips 1.5% 1.09x / 1.10x / 1.15x; FXIFY (challenge 1.5%) 1.12x / 1.12x / 1.28x;
Venus 1.0% 1.08x / 1.10x / 1.16x; Finotive 1-Phase (challenge 2%) 1.49x / 1.54x / 1.81x; Finotive Pro 2% 1.37x / 1.40x / 1.59x; Blueberry 0.75% 1.12x / 1.13x / 1.32x. Six accounts together: $183.9K -> $224.5K/yr (1.22x).
The separate simulator agrees: pass rates +2 to +12 points (Blueberry +2, Finotive Pro +12) and faster passes.
Part B: Venus' published scaling plan adds 1.12-1.16x on top on 2024-26 (not counted: payouts unproven); Blueberry +0-1%; FXIFY +2-3% (eligibility unread). Part D: FAIL.

**Correction found by the MT5 harness (same day).** With one profitable day still missing and the balance a few cents short of the target, the rule took a near-zero profit that did not count as a profitable day, and could
repeat it for days. Rule now: while a profitable day is missing, the take-profit is at least +0.55%. Affects only firms with a 3-day rule (Finotive both, Blueberry); bot, engine, separate simulator and all runs redone.
After the fix (all runs twice, identical): Finotive 1-Phase $41,444, Pro $58,588, Blueberry $17,279; six accounts $224,481/yr. MT5 harness: target-close account equal to a separate Python account on 726 of 729 days (99.59%, bar
98%; the 3 misses follow one near-tie on 2026-05-11); the normal modes are unchanged (99.7-99.9%). EA v1.29 compiles with 0 errors and 0 warnings.
