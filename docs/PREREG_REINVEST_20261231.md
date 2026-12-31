# REINVEST (31 Dec 2026): payouts above all fees take the same trade in an own small account

**Question (Jx, "think outside of the box"):** more money in the first year of plan C and of the ten other $10K accounts, without more own cash, a later payout or a worse typical year.
**Idea.** Every test so far changed the prop account. The payouts themselves lie idle. ROISENSE (30 Dec) showed the same clean-morning trades on own money at about 30% / 49% a year. Here only money that is already earned is used: what is left of all payouts after all fees and a reserve of $154 for the next two fees.
**Not a second prop account** (Jx wants one). Same direction as the prop account, never opposite.

**Rule.** After every payout: own account gets (all payouts so far - all fees so far - $154 - net deposits so far), if above zero. It trades every clean morning after the money has arrived, side, entry, stop, target and close as the bot, risk r of its equity on that morning: r = 1.1%, 2%, 3%. No size after losses beyond that (the size falls with the equity). Later fees are paid from the reserve; nothing is taken out before day 365. 1% is lost on every deposit and 1% of the equity at the end.
**Known at each decision:** payouts received, fees paid, equity, clean score at 09:36.
**Costs, two cases.** *Normal*: as the bot's table (spread 0.0075%, 1 point worse, measured slip), any size. *IBKR*: 0.01% of the value and at least $1 per order, spread 3.7 points instead of 2.1, whole units of $1 a point, no trade if one unit risks more than r x 1.25, margin 5%.
**Data.** The simulators' own trades and histories, 57% edge, $154 at plan C, two tries elsewhere.
**Pass, per account and r, normal costs:** in all four cells (2016-23, 2024-26; slow, quick) first-year average at least +5%, typical year not lower, share below zero not higher, the 25% point not more than 2% lower; with winners 10% smaller the average not lower. Fresh seeds 2971-2978 (plan C, 4,000 histories), 2971-2974 (others, 2,000). Smallest r that passes is the one named; IBKR figures and the no-edge case are shown next to it.
**Even with a PASS it is an option, not part of the plan:** it needs a broker that takes Malaysians legally, and it puts earned money at risk. Gate for use: a named broker with checked licence and costs, and the free trial's trades in line with the backtest.
