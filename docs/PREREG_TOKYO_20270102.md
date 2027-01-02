# TOKYO (2 Jan 2027): the bot's trade at the Tokyo stock open, clean mornings only, as a second trade a day

**Question (Jx: "I found no way to get paid sooner or to need less than $154. There probably is").** Can a second market shorten the wait for the first payout without less money, a lower chance or more own cash?

**Where the days go** (`scripts/wheredays_20270102.py parts`, description): if the first account pays, 52 to 56 days = 23 to 25 in the challenge + 27 after the pass (review 4 working days, 14-day clock, payment 5 working days, all FundingPips' official slowest times). If the second account pays, 40 to 45 more days are lost in the failed one. The waits after the pass are fixed. What is left is the challenge: the plan trades about 11 mornings a month, and each one is one draw. More draws of the same quality are the only thing that makes it faster without more risk per trade.

## Why Tokyo, and why is it new
- CFDOPEN2 (21 Dec) ran the bot's rule on DAX, FTSE and Nikkei at their own opens on **all** mornings and killed all three on costs. The clean-morning filter was found on 25 December (CFDAGREE) and never used there (`grep -i clean docs/PREREG_CFDOPEN2_20261221.md`: nothing).
- Its saved trades (`data/public/cfdopen2_trades.csv`), looked at today: before costs DAX -0.02, FTSE +0.02, **Nikkei +0.18 stops a trade** (2,209 trades 2018-26, t 3.1; 2018-23 +0.19, 2024-26 +0.16), about the Nasdaq's figure on all mornings. Costs took 0.3 stops in 2018-19, 0.13 in 2025, 0.05 in 2026 (Dukascopy's spread).
- So the Nikkei is one of three markets, picked after seeing its average. The split into clean and messy mornings has **not** been looked at on any of them.
- FundingPips offers JP225 (official page, 1:20 leverage like the other indices). Its daily loss limit starts anew at 21:00 UTC in summer, 22:00 in winter: the Tokyo trade (00:06 UTC) is the first of the day, the Nasdaq trade the second, and both share the limit.

**Search gate:** new (above); access: same accounts, JP225 at FundingPips, other firms to be read; payer: as the Nasdaq bot; arithmetic (made-up trades, `scripts/tokyobar_20270102.py`, 480 histories a cell): at +0.20 stops after costs the typical first payout comes at day 45 to 50 instead of 64 to 67 with 11 to 32% more money, at +0.10 money is level and the chance 7 points lower; data: Dukascopy one-minute bid and ask, `datafeed.dukascopy.com` is on Jx's approved list; replay: decision table below.

## Rule (nothing is tuned; the bot's rule with Tokyo's clock)
- Open 09:00 Tokyo (00:00 UTC, 8:00am Malaysia, all year). Side = close of the 09:05 bar against the open of the 09:00 bar. Clean = that move / (high - low of the bars 09:00 to 09:05) at least 0.5.
- Entry 09:06 open. Stop S = 0.125 x median of the last 20 sessions' ranges 09:00-14:54. Target 8 S. Flat at the close of the 14:54 bar. Stop before target inside a bar; a gap through the stop fills at the open of that bar.
- Bars are bid prices; cost is taken on top, once per trade.
**Known at each decision:** side, clean score and S at 09:06 from closed bars; sizes from the closed balance and the day's closed result.

**Costs, all shown:** (a) 1.5 basis points of the price (about 8 points at 55,000), the main case until FundingPips' own JP225 spread has been measured; (b) Dukascopy's real spread of that minute (the larger of entry and exit, at least 0.75 bp); (c) 1, 2 and 3 bp.

## Stage 1, per trade (kill only)
Data 2018-2026 (the source has no full sessions before). Goes on if clean mornings at cost (a): average at least +0.15 stops, t at least 2.0, 2018-21 and 2022-26 both above zero, and clean better than messy. Shown next to it: messy, all, each year, win rate, 8-stop hits, cost (b) and (c), the Nasdaq on the same dates.

## Stage 2, the accounts
Real pairs of the same date (Tokyo trade, then Nasdaq trade), plan C with today's rules, winners shortened so that 57% of the measured edge is left, as on the Nasdaq. Both trades share the daily limit: after a loss the second trade gets what is left of the limit / 1.7, none under 0.3%.
Sizes until the first payout: 1.1, 1.25, 1.4% in the challenge x 1.1, 1.4% on the funded account x Tokyo at 1 or 0.7 of it; after it today's sizes (Tokyo with the same factor). 12 arms, chosen on 2018-23 (seeds 3181-3184): the earliest average payout day among those with money, chance (-0.5 points allowed), years below zero and own cash not worse.
**PASS** on fresh seeds (3185-3192), 2018-23 and 2024-26, slow and quick: first-year average and typical money not lower, share paid not lower (-0.5 points), own cash average not higher (+1%), below zero not higher (+0.5 points) and the first payout at least 5 days sooner (average and typical) in every cell; with 3 bp costs and with 40% of the measured edge money and chance not below today's.
**Stage 3:** the ten other $10K accounts the same way with their own daily limits (only where the firm offers a Nikkei CFD).
**Stage 4, before any use:** FundingPips' real JP225 spread and contract from the trial's MT5, bot code, day-by-day replay against the simulator, and the morning question for Jx (the PC must be able to trade at 8:06am and close by 1:54pm).
If stage 1 fails: closed, no other filter, hour, stop or target on this market.

## Amendment 1 (2 Jan, 02:40 UTC, before any clean score was computed)
The price server answers only about 15 files (days) a minute, and the 2,209 results of the unfiltered trade are already in `data/public/cfdopen2_trades.csv` (same rule, same entry, same costs (b)). Only the clean score of each morning is missing. So the days are downloaded in this order: one winner and one loser of the unfiltered trade in turn, each in random order (seed 1), then the remaining losers.
- This changes only the order of the download, not the trades: every day is counted with the weight 1 / (share of its group downloaded so far), so the estimate of the average of clean mornings is unbiased at any moment.
- **Pilot (kill only), after 400 days (200 winners, 200 losers):** stop if the weighted average of clean mornings at cost (a) is below 0.00 stops. Nothing may pass here.
- **Stage 1 as registered** once all winners and at least as many losers are there (weights as above; t from 2,000 bootstrap draws of days inside each group), confirmed on all days before stage 2.
- Found while checking the first 23 files (prices only): the saved trades enter at the close of the 09:05 bar, not at the open of the 09:06 bar (the same moment, one tick apart, 2 to 5 points either way). Stage 1 uses them as they are; the accounts of stage 2 use results recomputed from the bars with the registered entry.

## Result (2 Jan 2027): stage 1 FAIL, closed
422 of 424 winners and 774 of 1,785 losers (`tokyo_s1_20270102.txt`; pilot with 202 / 304: clean +0.051, went on). Clean mornings at 1.5 bp: **+0.024 stops (t 0.3)**, asked for +0.15 and t 2.0; 2018-21 +0.073, 2022-26 -0.013; messy mornings are not worse (+0.078). At Dukascopy's real spread -0.067. The clean rule, which carries the Nasdaq trade, means nothing in Tokyo. No other filter, hour, stop or target on this market. The remaining losing days were not downloaded: with the weights used they cannot lift the average to the mark.
