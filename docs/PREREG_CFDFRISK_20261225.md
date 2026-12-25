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

## Result (seeds 31-38): FAIL on the strict rule, by $11
Chosen: 1.4%, pause kept. $10K at 57%: $2,285 -> $3,915 (+71%) and $2,373 -> $4,057 (+71%); $25K +56% / +51%. First year, share in the red, days, typical own cash, half edge, full edge and bad stops all as good or better. **One check fails in 2024-26: the bad-case (95%) own cash, $539 -> $550 on the $10K, $1,530 -> $1,620 on the $25K.** If strikes did apply to Bi-Weekly accounts, the profit would be gone (-90% to -105%).

## Addendum A (written after seeing the above, before running): bigger only once ahead
Cause: right after payout 1 a failed account can still cost own money, and bigger trades fail a little sooner.
- **Rule:** until payout 1 today's setting; after it 0.8% with the tiers (CFDTIER); **1.4% only once payouts received minus all fees paid is at least two challenge fees** ($154 on the $10K, $510 on the $25K). The switch stays on. Known in time: both are money already moved.
- Hand-picked after a result, so judged on **fresh seeds 41-46 only**, same checks and same pass bar as stage 2, against the same baseline. No other arm is run.

## Result of Addendum A (seeds 41-46): FAIL, again only on bad-case own cash
Profit $10K +68% / +67%, $25K +51% / +49%; typical own cash, days and first year fine. Bad-case own cash $564 -> $616 and $539 -> $552 ($10K), $1,787 -> $1,837 / same ($25K).

## Addendum B (before running, the last version of this idea): a four-fee cushion
- **Rule:** as Addendum A, but 1.4% starts only once payouts received minus all fees paid is at least **four** challenge fees (**$308** on the $10K, **$1,020** on the $25K). Reason: from there about six failures in a row are needed before own cash goes deeper than it already did. One-way switch, known in time.
- **Fresh seeds 51-56 only**, same checks, same bar, same baseline. If a size fails, it keeps the 0.8% file; no further thresholds are tried.

## Result of Addendum B (seeds 51-56): PASS at $10K, FAIL at $25K
$10K at 57%: $2,298 -> $3,851 (+68%) and $2,416 -> $4,025 (+67%); days 61 / 67 and typical own cash $154 unchanged; bad-case own cash $585 -> $563 and $539 -> $539; first year typical $2,006 -> $3,199 and $2,046 -> $3,261. $25K +49% / +49% but bad-case own cash +$1 / +$4: keeps the 0.8% file. **Adopted for $10K only** (`fundingpips10k_funded_once_300_ahead.set`).
Third threshold tried on this idea; the profit gain was +64% to +71% in every version, only the cash check moved. If FundingPips applied strikes to Bi-Weekly accounts the profit falls 84-88%, so the instruction is to go back to 0.8% at the first warning.
Not verified live: the lot step, the terminal's margin, and that no strike appears on a Bi-Weekly account.
