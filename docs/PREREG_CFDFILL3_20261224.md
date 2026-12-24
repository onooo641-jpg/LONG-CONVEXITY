# CFDFILL3 (24 Dec 2026): how much worse may real fills be?

Question (Jx): "Real trades filling at worse prices than in the backtest. Verify now." What can be verified without a broker login. Diagnostic: no setting changes.

- **Already in the backtest (2024-26):** every trade replayed on real US100 ticks (Dukascopy) with 1 s delay, entry at ask / bid, stop filled at the first tick beyond it, and on top a cost of 0.0075% of price.
- **A. Measured on those ticks:** spread at entry, entry slip in 1 s, stop slip (`data/public/cfdfills_us100_ticks.csv`, rule OD575, no hold); today's stop distance in points.
- **B. Trades:** average result ÷ risk with x points more cost per round trip, x at today's price (scaled with the index level); the x at which the average trade earns 0. On raw 1-minute bars: entering 1 minute late (far worse than any order delay), stop and target distances kept from the late price.
- **C. Accounts:** the six ready accounts, 100 shuffled histories, x = 0, 1, 2, 3, 5, 10 points in both markets; one in ten full-target winners missed (bot or PC down); half the edge with x = 0, 3, 5 in 2024-26.
- **Reading, fixed now:** safe if the six accounts keep at least 80% of their profit at x = 3 (about twice the measured spread); fragile if they keep less than 60%.
- **Not verified by this:** the spread, slippage and minimum stop distance on FundingPips' own server. Only the free trial shows those.
