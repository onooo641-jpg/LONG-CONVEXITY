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
