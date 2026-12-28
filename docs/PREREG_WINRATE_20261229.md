# WINRATE (29 Dec 2026): what if fewer trades win? (information only, no pass or fail)

**Question (Jx):** what if it isn't 2 in 10 but 1 in 10 or 1 in 15.
- **Part 1, history:** share of trades that close above zero, by year and in the worst stretch of 60, 125 and 250 trades in a row; average win and loss in stops. Full trades, no shrinking.
- **Part 2, plan C at FundingPips $10K, $154:** the plan's 57% trade table, with randomly chosen winners turned into full stops until the win rate is 17.5, 15, 12.5, 10 and 6.7% (winners keep their size; a different draw per seed). Both periods, slow payouts, seeds 2061-2063. Shown: chance of a payout, average after a year, long-run profit a year.
- **Command:** `COSTLIM=1 uv run python -u -W ignore -m scripts.winrate_20261229`
