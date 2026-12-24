# CFDFILL3 (24 Dec 2026): how much worse may real fills be?

Question (Jx): "Real trades filling at worse prices than in the backtest. Verify now." What can be verified without a broker login. Diagnostic: no setting changes.

- **Already in the backtest (2024-26):** every trade replayed on real US100 ticks (Dukascopy) with 1 s delay, entry at ask / bid, stop filled at the first tick beyond it, and on top a cost of 0.0075% of price.
- **A. Measured on those ticks:** spread at entry, entry slip in 1 s, stop slip (`data/public/cfdfills_us100_ticks.csv`, rule OD575, no hold); today's stop distance in points.
- **B. Trades:** average result ÷ risk with x points more cost per round trip, x at today's price (scaled with the index level); the x at which the average trade earns 0. On raw 1-minute bars: entering 1 minute late (far worse than any order delay), stop and target distances kept from the late price.
- **C. Accounts:** the six ready accounts, 100 shuffled histories, x = 0, 1, 2, 3, 5, 10 points in both markets; one in ten full-target winners missed (bot or PC down); half the edge with x = 0, 3, 5 in 2024-26.
- **Reading, fixed now:** safe if the six accounts keep at least 80% of their profit at x = 3 (about twice the measured spread); fragile if they keep less than 60%.
- **Not verified by this:** the spread, slippage and minimum stop distance on FundingPips' own server. Only the free trial shows those.

## Result (24 Dec)
- **Between safe and fragile.** Six accounts keep 76% / 77% at +3 points (2016-23 / 2024-26); +5: 63% / 64%; +10: 35%. Average trade earns 0 at +6.0 / +7.0 points. FundingPips alone keeps 84% / 82% at +3.
- Measured (ticks, 730 trades): spread 1.38 (99%: 1.57, worst 7.5); entry slip +0.71 on average; stop filled 0.88 beyond on average (99%: 6.2, worst 84.6). The model takes 2.24 more points at today's price.
- 1 minute late: +0.120 / +0.220 against +0.159 / +0.209 on bars. One in ten full-target winners missed (losers kept): 64% / 61% of the profit left. A random day off misses losers too, so it costs far less than that.
- Third-party spread snapshot (Prop Firm Match, `prop7_render_cfd79`, Dec 2026): FundingPips 2.4, Finotive 2.0, Blueberry 1.4, BrightFunded 0.9. FTMO, FXIFY, WSFunded, Venus not listed. Time of day unknown.
- Half the edge: 73% at +3, 56% at +5 (2024-26).
- Open: FundingPips' own server (free trial).

## Addendum 2 (24 Dec, before running): is it guaranteed if the firm pays?
Jx asked. FundingPips 1-Step Flex $10K alone, re-bought after each failure, every payout paid. 200 shuffled histories per market; full edge, and the cautious case (half the edge, +1 point). Reported: chance of a first payout within $750 of fees; share of histories in the red after 1 year and at the end (nearly 3 years); typical and bad (1 in 20) result. Descriptive.

**Result, addendum 2:** full edge: first try pays 47-48%, payout within $750 96.5-99%, in the red after 1 year 6.5%, at the end 0%. Half edge +1 point: 36-42%, 95-96%, 12.5%, 1.0-1.5%; first year -553 / 1,504 (2016-23), -493 / 1,425 (2024-26) at 5% / typical.
