# CFDAGREE (25 Dec 2026): skip the weak opening signals on one FundingPips $10K

Jx: more profit, faster payout, no more capital, one $10K account. Skipping a trade needs no extra size (nothing for the firms' size rules, which killed CFDREGIME) and no cash. Already tested and not repeated: skipping by size of the opening move, volatility, gap size, trend-day share (CFDTREND). **New: does something else confirm the move?**

**Known at the signal (all from bars that end by 09:36 New York, before the entry):**
- a ES, b YM, c RTY moved the same way from 09:30 to the end of the 09:35 bar; d at least two of the three; e all three
- f NQ's move 08:30-09:30 in the same direction; g opposite
- h overnight move (previous 15:55 close to 09:30 open) in the same direction; i opposite
- j clean move: |close - open| at least half of the high-low range of 09:30-09:36; k at least 0.7
- l the last minute (09:35 bar) moves in the trade's direction
- m NQ's move, in units of its own 20-day median range, larger than ES's in its units
- n volume 09:30-09:36 at least its median over the previous 20 days
Rule: take the trade only if the condition holds, in every phase. 14 rules.

**Data:** the bot's own trade table (US100 trades of the plan), NQ/ES/YM/RTY 1-minute futures bars for the conditions; 57% edge, 1 point worse, all official rules (as CFDMORE after the news-wait fix). A real bot would read US500/US30/US2000 on the same MT5.

**Stage 1 (2016-23 only), kill only:** (i) raw result per trade in units of the stop: taken minus skipped trades with t > 2.0, and positive in both 2016-19 and 2020-23; (ii) account simulator, seeds 701-703: profit at least +5%, typical days, typical and bad-case own cash not higher, first year not lower, red at most +1 point. With 14 tries about 0.3 false passes are expected at t > 2 with both halves, so stage 2 is what counts.
**Stage 2 (at most the two best by profit), seeds 711-722, both markets, slow and quick:** same checks at 57% everywhere, profit +5% in both markets at slow, not lower at quick; full edge and bad stops not lower than -1%. 2024-26 is looked at here for the first time for these conditions.
A pass then needs bot code, a replay on MT5 and a check that the CFD prices give the same yes/no as the futures.
