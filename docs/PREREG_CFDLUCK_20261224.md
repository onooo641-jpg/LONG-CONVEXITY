# CFDLUCK (24 Dec 2026): is the CFD profit luck, and what is inherent?

Question (Jx): how do we know the profit isn't luck; is anything consistent or inherent? Diagnostic at the current settings: nothing is chosen or tuned.

- **Data:** the bot's trades 2016-01..2026-10 (US100 ticks from 2024, NQ bars before) and the same days with the opposite direction (bars), `finpro_20261223.load()`. Cost 0.0075% of price.
- **A. The trades alone** (result ÷ risk per trade): average, t value, each year, share of winners, without the 20 best trades, opposite direction, and 10,000 coin-flip histories (one coin per day): how often a coin does as well.
- **B. The accounts** (6 ready accounts without a warning, 200 shuffled histories per market, engine and settings of `allfirms_20261223`): (1) real direction on bars, (2) a coin decides the direction every day (new coins in each history),
  (3) zero edge: the real trades with winners shrunk so the average trade after costs is exactly 0 over the pool. Reported: average profit a year, share of losing histories.
- **Reading, fixed now:** profit left in (3) = inherent in the account rules (loss limited to the fee). (2) minus (3) = the trade shape (small stop, big target, one trade a day on US100). (1) minus (2) = the direction signal.
  "Direction signal proven" only if a coin does as well in at most 5% of histories in A, in **both** 2016-23 and 2024-26. The trade edge is "shown" only if the t value is at least 2 in both.
- Known in time: the direction is the first five minutes' move, coins are drawn without looking at results. Limits: the settings were chosen on 2016-23 after many trials, so 2016-23 flatters; only 2024-26 and untouched markets are out of sample.
