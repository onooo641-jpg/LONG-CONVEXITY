# WINRATE (29 Dec 2026): what if fewer trades win? (information only, no pass or fail)

**Question (Jx):** what if it isn't 2 in 10 but 1 in 10 or 1 in 15.
- **Part 1, history:** share of trades that close above zero, by year and in the worst stretch of 60, 125 and 250 trades in a row; average win and loss in stops. Full trades, no shrinking.
- **Part 2, plan C at FundingPips $10K, $154:** the plan's 57% trade table, with randomly chosen winners turned into full stops until the win rate is 17.5, 15, 12.5, 10 and 6.7% (winners keep their size; a different draw per seed). Both periods, slow payouts, seeds 2061-2063. Shown: chance of a payout, average after a year, long-run profit a year.
- **Command:** `COSTLIM=1 uv run python -u -W ignore -m scripts.winrate_20261229`

## Result (29 Dec 2026)
History: 2,780 trades, 19.6% win, every year 16 to 22%; worst 60 in a row 8.3%, worst 125 13.6%, worst 250 15.6%. Plan C on $154: payout chance 74 / 88% at the plan's table, 63 / 73% at 17.5%, 45 / 44% at 15%, 34 / 26% at 12.5%, 21 / 18% at 10%, 4 / 5% at 1 in 15. The average after a year reaches zero at about 10 to 12% wins. `docs/jx_runs/winrate_20261229.txt`.

**Added on Jx's question (29 Dec), same method and seeds, information only:** 17% and 16%. `COSTLIM=1 uv run python -u -W ignore -m scripts.winrate_20261229 .17 .16`
Result: 17%: chance 60.5 / 67.5%, year 1 $1,853 / $1,692, long run 3,356 / 3,083. 16%: 55.5 / 66.2%, $1,367 / $1,685, 2,719 / 2,988. 300 histories per cell and one draw of removed winners per seed, so gaps of several points are noise.
