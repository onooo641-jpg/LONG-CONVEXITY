# Jx's folder: read only this

Everything you need is in this folder. The rest of the repo is working space for Claude and the GitHub bots: tests,
simulations, raw data and logs. You never need to open it.

| # | Page | What it answers |
|---|---|---|
| 1 | [Dashboard](1_DASHBOARD.md) | What works, how much it makes, the checks before real money, and what is waiting on you |
| 2 | [Bot setup](2_BOT_SETUP.md) | How to install the CFD bot in MT5, and the settings for each firm |
| 3 | [All firms, one account each](3_ALL_FIRMS_ONE_ACCOUNT.md) | Profit, cash needed and first payout for every firm that passes |
| 4 | [What failed](4_WHAT_FAILED.md) | Everything that was tested and didn't work, and why |
| 5 | [Questions to check](5_QUESTIONS_TO_CHECK.md) | The few facts only you can find out |
| 5b | [Repo map](5_REPO_MAP.md) | What the other folders are, if you ever want to check a number |
| 6 | [Daily log](6_DAILY_LOG.md) | What we did each day, what worked and what failed |
| 7 | [Older results](7_OLDER_RESULTS.md) | The old long dashboard. Its figures are out of date |

**For your PC, one download:** [`OpeningDriveBot.zip`](OpeningDriveBot.zip). Unpack it and double-click START.bat ([steps](2_BOT_SETUP.md)).

**See the bot's trade on TradingView:** [`TRADINGVIEW_SCRIPT.txt`](TRADINGVIEW_SCRIPT.txt). It draws the entry, stop and target by itself ([steps](2_BOT_SETUP.md#see-the-trade-on-tradingview-optional-29-dec)).

**CMC only (optional, later):** [`CmcBot.zip`](CmcBot.zip) ([steps](2_BOT_SETUP.md#cmc-its-own-bot-27-dec)).

**The same files one by one (not needed with the ZIP).** They stay in `mt5/` because the GitHub jobs build and test them from there:
- [`OpeningDriveScaled.mq5`](../mt5/OpeningDriveScaled.mq5): the bot (v1.39).
- [`early_close_2026_27.csv`](../mt5/early_close_2026_27.csv): US half-days. Put it in `MQL5\Files`.

These pages are kept up to date after every result.
