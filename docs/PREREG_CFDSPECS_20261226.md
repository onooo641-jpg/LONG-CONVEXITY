# CFDSPECS (26 Dec 2026): contract size, limits and real spread from the firms' own published test logins

Jx: "Go verify what you need first for all the firms."
- **Source:** read-only MT5 logins that Audacity (knowledge-center/general), WSFunded (home page) and Blueberry (help article 17059938) publish so that anyone can look at instruments and spreads. Read from those pages at run time; login and password are not stored or printed. Nothing is traded. If a server refuses the connection, that firm stays as it is.
- **Read:** every Nasdaq symbol's contract size, volume step/min/max, stop distance, tick value, currency, account leverage and margin for one lot; commission if the test account's own history shows an index trade.
- **Real spread:** ticks since 3 Nov 2026 (one clock regime). The 09:30 New York minute is found from the jump in tick volume, not assumed. Median, mean, 90% and worst spread at 09:36:00 and 09:36-09:41, and 10:00-15:55.
- **The bot's trade on those ticks:** signal 09:30-09:36, entry on the first tick from 09:36:00 at the buy/sell price, stop .125 x median range of 20 days, target 8, out 15:55, both sides of the quote. Compared day by day with the paper log (10-23 Dec). Days are too few to say anything about the edge.
- **Consequences, fixed now:** spread at 09:36 up to 4 points = as modelled or better; 4-6 = rerun that firm at the measured spread; over 6 = that firm is paused. Audacity: contract size 10 or more keeps it, 1 = out.
- Prices are not saved in the repository, only summaries.
Command: `.github/workflows/mt5_specs.yml` (`scripts/mt5_specs_20261226.py`)

**After run 1 (before any spread was seen):** Audacity connected: TECH100 contract size **10**, lots 0.01 to 10 per order, so it stays in. Its price history was refused as one big request; now asked week by week. WSFunded's published login is refused by its server: left as it is. BrightFunded also publishes a "demo/spread" login (help article 10855521): added. FundingPips bans VPS, so its spread test account is not used from here.

**After run 2 (still no spread seen):** the 09:30 minute was looked for in tick volume and landed on 02:00 server time. Now: the whole-hour shift where the first five minutes' price range jumps most against the ten minutes before (tested on our NQ bars: 3.4x at the right hour, 1.3x at the next).

**Result (run 3, 51944990155):**
- **Audacity:** TECH100 contract size 10, lots 0.01 to 10 per order. 38 days since 3 Nov: spread at 09:36:00 median 2.20, 90% 2.30, worst 2.40; 09:36-09:41 worst 2.60. Up to 4 points = as modelled (model: 0.0075% = 2.1 points + 1 point worse). Stops filled worse by 0.89 median, 1.25 mean, 4.02 worst. The bot on those ticks: +27.1 stops in 38 days, 26% winners. Same side as the paper log on all 10 days (10-23 Dec): +11.6 against +16.7; the gap is mostly 23 Dec, when the stop (61.4 against 65.2 points) was hit first. Contract size and spread keep it in; commission 1 point now in its figures (`scripts/audacity_com_20261226.py`, repeated identically): $10K 3,656 / 4,157, $100K 19,712 / 25,677 (16-23 / 24-26). Commission-free rows reproduce the old table exactly.
- **Blueberry, BrightFunded:** their terminals never opened a connection in runs 2 and 3 (IPC timeout, no network line in the log). Left as they are; no third try.
- **WSFunded:** its published login is refused by its server. Left as it is.
- **Published measurements (not registered beforehand, information only):** propspread.com weekly dataset (CC BY 4.0, credit Prop Spread), NAS100, average points: FundingPips 1.62 (10 Aug), 1.61 (17 Aug), 3.05 (14 Sep); FTMO 1.55 mean of three weeks. Later weeks are withheld by the site as not reliable. Last quotes on 26 Dec, market closed: FundingPips 2.60, FTMO 1.45, FXIFY 1.10 + $6 a lot. All-day averages, not 09:36.
- FundingPips' own help page: free trial 14 days a phase, only 2 Step Standard or Pro, MT5, server FundingPips-Trial.
