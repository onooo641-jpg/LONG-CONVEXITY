# Record of the free trial (FundingPips $100K, NDX100, $20 a point per lot)

An execution test only. It says nothing about profit or about payouts being approved.

## Trades
Source: the bot's own log in `FOR_CLAUDE.txt` (MT5's figures). Extra = points lost beyond the planned stop size (spread + slippage); the backtest counts 3.08.

| Date (New York) | Side | Stop size | Lots | Filled | Closed by stop at | Extra | Commission | Result | As the rule says? |
|---|---|---|---|---|---|---|---|---|---|
| 28 Dec | sell | 59.74 | 1.17 | 27,745.32 | 27,807.68 | 2.62 | $0 | -$1,459.22 | yes |
| 29 Dec | buy | 57.96 | 1.20 | 27,901.13 | 27,842.29 | 0.88 | $0 | -$1,412.16 | yes |
| 30 Dec | sell | 57.96 | 1.20 | 27,803.05 (planned 27,809.17, 2 seconds late) | 27,867.42 | 6.41 | $0 | -$1,544.88 | yes, late fill |
| 31 Dec | sell | 58.86 | 1.18 | 27,401.75 | 27,463.63 | 3.02 | $0 | -$1,460.37 | yes; the charts stayed just below the stop |
| 4 Jan | | | | | | | | | |

Average extra 3.23 points. Balance $94,123.37.

## What is recorded, and where
| Item | Where |
|---|---|
| EA settings (entry time, stop, target, risk, account size, news wait) | log line `start`, written by the bot each time it starts; settings file name in `opening_drive_stage.txt`. Both are in `FOR_CLAUDE.txt` |
| Signal: open, 09:35 close, side, median range, stop size, lots, spread | log line `signal` |
| Actual fill, stop, target, lots | log line `entry` |
| Exit reason and price, result with commission and swap, balance | log line `exit` |
| PC awake, MT5 connected | night log in the same file |
| ZIP checksum | `FREEZE_20270102.md` (bot version 1.39). The log does **not** state the version |
| Windows settings before and after | **Not recorded automatically:** two photos by Jx |
| Expected against actual | recomputed after each trade from the log, last column above |
