# CFDCOAST (24 Dec 2026): stop trading once a payout is secured; Lucid when the first challenge passes

Jx: ways to earn more with less capital that need no discount or event. Both ideas are permanent changes to how the same accounts are run; list prices everywhere.

## Part A: coast to payday
A funded account pays on fixed days (every 7 to 14 days). Between reaching a payable profit and the pay day the bot keeps trading and can lose it. **Rule Cy:** once the closed profit is at least y% of the account and every other payout condition is met, only tiny trades (counted as zero) until the payout; then normal again. y in 1, 2, 3, 5.
Known at 09:35: yesterday's balance and days. Risk goes down after a profit, never up after a loss.
- **A1 every cycle, per account** (accounts with fixed pay days; FXIFY pays on request, so not applicable): y chosen on 2016-23 (average $/yr at +1), adopted if on 2024-26 $/yr is at least 3% higher and the share of losing histories not higher.
- **A2 first payout only, small start:** the FundingPips account(s) before the plan's first payout coast. Choice per start on 2016-23 seed 1: lowest big loss with first year not lower; adopted per start only if on 2024-26 (mean of seeds 1 and 2) big loss is not higher and first year not lower.
Expected before running: the payout is max(profit, 0), so waiting has value and coasting should cost income in A1; it can only help where the first payout matters more than its size.

## Part B: one Lucid Flex 50K with Z when the first challenge passes
Costs about $80 plus $49 a month, far less than a second CFD account, and trades differently. **Bk:** the trading day after the first FundingPips account is funded, open one Lucid if cash after it still covers k new first challenges (k = 0.5, 1, 2); if not, at the first payout as in CFDPAIR (N = 1). Everything else as N = 1.
Compared with the plan and with N = 1. Same choice and adoption rule as A2, but against N = 1 (Jx has the N = 1 option already). Information for Jx, as Lucid itself is his choice. Known then: the pass, cash and fees.

## Addendum J (written after A and B, before running): both together, information only
C3 (the value used in the bot's 25K and 50K settings files) with N = 1 (one Lucid at the first payout), against the plan, C3 alone and N = 1 alone; both pools, seeds 1 and 2. No new choice is made from it.

## Results (24 Dec), `docs/jx_runs/cfdcoast_{A1,A2,B,J}_20261224.txt`
**A1, every cycle:** my forecast was wrong: coasting does not cost income. At 5% it is between -1% and +5% on 2016-23 and +1% to +6% on 2024-26 at all eight accounts (observation, chosen after looking). By the rule only **WSFunded (5%)** is adopted: 29,060 -> 30,561, losing 1.0 -> 0.5% (re-run identical).
Not switched on in the bot: WSFunded wants 4 trading days per payout, and a paused bot does not count them. For now the gain (5%) is left on the table.
**A2, first payout of a small start: adopted at $500 (any y: the $500 minimum payout is 5% of a 10K account), $1,000 (2%) and $3,000 (3%).** 2024-26, two seeds, big loss / first year: $1,000 31% 13.2K -> 27% 18.5K; $3,000 8.25% 30.6K -> 7% 36.7K. $1,500 fails (first year lower on 2016-23 seed 1), $5,000 fails.
Medians overstate it. Average first year against the plan at 3%: +$2.2K to +3.4K (error about 1.0K) on 2024-26 except $1,000 seed 2 (+1.0K) and $5,000 seed 2 (+1.3K); on 2016-23 -1.2K to +0.8K, i.e. nothing. A control with the same code that never pauses gives the plan's figures.
Likely reason (weak evidence): the 2nd to 5th day after a 5-stop win averaged -0.09 stops on 2016-23 and -0.07 on 2024-26, against +0.05 and +0.13 for all days; error margins 0.10 and 0.16.
**One value is used in the bot files:** 3% at 25K and 50K, 5% at 10K, off at 100K. At $1,000 the rule chose 2%; 3% gives 26.5% 18.1K. The $1,500 start uses the same 50K file although it failed the rule: its big loss was lower on all four runs.
**B, Lucid at the pass:** chosen only at **$5,000**, passes: big loss 2.5% both, first year 52.3K -> 55.2K against Lucid at the first payout. At $1,000 to $3,000 waiting for the first payout is as good or safer.
**J, both together (information):** 2024-26 $1,000 24.5% 27.9K, $1,500 14% 35.7K, $3,000 6% 43.9K, $5,000 2% 55.8K; 2016-23 38% 9.4K, 27% 18.2K, 12.5% 24.0K, 6% 36.1K (plan 37% 6.2K, 29% 13.2K, 12% 21.4K, 6.5% 34.8K). With the pause, one Lucid no longer adds much risk in the older market. At $500 Lucid still hurts (37% against 30.5%).
**Bot v1.30** (`InpPausePct`, default 0): compiles with 0 errors, 0 warnings; harness: 661 trades, 114 paused days, 38 payouts, 0 mistakes; the other harness checks unchanged.
