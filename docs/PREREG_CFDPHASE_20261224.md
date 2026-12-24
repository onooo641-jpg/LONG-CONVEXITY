# CFDPHASE (24 Dec 2026): a different stop for the challenge and for the funded account

Jx: at least 10% more profit, no more capital, no slower payout.

**Why it could work (written before running):** FundingPips' funded index leverage is 1:5 (official). With today's stop (0.125 x range, about 0.14% of price) a 0.9% risk needs 6.4x, so the funded account is always cut to 5x and really risks about 0.7%. With a wider stop the position stays the same size but is stopped out less often. In the challenge (1:20) the cap does not bind and a tighter stop could be better. Earlier tests used one stop for both phases (CFDCOST2).

- **Second change, funded only (NH):** profits closed within 5 minutes of high-impact news are deducted. The bot takes its target away 09:55-10:05 New York and puts it back at 10:05 (closing at once if the price is beyond it); the stop stays. The model counts every day as a 10:00 news day, which is an upper bound for the loss avoided.
- **Model correction in every arm, not counted as a gain:** the news rule applies to funded accounts only (official: "no restrictions" in the evaluation). The old model also cut challenge winners.
- **Data and costs:** NQ 1-minute bars for every arm; 0.0075% cost, 1 point worse fills, stop slip in points as seen on ticks (the same points for every stop width); stop first when one bar holds both. FundingPips $10K, 2% limit, $77. Winners x the factor that gives today's bot 66% of its edge, the same factor in every arm.
- **Grid.** Step 1, funded: stop 0.10 / 0.125 / 0.15 / 0.20 / 0.25, target distance 1.0 or 1.5 x range, NH off or on; risk 0.9%, cap 5x. Step 2, challenge, given step 1: stop 0.075 / 0.10 / 0.125 / 0.15 / 0.20, risk 1.2 / 1.5 / 1.8%, target 1.0 x range, cap 20x.
- **Choice on 2016-23, shuffle seed 1 only:** highest profit a year among arms whose median days to payout, 95% fees to a payout and share paid within $750 are not worse than today's bot.
- **Confirmation (the chosen arm only):** 2016-23 with fresh shuffles (seeds 5, 6) and 2024-26 (seeds 1, 5, 6). **PASS if in both markets:** profit a year at least 10% higher; median days to payout not longer; fees to a payout in 95% not higher; typical out-of-pocket not higher; and at the full edge profit also higher.
- Known in time: phase, stop width and clock times are known before the entry. If it passes it still needs a tick check and an EA change before use.

## Result: FAIL
Chosen: funded target 1.5 x range with the target held off 09:55-10:05, challenge stop 0.075. 2016-23 fresh shuffles +45%, 2024-26 +1%. The wider target lost in 2024-26 at every stop width. No setting changed.
