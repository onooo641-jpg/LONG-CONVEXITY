# CALM (1 Jan 2027): a small, calm second trade outside the bot's hours, for the first year

**Question (Jx):** more money, sooner, with less own cash, in the first year of plan C and of the ten other $10K accounts, nothing worse.

**Why this is new.** SECONDVALUE asked how good a second trade with the bot's own shape (1 win in 5, 8 stops) must be; at full size it lowers the chance of a payout. For a challenge with a fixed floor and target the chance depends on average / variance. The bot has about 0.047 per % of account; any trade with a positive average has more than that once it is small and calm enough. So a modest edge with many small wins can help chance, speed and money together. All second trades so far were openings, breakouts or an all-hours search (CFDNIGHT) whose bar of t 3.0 on seven years even the bot's own trade does not reach (t 0.6 to 1.0 there).
**Already seen:** CFDNIGHT's grid contained "long only after a down day" at every half hour; only "nothing reached t 3.0 on 2010-19" was printed. No rule on the close's place in the day's range was ever tested here. The published night drift of 02:00-03:00 is NOT tested: the New York Fed (July 2026) finds it gone since 2021.

**Trades (published rules, no search).** Times New York. All inputs are bars that closed before the entry minute.
- **A, weak close, Nasdaq.** Pagonidis (2013) "The IBS effect"; re-checked by Quantpedia for 2013-26 (buy side alive, sell side dead). IBS = (close - low) / (high - low) of the 09:30-16:00 session. Buy if IBS < 0.20, at the open of the 18:06 bar the same evening (Friday's signal: Sunday evening, so no weekend is held and no night fee is due, because the day changes at 17:00).
  - **Primary: out at the open of the 09:25 bar** of the next session, before the bot's own trade; stop 0.5 M (M = the bot's 20-day median range).
  - Shown next to it, not choosable unless the primary passes: IBS < 0.10; out at 15:55; stop 1.0 M.
- **B, gold at night.** Blose, Gondhalekar and Kort (2018) and others: gold earns outside New York hours and loses inside them. Buy at 18:05, out at 09:25, Sunday to Thursday evenings, stop 1.0% of price. Only data here: the gold token PAXG (Binance 5-minute, from 2020-09). **B can only be killed by this test, never passed;** it would then need real gold futures bars.

**Costs, round trip:** A 2.5 bp of price (about 7 points at 28,000; FundingPips' day spread is 1.0, the evening one is unknown); harsh 5 bp. B 1.5 bp, harsh 3 bp. A stop is filled at the stop or at the bar's open if that is worse.

**Stage 1, does it exist (kill only).**
- A goes on if: net average above 0 with t >= 1.65 on 2010-06..2019-12; above 0 on 2020-01..2026-10; t >= 2.5 on both together; the weak-close nights beat all other nights by t >= 1.65 (otherwise it is only the rising market); above 0 also on at least two of S&P, Dow and Russell; still above 0 at harsh cost; correlation with the bot's trade of the next morning under 0.3.
- B goes on if: net above 0 in 2020-09..2023-12 and in 2024-01..2026-10; t >= 1.65 on both together; night better than the New York part (09:30-17:00).
**Stage 2, accounts (only survivors).** All eleven $10K accounts, corrected engine, $154 at plan C, two tries elsewhere. The night trade keeps 57% of its measured average (like the bot). Risk of the night trade 1.0% of the account when the bot risks 1.4%, in proportion otherwise; if it loses, the bot's trade that day is cut so that both together with 20% slip stay inside the daily limit. 2016-23 first (kill only, FINESTOP's stage 1 rule: money at least 3% higher, share paid not lower, middle day not later, own cash not higher), then fresh draws in 2016-23 and 2024-26, slow and quick payouts, full edge and a 10% weaker bot: PASS only if nothing is worse in any cell and the average gain is at least 3%. Seeds 3071-3078.
**Before use:** replay on 1-minute bars, FundingPips' own evening spread read on Jx's PC, rule check per firm (nothing open at the firm's daily close), bot version, PC awake at 7:05 am Malaysia.
**If nothing passes:** closed; no other thresholds, hours or markets.

| Decision | Known when |
|---|---|
| Buy tonight | 16:00 close of the session, 2 hours earlier |
| Stop, size | the 20 earlier ranges, the balance |
| Out | clock or stop |
| Bot's size next morning | the night trade's closed result |

Commands: `uv run python -W ignore scripts/calm_20270101.py bars NQ|ES|YM|RTY`, `... a1`, `... b1` -> `docs/jx_runs/calm_s1_20270101.txt`

## Results of stage 1 (1 Jan 2027, `docs/jx_runs/calm_s1_20270101.txt`)
- **A KILLED:** 2010-19 -0.7 bp a night (t -0.20), 2020-26 +9.9 bp (t +1.88), all t +1.57; not better than the other nights by enough (t 1.58). The version with a wider stop and out at 15:55 looked better (t +2.99 over all years, +1.25 in 2010-19), but it was not the one chosen in advance, and with 37 trades a year it could add at most about 4 to 8% to the bot's yearly gain. Closed.
- **B KILLED:** gold at night -5.6 bp in 2020-23 (t -2.51), +7.5 bp in 2024-26. Closed.

## Amendment 1 (written before running): a calm trade on the mornings when the bot is idle
**How good must it be?** `scripts/calmvalue_20270101.py` (made-up trades, no market): one trade on every messy morning on which plan C makes none (first challenges, funded account), winning or losing one stop, same risk as the bot. First-year money 2016-23 / 2024-26: average 0.00 after haircut -8 / -20%, +0.05 +2 / -7%, +0.10 (57% wins) +14 / +4%, +0.15 (59% wins) +23 / +12%; at half the risk +0.10 gives +6 / +3%. So at least +0.10 stops after the 57% haircut, about **+0.18 measured**.
**Why not done before:** messy mornings were only tried with breakouts and the bot's 1-to-8 shape (CFDCLEAN2, CFDNOISE, OTHERIX); CFDNIGHT took every day and no targets; no fade was ever tried on them.
**Screen, kill only.** Nasdaq, S&P, Dow (2010-06..2026-10) and Russell (2017-07..), only mornings on which the Nasdaq's clean score at 09:36 is under 0.5.
- Side, each both ways: move 09:30-09:36; move since 09:30; gap from yesterday's 16:00; 08:30-09:30; the night 18:00-09:30; yesterday 09:30-16:00; the 30 minutes before the entry; yesterday's close in the top or bottom fifth of its range (against it); always buy / always sell.
- Entry at the open of 09:36, 10:00, 10:30, 11:00, 12:00, 13:30 or 15:00. Out at 12:00 (entries before 11:30) or 15:55. Stop 0.25 M or 0.5 M, target equal to the stop or none. A bar that touches both counts as the stop; a stop is filled at the open if that is worse. Cost 1.1 bp of price a trade (the 3.08 points of the bot).
- About 800 settings a market. **Goes on if** 2010-19 averages at least +0.15 stops with t >= 3.0 **and** 2020-26 at least +0.10 with t >= 2.0 and both 2020-23 and 2024-26 above 0. By luck alone fewer than 0.1 settings do that. Russell alone cannot go on (too short).
- Survivors: account test with fresh draws as in stage 2 above, side and size from bars that closed before the entry.
Command: `uv run python -W ignore scripts/calm_20270101.py idle NQ|ES|YM|RTY` -> `docs/jx_runs/calm_idle_20270101.txt`

## Result of amendment 1 (1 Jan 2027, `docs/jx_runs/calm_idle_20270101.txt`): KILLED
3,168 settings on four indices, none with t >= 3.0 in 2010-19. Best average on the Nasdaq +0.10 before the haircut (needed +0.18); of the five best of each index 2010-19, 14 of 20 lost money in 2020-26 and the other 6 were flat (t under 0.7). (Corrected on 1 January, evening: this line first said 16 of 20.) Closed: no calm trade on the idle mornings.

## Amendment 2 (written before running): one index against another
A position long one index and short another of the same size does not depend on the market's direction, so it would be independent of the bot and possible on every day. Never tested for the CFD accounts.
- Pairs: Nasdaq-S&P, Nasdaq-Dow (2010-06..), Nasdaq-Russell and S&P-Russell (2017-07.., cannot go on alone). Price of a pair = log(first) - log(second), on one-minute closes. Range and M of the pair as for an index (20-day median of its 09:30-15:55 range).
- Same sides, entries, exits, stops and targets as amendment 1, measured on the pair; stops and targets are seen and filled at the minute's close. Cost 2.2 bp (two legs of 1.1). Once on all mornings, once on the bot's idle mornings. About 1,600 settings a pair.
- Extra shape: the bot's own idea on the pair, 09:36, side of the pair's first 6 minutes when that move is clean (at least half of its range), stop 0.125 M, target 1 M, out 15:55. Goes on with at least +0.35 and t >= 3.0 in 2010-19 and +0.20, t >= 2.0 in 2020-26.
- Bars otherwise as amendment 1 (+0.15 / t 3.0, then +0.10 / t 2.0, both halves above 0).
Command: `uv run python -W ignore scripts/calm_20270101.py pair NQ ES` -> `docs/jx_runs/calm_pair_20270101.txt`

## Result of amendment 2 (1 Jan 2027, `docs/jx_runs/calm_pair_20270101.txt`): KILLED
6,352 settings, 1,588 each on Nasdaq-S&P, Nasdaq-Dow, Nasdaq-Russell and S&P-Russell: none with t >= 3 in 2010-19, at most 1% of them positive in both periods, and the best averages of 2010-19 (-0.019 / +0.041 / +0.145 / +0.181, all weak) turned negative later where they were highest. The bot's own idea on a pair, every morning, 2010-19 / 2020-26: -0.129 / +0.001, +0.030 / +0.140, +0.141 / +0.021, -0.247 / -0.132 stops. No pair trade.

## Description, no test: the same risk shared across all indices that are clean on that morning (`docs/jx_runs/basket_20270101.txt`)
A smaller average in every period (2010-15 +0.222 -> +0.119, 2016-23 +0.326 -> +0.215, 2024-26 +0.555 -> +0.420 stops) and no better ratio of average to spread. An account would pass more slowly, not more safely. Nothing registered.

**CALM is closed in all its parts: no second, calmer trade helps.**
