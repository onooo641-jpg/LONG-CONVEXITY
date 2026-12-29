# TWOTRIES (29 Dec 2026): trade-size rules that know there are only two tries, all eleven $10K accounts

**Question (Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too").** Plan C = FundingPips $10K: 1.4%, challenge on clean mornings only until the first payout, two tries, $154.

**New?** Every fitted size rule so far (CFDSTATE, CFDBEST, CFDFEWFEES, CFDALL10, CFDFUND, CFDTRY) assumed that each failed account is bought again and judged average profit or own cash. CFD154, FPCHANCE, FP93 and FIRSTCLEAN used two tries but only fixed sizes. Not tested: a rule by **balance, clean/messy and which try it is**, fitted for exactly two tries; and in plan C the challenge size **after** the first payout (C keeps 1.4%, the table plan has 1.7%).
Not repeated: other stops, targets, entries, filters, second trades, bigger or more accounts, other FundingPips products (all failed).

**Known at each decision (09:36 New York):** balance, clean/messy, first or second try, challenge or funded, days to the request date. Nothing later.
**Data and costs:** as CFDSTATE: the bot's US100 trades, 57% edge plus 1 point worse, trade cost inside the loss limits, official slow times, list prices, $15 per payout under $500. Budget = two fees (FXIFY: two times $5 + $79). "Year 1" = average money after 365 days with that budget, nothing bought beyond it.

**Stage 0, the limit (exact calculation on the 2016-23 trades).** The best possible rule until the first payout: any risk from 0 to the largest one in use or allowed at that firm (FundingPips 1.65%, Finotive 1.65%, the rest 2.4%, Blueberry Flex and FXIFY their present one), any target of 2 to 8 stops, by try, balance, clean/messy, day of the year and days to the request, for the highest year-1 money. After the first payout the money goes on as in the present plan (measured in the simulator). The rule and the present plan are both replayed on 20,000 random years of the same trades. An account goes on only if the limit is at least **5%** above the plan in year-1 money. The limit is fitted on the same trades, so it is too high rather than too low.
**Stage 1, a rule the bot can follow** (its present inputs: four balance bands x clean/messy; funded risk below and above the start): fitted on 2016-23 random years for the highest year-1 money with chance, typical day and first payout not worse than now; one table for both tries, or one for each try. Then the real simulator, 2016-23, seeds 2061-2064. Goes on if nothing is worse (chance -1 point allowed for noise, typical day, year 1, long run) and year 1 is at least +3%, or 5 days sooner, or +3 points of chance.
**Stage 2**, seeds 2071-2076, both markets, slow and quick, 57% edge; full edge and bad stops for year 1 -1%. PASS = in no cell worse (same tolerance; long run at most -0.5%, first payout at most -5%) and on average over the cells year 1 at least +4%, or 5 days sooner, or +4 points of chance.
**Part C, FundingPips after the first payout:** challenge 1.55 / 1.7 / 1.8% every morning instead of 1.4%. Nothing before the first payout changes. Stage 1 (seeds 2061-2064, 2016-23): highest long run with year 1 not lower. Stage 2 (2071-2076, both markets, slow and quick): PASS = year 1 and long run not lower in any cell and long run at least +2% on average.
Never more risk in a lower balance band than in a higher one of the same kind of morning. No follow-up on a failure.

Commands: `COSTLIM=1 uv run python -u -m scripts.twotries_20261229 limit | fit | s1 | s2 | after`

## Stage 0 result (29 Dec 2026)
The calculation equals 20,000 random years of the same rule within 2% at every account (Audacity 4%). Year-1 money with two tries, 2016-23, now -> best possible challenge rule (funded account as now) -> best possible rule anywhere:
FundingPips plan C 2,741 -> +1.5% -> +8.4%; Finotive 1,632 -> +20% -> +29%; Blueberry Prime 1,507 -> +20% -> +45%; Blueberry Flex 404 -> +17% -> +38%; WSFunded 1,109 -> +26% -> +33%; BrightFunded 675 -> +45% -> +54%; FTMO 1,200 -> +16% -> +18%; AIFO 2,085 -> +8% -> +18%; CMC 1,046 -> +8% -> +18%; Audacity 1,143 -> +21% -> +27%; FXIFY +0% -> +0.3%: **FXIFY closed, ten go on.** Plan C's challenge is already near the best; its room is in the funded weeks before the first payout, by taking a much smaller first payout ($85 instead of $460), which the rule above does not allow.

## Amendment 1 (written before stage 1)
The "typical day" is taken among the paid only. A rule that rescues accounts which fail today adds late payouts and moves that day back although nobody waits longer than now. So "not slower" is judged on everybody: the share of **all** histories already paid by day 30, 45, 60, 90, 120 and 180 may not be lower than now by more than 1 point at any of these days (fit: 0.3 point). The typical day stays in every table. For the fit a compiled copy of the random-year simulator is used; it must give the same numbers as the Python one.

## Amendment 2, part D: close the trade once the first payout is safe (written before running)
**Why again.** CFDLOCK (25 Dec) found this 7 to 9 days sooner with +2% profit at FundingPips and failed only on the bad-case own cash at quick official times and on full-edge profit. With exactly two tries own cash cannot pass the budget, so the question is new; it is a fourth look at the same lever and gets fresh histories. At the other ten accounts it was never tested. Stage 0 also points here: the best rule anywhere takes the first payout as soon as it is allowed.
**Rule, only until the first payout ever:** on the funded account the trade is closed when closed balance + open profit reaches the lock; after that no trade until the payout date; on that date ask before trading. Known live: balance, open profit, clock. Same path model as CFDLOCK (1-minute bars, news windows waited out, 3% of hits elsewhere pay nothing).
**Arms.** Lock 1.2, 2, 3, 4% of the account (at least the firm's smallest request + 0.2%), funded risk until then x 0.6 / 0.8 / 1 of today's (FundingPips 1.4%). FundingPips baseline = plan C; the others = today's settings with two tries. Also shown: baseline with "ask before trading".
**Judged on all histories, not only the paid ones:** average money (payouts minus fees) and share paid by day 60, 90, 120, 180, 270, 365. The first payout gets smaller with a low lock; it is shown and Jx decides, but the money at every date may not be lower.
**Stage 1** (2016-23, seeds 2061-2064, slow): average money at each date not lower than now by more than $10, share paid at each date not lower by more than 1 point, long run at least -0.5%; and year 1 at least +3% or the typical day at least 5 sooner. Pick the highest year 1. **Stage 2** (2071-2076, both markets, slow and quick, 57%): the same limits in every cell, year 1 not lower in any cell, and on average year 1 +4% or 5 days sooner or +4 points of chance; full edge and bad stops: year 1 at least -1%.
A pass needs a bot change (the challenge already closes at a level), an MT5 replay and the settings files.

## Part C result (29 Dec): FAIL
FundingPips challenge size after the first payout, stage 1 (seeds 2061-2064, 2016-23): 1.55 / 1.7 / 1.8% instead of 1.4% change the long run by +0.3 / +0.4 / -0.0% and year 1 by +0.6 / +1.6 / -0.7%. The bar was +2%. 1.4% stays.

## Part D at FundingPips, stage 1: FAIL
Closing the trade at 1.2 to 4% until the first payout: 3 to 9 points more histories get paid, but the first payout shrinks from $453 to $81-305 and the average money is lower at every date (year 1 -4.6 to -8.8%). The big winners carry the edge. Asking before trading alone: year 1 -1.4%. No follow-up there.

## Amendment 3 (written before stage 1 of the tables)
A seed holds 200 histories, so stage 1 would measure the share paid by a date with an error of about 1 point, as large as the limit itself. Therefore chance, speed, first payout and year-1 money are measured on 4,000 one-year histories per cell (the same shuffles, cut after 53 weeks, seeds as registered, the same draws for both rules); the long run stays on the registered full-length histories. Limits per cell unchanged: at most 1 point fewer paid by day 30, 45, 60, 90, 120, 180 and 365, first payout at most -5%, year 1 not lower, long run at most -0.5%. Candidates per account: one table; one table per try; each of them also with a fitted funded size and pause until the first payout.

## Amendment 4, part E: Blueberry's cheaper second try (written before running)
Blueberry's price list (help article 15285827, read from the saved page): each account can be reset once within 7 days of the breach: **phase 1 at 30% off ($78 instead of $112 on Prime 10K, $108 instead of $155 on Flex 10K)**, phase 2 at the normal price, a funded account at twice the price. The present rule skips the phase 1 reset because it uses up the only reset, which pays off later in the long run (25 Dec). With money for exactly two tries that reason is weaker.
**Rule:** until the first payout ever, a challenge lost in phase 1 is reset at 30% off if the account has not been reset yet; everything else as now. Known at the decision: the stage in which the account was lost.
**Measured** on 4,000 one-year histories per cell plus the registered full-length seeds, budget two list prices as now, present sizes. Stage 1: seeds 2061-2064, 2016-23, slow. Stage 2: 2071-2076, both markets, slow and quick. **PASS:** in every cell nobody paid later (1 point), year 1 not lower, long run at least -0.5%, and the money paid in before the first payout lower on average.

## Stage 1 of the tables (29 Dec; seeds 2061-2064, 2016-23, 4,000 one-year histories; `docs/jx_runs/twotries_stage1_20261229.txt`)
Picked for stage 2 by the rule: FundingPips "each try" (58 instead of 63 days), Finotive "each try" (+3.0%), Blueberry Prime "each try" (+5.0%), WSFunded "each try + funded" (+9.7%), BrightFunded "each try" (+15.7%), AIFO "each try" (+3.8%), Audacity "one table + funded" (+15.4%).
**Closed:** FTMO (best +1.1%), Blueberry Flex (the version with +6.1% pays slightly fewer by day 120).
**CMC is repeated:** the test counted its fee refund at the pass as the first payout. Fixed before looking at any other version; the same mistake was in CMC's money curve, so its limit and fit are repeated too.

## Part E, stage 1: FAIL
Blueberry's 30% cheaper reset lowers the money paid in before the first payout (middle case Prime $224 -> $190, Flex $310 -> $264), but the reset account can't be reset again later: long run -1.1% / -2.3%, Prime's year 1 -1.6%. Not adopted. It stays an option for somebody short of $34 / $47.

## Stage 2 of the tables: FAIL at every account (29 Dec; seeds 2071-2076, both markets, slow and quick; `docs/jx_runs/twotries_stage2_20261229.txt`)
| Account | Version | Year 1 | Typical day | Paid within a year | Long run | What it missed |
|---|---|---|---|---|---|---|
| FundingPips | each try | +0.0% | 5 days sooner | -1.0 point | +0.1% | fewer paid in the end, year 1 -0.1 / -0.5% in two cells |
| Finotive | each try | +0.0% | +1 | +0.6 | -0.6% | nothing left on 2024-26 |
| Blueberry Prime | each try | +2.8% | +2 | +1.4 | -1.5% | long run |
| WSFunded | each try + funded | +5.0% | +3 | +3.4 | -1.6% | long run, paid by day 45-90 |
| BrightFunded | each try | **+15.1%** | +4 | **+5.3** | -0.7% | long run (-1.8% in one cell), first payout -5.1% in one cell |
| AIFO | each try | +1.1% | 0 | +0.3 | -0.2% | lower on 2024-26 |
| Audacity | one table + funded | **+29.1%** | 18 days later | **+11.5** | -4.1% | long run, two points fewer paid by day 45-60 |
**CMC, repeated with its fee refund counted correctly:** the best rule gives +0.3%: closed.
**Reading:** the present sizes are already close to the best for the first two tries. Where the first year gains (BrightFunded, Audacity), it is bought with fewer dollars later or a later first payout, so by the rule neither replaces today's setting. Both may be shown to Jx as a choice for exactly two tries, like "clean mornings until the first payout" was.

## Part D, the other ten accounts: FAIL everywhere (29 Dec; `docs/jx_runs/twotries_lock1_20261229.txt`)
Closing the trade once the first payout is safe (1.2 / 2 / 3 / 4%, risk x0.6 / 0.8 / 1) gets more accounts paid at most firms (AIFO 56 -> 64% in a year, Blueberry Prime 42 -> 48%, WSFunded 47 -> 52%), but the first payout shrinks (AIFO $359 -> $81, Prime $425 -> $225) and the first year or the long run falls. No version meets the rule at any account.

