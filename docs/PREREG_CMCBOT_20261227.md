# CMCBOT: the opening-drive bot for CMC Funded (Match-Trader Trader API), 27 Dec 2026

Jx: "Buidl it now". No new trading rule: a port of `mt5/OpeningDriveScaled.mq5` v1.38 with the settings the CMC figures already use
(`firms_rules_20261225.setup()`: entry 09:36 New York, stop 0.125 x median of the 20 previous 09:30-15:55 ranges, target 8 x stop, flat 15:56, no 60 s hold,
size cap 20 x the account, no pause).

| | $10K | $100K |
|---|---|---|
| Challenge (10% target, 3 trading days) | 2% on clean mornings; messy mornings 1.5% only from +5%, else no trade | 1.3% |
| Funded, before CMC ever paid | 0.75%, every morning | same |
| Funded, after | 1.25%, clean mornings only | same |

Clean = opening move at least half of the 09:30-09:35 range. Left out: the 0.1% trade on a messy first funded morning (CMC's 48 hours run without a trade).

Sources: Trader API pages (app.theneo.io/match-trade/trader-api, read 27 Dec), CMC terms 7.10, Payout Policy 4.2, Programme Rules (days and daily loss from 00:00 UTC; 70% / 50% of equity x leverage).

## Known at each decision
| Decision | Inputs | Known at |
|---|---|---|
| stop distance | 1-minute candles of the 20 previous days | the evening before |
| direction, clean | candles 09:30..09:35, all closed | 09:36:00 (waits until the 09:35 candle is final) |
| size | balance, stage, contract size, leverage, stop distance | 09:36 |
| stop, target | bid (buy) or ask (sell) at the order | 09:36 |
| exit | the platform at stop or target; the bot at 15:56 or 12:55 on early closes | then |

## Tests (all must hold)
**A. Replay.** The real bot code against a stand-in for the API that plays NQ 1-minute bars (bid = bar, spread 1.6) in simulated time, 2024-01..2026-10, every weekday, one $10K account after another
(challenge, funded, paid). Reference = `forward_cfd.od_setups` / `leg`. Every day the settings allow: same side, stop distance within 0.01, same exit kind, result within 0.02 points after the spread,
size = the formula rounded down, never two trades a day, never a position after 15:57 (13:00 on early closes), never a candle that is still forming. **0 differences** (each one found is a bug to fix, not to excuse).
**B. Faults.** Order sent but the answer lost; 429; 500 / 503; 401; restart at any minute; stop missing on the position; wrong contract size; spread over 6; bot started late; PC clock 40 s wrong; stop refused; close refused five times; holiday; candle 2 s late.
Required: at most one position, never without a stop for more than a few seconds, closed on time, or no trade and a plain message.
**C. Windows.** START from the ZIP on a Windows machine, against the stand-in over HTTP: installs, checks, trades one day, tasks registered.

**What this cannot show:** CMC's real symbol name, contract size, candle depth and fills. So: no money before the check on a real CMC login (its free trial, if that has API access) and 3 clean trades.

## Two corrections to the CMC figures (rules read again today, adopted whatever they do)
1. The fee comes back when the challenge is passed, also if no payout ever follows (Payout Policy 2.1-2.5: confirmed within 2 business days, then the card's own time). The model paid it with the first payout only. Slow: pass + 2 + 5 business days; quick: 1 + 2.
2. The smallest request is $50 of our share = $62.50 of profit (4.2); the model used $50 of profit.
Report 2016-23 and 2024-26, slow and quick, 57% edge, same seeds as the table, before and after. Repeat once.
