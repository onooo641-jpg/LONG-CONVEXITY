# CFDHIDDEN: hidden-cost audit of every $10K account (26 Dec 2026)

Jx: "maybe there's thousands of hidden cost but you missed all of them, for all firms too". **What-if: no pass or fail, no setting changes.** Same settings and seeds as the main table (311-314; FundingPips 871-876), slow times, 57% edge.
Known at each decision as before; costs are taken where they fall (fee at purchase, payout at arrival, trading cost per trade).
- **A** table today. **B realistic:** purchases +2.5% (Malaysian card fee on USD, third-party 1-2.5%), payouts -$10 -2%.
- **C harsh:** purchases +10.5% (card + 8% service tax on foreign digital services), payouts -$10 -3%, and 1 more index point lost on every trade (on top of the 1 point worse and the 57% edge already in the table).
- **Break-even:** on top of B, the extra index points per trade at which profit is zero (steps 0, 2, 4, 6, 8, 10, 12, 16, 20; linear between).
- **Inactivity:** longest time between two trades of the same account (30 days at most firms, AIFO freezes at 21, closes at 30): for each account alone, and for the FundingPips spare (same firm and beside AIFO / Finotive).
Income tax is not modelled: it depends on Jx's income and on LHDN's view.

**Addendum (26 Dec, before running):** the simulators compare the loss limits with the open price loss only; firms count commission and spread too. Part D: same runs as A with the trade's full cost added to its worst open loss (the harsh reading), all 11 accounts, both periods. If profit falls by more than 1% anywhere, the corrected figures replace the table and are repeated.

## Result (26 Dec 2026)
Inactivity: 0 to 0.1% of accounts alone, 3 to 18% with a spare. Part D: -0 to -5.7%; the corrected figures replaced the table, confirmed by a second program. Real costs -2 to -7%, harsh -9 to -26% against the corrected table; all accounts positive. Break-even 8 to 20+ extra points a trade.

**Addendum 2 (26 Dec, before running; Jx: "Any others?"):** what-ifs on the corrected engine, no pass or fail, seeds 321-322, slow, 57% edge, both periods, all 11 accounts.
E1 size rounded down to 0.01 lot at the firms where the simulator does not round, for a contract of 1, 10 or 20 a point (their contract sizes are mostly unknown); E2 one losing trade in five fills 20% of the stop distance beyond the stop; E3 one trading day in ten missed at random (PC, internet, login); E4 all of it together with the "real costs" and contract 20.

## Result, addendum 2 (26 Dec 2026)
Rounding 0 to -5%, one evening in ten missed -6 to -12%, bad stops -5 to -42% (Audacity worst; measured tick slip is 0.88 points on average, 99% 6.2, against about 8.4 on 20% of losers here), all plus real costs -19 to -32%. No account turns negative.

**Addendum 3 (26 Dec, before running; Jx: leaving the rest to the trial is irresponsible):**
F1 the $100K table with the trade's cost inside the loss limits (same seeds as that table; replaces it under the same 1% rule).
F2 limit audit of the settings in use now, $10K and $100K: per trade the planned loss at the stop, the worst open loss with cost, and position / account, separately for challenge and funded, against each firm's written per-trade and margin limits. Any breach of a written limit is a bug: the size is capped at the limit and the figures replaced.
**F2 reading (before running F1/F3):** within the written limits: FundingPips Flex (strikes On Demand only), WSFunded (2.5% counts the planned stop; max 2.4%), Blueberry Prime (excluded from the 1.5% rule, article 14072474), Finotive (30x at $10K, used 12x; 2% funded strike modelled), AIFO (40% margin = 20x). Not in the simulator: FXIFY funded 1% closed + floating loss per day (hard breach), Blueberry Flex 1% live loss (first time closes the trade, second time the account).
**F3:** both added as an immediate loss of the account (for Flex harsher than the rule) from then on.

## Result, addendum 3 (26 Dec 2026)
$100K -0 to -2.3% (Flex -5 / -8.5%); $10K Flex -15.2 / -7.8%, FXIFY -0.2 / -0.1%. Identical on repeat. The spare still passes at both (`cfdalive_limits`). No other size is above a written limit.

**Addendum 4 (26 Dec, before running; Jx: "it was 354k before, now what?"):** card fee 2.5% and $10 + 2% per payout ("B realistic") on the $100K accounts (FXIFY $200K), corrected engine, same seeds as the $100K table; the "A today" column must match that table within 3% per account. No rule changes; only the totals of the ready group are updated.

Result, addendum 4: A matches the table exactly for all 13; card and payout fees take 2.2-3.8%; ready group $299,444 / $283,680. (The addendum was written before the run but pushed together with it.)
