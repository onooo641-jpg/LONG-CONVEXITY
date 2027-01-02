# DASHBOARD: start here (updated 2 January 2027)

**Status:** nothing trades real money yet. The FundingPips free trial is running. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results and details](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, $154 at most
Clean mornings only until the first payout. After that, new challenges trade every morning. The PC switches by itself.

| | 2016-23 | 2024-26 |
|---|---|---|
| Chance of a payout within a year, before the $154 is gone | **71%** | **88%** |
| If it comes, the day by which half of those have arrived | 67 (59 if FundingPips is quick) | 63 (57) |
| If it comes, typical amount (the transfer takes about $20 of it) | $515 ($459) | $460 ($420) |
| If it comes, 8 of 10 first payouts are between, after the transfer | $180 and $780 | $200 and $770 |
| Paid by day 45 / 60 / 90 / 120 | 21 / 32 / 50 / 61% | 23 / 43 / 64 / 76% |
| Money after a year, average, after card and payout fees (years without a payout count as a loss) | **$2,868** | **$3,934** |
| Below zero after a year | 30% | 12% |
| Later years, failed accounts bought again, before card and payout fees | $5,058 a year | $5,578 a year |

**You need $129 to $145:** about $62 for the first try with a 20% code (or $77), and $68 only if it fails and you reset within 7 days. That second payment is needed in 53 / 34 of 100 cases. Your card's dollar fee adds $1 to $4. If both tries fail, stop: a third one only if [your four conditions](#if-both-tries-fail) are met.

**Chance to pass the challenge** (2016-23 / 2024-26): first try 63 / 77 in 100, with both tries 87 / 96 in 100. Passing isn't a payout yet: 71 / 88 in 100 are paid within a year.

**The plans side by side, same test (2 January):** 2016-23 / 2024-26. Small differences from the table above are chance (other random histories).

| Until the first payout | Own money, most | Paid by day 60 | Paid by day 90 | Paid within a year | First year, average | First year below zero |
|---|---|---|---|---|---|---|
| **Plan C: clean mornings, two tries (yours)** | **$154** | 34 / 42% | 52 / 65% | 73 / 90% | $2,902 / $4,199 | 29 / 10% |
| Every morning, two tries | $154 | 46 / 49% | 58 / 67% | 63 / 75% | $2,668 / $3,698 | 38 / 25% |
| Plan C plus a third try if both fail | $232 | 34 / 42% | 53 / 66% | 86 / 97% | $3,287 / $4,422 | 16 / 3% |
| Every morning, buying again each time | about $660 | 47 / 50% | 67 / 71% | 98 / 100% | $3,758 / $4,609 | 4 / 1% |

With $154, plan C earns the most and pays most often. No plan gets most accounts paid within 60 days.

**How often it trades:** of 365 days, about 257 have a trade by the bot's rule, and 128 of those are clean mornings (121 to 135 in each year from 2016 to 2025). In your first year the bot typically trades on **116 / 102 days** (129 / 119 if FundingPips is quick), because it also waits during reviews and payouts. Until you ask for the first payout it's typically only 18 / 16 trades. If both tries fail, it stops after about 31 / 35.

### Projection from 1 January 2027 ($154 at most, after card and payout fees)
| Total by | $10K only, average | **After one year bigger at Audacity (new)**, average | The same, typical | Chance of ending below zero |
|---|---|---|---|---|
| 1 January 2028 | $2,868 / $3,934 | $2,868 / $3,934 | $2,776 / $4,065 | 30% / 12% |
| 1 January 2029 | $6,776 / $9,350 | **$23,701 / $36,735** | $9,587 / $31,732 | 30% / 12% |
| 1 January 2030 | $10,828 / $14,825 | **$59,210 / $90,666** | $50,981 / $91,048 | 30% / 12% |

First figure: a market like 2016-23, second: like 2024-26. "Below zero" means both tries failed: you lose about $148 and stop. Backtest, 57% of the edge. The 2029 and 2030 figures count on Audacity paying a $100K account 5 to 6 times a year, typically $8,000 to $10,000 each time and now and then over $20,000. Nobody can promise that.

### How long until RM10,000 a month? (31 Dec)
From the first $154, with one account that grows after one year. RM10,000 is about $2,400 at RM4.17. "Reached" means half a year with that much a month on average, after fees.

| After one year you grow at | Reached within 2 years | Within 3 years | Middle case |
|---|---|---|---|
| Audacity, full size | 44% / 65% | 64% / 86% | 27 / 21 months |
| Audacity, half the trade size | 26% / 32% | 50% / 66% | 36 / 30 months |
| FundingPips | 18% / 20% | 44% / 48% | over 3 years |

- **In the first year: never.** The average is about $180 to $410 a month.
- **It isn't a salary.** Even in the third year only 36-42% / 62-66% of the half years at Audacity reach it. Accounts fail and start again.
- One of the open points is whether Audacity accepts trades that big ([details](#new-on-30-december-a-better-second-year)).

### What changes later, and when
**The PC does this by itself.** It shows what to do in `BOT STATUS.txt` and, if you switch it on, on your phone ([how](2_BOT_SETUP.md)).

| When | What changes | Who does it |
|---|---|---|
| You buy the account | Challenge settings, 1.4% risk, clean mornings only until your first payout | PC, after you log in to it in MT5 |
| While the challenge runs | Open Hata Malaysia, then Hata Global, and add your bank, so the first payout can reach you ([steps](2_BOT_SETUP.md#get-paid-prepare-this-before-the-first-payout-30-dec)) | You. Claude reminds you |
| You pass | On FundingPips' dashboard, the same day: ID check if still open, sign the emailed agreement, then at status **New** click **Set Reward Cycle: Bi-Weekly 80%**. Without that click the account can't trade | You. The PC tells you (new) |
| Funded account is open | Funded settings, 1.4% risk, clean mornings only | PC, after you log in to the funded account in MT5. Do it the same day |
| 14 days after the first funded trade, then 14 days after each payout | Ask for the payout if there is at least $100 of profit | You. The PC tells you the day (new) |
| First payout is booked | 1.1% risk. New challenges trade every morning again | PC |
| Payouts are $308 more than all fees | **1.55% risk (new, was 1.4%)** | PC |
| Account fails in the first 300 days and at least $500 of your payouts is left | **Your choice (new):** the $25K for $255, or another $10K ([figures](#new-on-31-december-a-choice-once-youve-been-paid)) | PC tells you: don't press Reset yet, ask Claude |
| Account fails later in the year while $616 or more ahead | The $111 account (3% daily limit) | PC tells you; ask Claude before you buy |
| Two tries fail without a payout | Stop, your $154 is used. Then [decide about a third one](#if-both-tries-fail) | PC tells you |
| One year after the first purchase, and the account fails | Buy the next one at **Audacity** (2-Step): $25K at $1,755 ahead, $50K at $2,961, $100K at $4,941 | PC tells you; ask Claude before you buy |
| December 2027 | New half-day calendar for 2028 | PC tells you; Claude makes it |

Only you can buy, reset, log in and press the payout button. How FundingPips books a payout in MT5 is not confirmed yet: if the money has arrived and `BOT STATUS.txt` still says "before the first payout", double-click START once.

## New on 2 January: paid sooner, or with less than $154?
**Nothing I could prove, so no setting changed.** I ran eight new tests on your plan ([what failed](4_WHAT_FAILED.md)).

**Where the days go** (typical, if the first account pays):

| | 2016-23 | 2024-26 | Can it be shorter? |
|---|---|---|---|
| Passing the challenge | 23 | 25 | Bigger trades pass sooner, but fail more often |
| FundingPips' ID check and contract | about 6 | about 6 | Do the ID check right after paying |
| First funded trade until the first request | 14 | 14 | No, that's FundingPips' rule |
| Until the money is with you | about 7 | about 7 | Up to FundingPips |

So about half of the time is FundingPips' own: 27 days, or 20 if it's quick. If the first try fails, 40 to 45 days are lost.

**The closest idea: take the first payout early.** On the funded account the bot closes a winner at +5% and starts no new trade once there is 1% of profit. After the payout it trades 1.55%.

| Against your plan today | Market like 2016-23 | Like 2024-26 |
|---|---|---|
| Half of all accounts are paid (never paid counts too) | **7 days sooner** | **4 days sooner** |
| Paid within a year | 3.1 more in 100 | 0.96 more in 100 |
| First year, average | +3.3% | +0.7% |
| Own cash, average | $1.60 less | $0.30 less |
| First payout, typical, after the transfer | $382 instead of $463 | $382 instead of $432 |

**It isn't in use, because it missed two of the limits I set before the test.** Both were close: in a market like 2024-26 it got 0.96 more accounts in 100 paid (I asked for 1), and with 3% badly filled stops it earned 1.1% less there (I allowed 1%). It would only matter after you pass the challenge, so there's nothing to decide now.

**Own cash:** the most it can take stays $154. With a 20% code it's about $63 on the day you buy, and about $69 more only if the first try fails: $133 together, card fee included.

## New on 1 January: slightly bigger trades once you're $308 ahead
**Your plan earns about 3% / 5% more in the first year, and nothing else changes.** Once payouts are $308 more than all fees, the bot risks 1.55% a trade instead of 1.4%. The PC switches by itself, and it's already in the new ZIP.

| Your first year | Before | **Now** |
|---|---|---|
| Average | $2,779 / $3,732 | **$2,868 / $3,934** |
| Typical | $2,744 / $3,887 | **$2,776 / $4,065** |
| Chance of a payout, its day, own cash | as above | the same |

- **Checked** in both kinds of market, with slow and quick payouts, smaller wins and badly filled stops: 2% to 6% more on average every time. The years below zero stayed the same (29.5% -> 29.4% / 11.0% -> 11.0% in 16,000 random draws each). A second run gave the same figures.
- **It was my third version of this idea,** so I kept it small. 1.65% earned up to 8% more on average, but 1 to 2 more years in 100 ended below zero.
- **The ten other $10K accounts gain 1% to 4%,** because their second try is FundingPips.
- **FundingPips' guideline is 1% a trade.** Your plan was above it before too. Its page says that "does not close the account". If a warning ever comes, tell me the same day.
- **Not found: a faster first payout or less own cash** ([what failed](4_WHAT_FAILED.md)).
- "Before" was $2,804 / $3,742 on this page until today. The difference is chance: this table uses four times as many random draws. Tables further down that are dated 29 or 30 December and name your plan were mostly not measured again, so your plan now earns a little more than they show.

## New on 31 December: a choice once you've been paid
**Nothing to do now, and nothing changes before your first payout.** If the account fails after that and at least **$500 of your payouts is left** after all fees, the next account can be FundingPips' **$25K for $255** (the one with the 3% daily limit) instead of another $10K. Payouts pay for it, not your pocket.

| Your first year | As planned | **With the $25K step** |
|---|---|---|
| Average | $2,908 / $3,959 | **$3,840 / $5,009** |
| Typical | $2,732 / $4,041 | **$3,029 / $4,876** |
| Below zero after a year | 29% / 13% | 29% / 13% |
| First payout, own cash | as in the table above | the same |
| Typical, if the bot's wins are 10% smaller | $1,447 / $2,849 | $1,362 / $3,422 |
| After three years, with the growth at Audacity, average | $59,238 / $89,886 | $61,058 / $91,756 |

- **I'd take it.** But it missed my strictest check by a little: in the weakest case the typical year is $85 lower. And 29% / 28% of the years end worse than planned, typically by $381 / $269. So it isn't counted in the plan's figures, and you decide when it happens. ("As planned" differs a little from the other tables because these are other random draws.)
- **Only in the first 300 days after buying.** From day 270 on, only payouts may pay for a new account.
- **The bigger step, $50K for $353, is not my advice.** It earns more in the first year ($5,342 / $6,401), but nothing extra after three years, and in the weakest case the typical year drops to $99.
- **Your PC speaks up at the right moment:** "Do NOT press Reset yet, ask Claude first". The two settings files are ready.
- **The ten other $10K accounts gain the same way:** +22% to +63% on average, first payout and own cash unchanged ([table](3_ALL_FIRMS_ONE_ACCOUNT.md#the-25k-step-at-the-ten-other-accounts-31-dec)).
- **Not found this time: a faster first payout or less own cash.** I read all 321 bigger accounts that $154 can buy, and tested a trade on the 8:30 news ([what failed](4_WHAT_FAILED.md)).

## New on 30 December: your first year
**Your plan stays as it is, and it still earns the most in the first year of all eleven accounts for the money you put in.** No other setting or firm I tried on 30 and 31 December (624 $10K accounts and 321 bigger ones) is a usable improvement before your first payout ([what failed](4_WHAT_FAILED.md)). What does count is a PC that runs every evening, and clicking on time:

| If this goes wrong | Money in the first year |
|---|---|
| 1 evening in 10 without the bot (PC off or logged out, no internet) | 10% to 11% less, and the first payout about 4 days later |
| Every payout asked for 1 day late | about 2% less |
| 3 days late | 5% to 6% less |
| A week late | 9% to 13% less |

**So the PC now tells you, on the day:** when to ask for a payout (from $100 of profit; before, it only spoke up at $300), and what to click after you pass. One click was missing on these pages: a new funded account can't trade until you press **Set Reward Cycle: Bi-Weekly 80%**. You get this with the ZIP you download again on the day you buy.

**And how the payout reaches you: a cheaper way is now confirmed.** My figures take $10 + 2% off every payout and let it arrive after 5 working days, FundingPips' slowest time. Your plan, first year:

| Payout route | Money in the first year | Typical day of the first payout |
|---|---|---|
| As counted (before the change of 1 January) | $2,815 / $3,736 | 64 |
| **USDT to Hata, then your bank** | **+$40 to +$116 (+1.3% to +3.6%)** | 64 |
| Normal card, slowest case (8 working days) | -2.1% / -1.6% | 67 |
| Only by bank: wait until the payout is $500 | +0.6% / +1.1% | 72 / 77 |

Any route: if the money is there after 2 working days instead of 5, another +2.1% / +1.3% and day 59.

**What to do:** open Hata Malaysia and Hata Global while the challenge runs ([steps](2_BOT_SETUP.md#get-paid-prepare-this-before-the-first-payout-30-dec)). About half of the first payouts are under $500, and those can't go to a bank. With Hata you don't have to wait for $500. FundingPips doesn't publish what it takes off a crypto payout; the lower end assumes $5.

**The ten others gain the same way,** +1.0% to +4.4% in the first year, where the firm pays in a coin Hata takes. Confirmed on the firms' own pages: BrightFunded and Blueberry (both accounts). WSFunded, FTMO and AIFO pay in crypto too, the network shows at the request; AIFO only if you bought in crypto. Audacity and Finotive don't name the coin. CMC pays the sending cost itself on at least one route. FXIFY pays Malaysia through Rise.

**The mirror (the other side of every trade): no.** It wins 81% of the evenings but still loses money, because each loss is 8 times a win. One try passes 0% to 1% of the challenges, and only 6% to 9% if the bot's edge were completely gone. Your bot passes 63% / 77%.

**For the ten other accounts there is one good rule: if the first one fails, make the second one FundingPips.** Money for two tries with $10 to spare, all fees counted. Left: both tries there. Right: the second one at FundingPips.

| First account at | Own money | Paid by day 90 | Paid within a year | Average after a year | Below zero |
|---|---|---|---|---|---|
| AIFO | $172 -> $170 | 51% / 60% -> 56% / 64% | 54% / 65% -> **66% / 79%** | $2,344 / $3,465 -> **$2,769 / $3,877** | 52% / 38% -> 39% / 23% |
| CMC | $315 -> $242 | 53% / 60% -> 55% / 63% | 54% / 60% -> **66% / 81%** | $2,522 / $3,106 -> **$2,814 / $3,675** | 57% / 52% -> 39% / 26% |
| Audacity | $172 -> $170 | 43% / 47% -> 52% / 61% | 43% / 47% -> **62% / 74%** | $2,103 / $2,845 -> **$2,631 / $3,804** | 62% / 56% -> 42% / 29% |
| FTMO | $211 -> $189 | 37% / 35% -> 45% / 44% | 59% / 70% -> **68% / 81%** | $2,056 / $2,678 -> **$2,475 / $3,320** | 46% / 32% -> 36% / 20% |
| Finotive | $235 -> $202 | 53% / 59% -> 57% / 66% | 53% / 60% -> **64% / 78%** | $1,701 / $2,393 -> **$2,271 / $3,321** | 60% / 50% -> 45% / 28% |
| WSFunded | $172 -> $170 | 38% / 44% -> 48% / 55% | 45% / 54% -> **62% / 76%** | $1,216 / $1,542 -> **$2,091 / $2,845** | 60% / 49% -> 42% / 26% |
| Blueberry Prime | $240 -> $204 | 31% / 37% -> 43% / 50% | 36% / 44% -> **58% / 73%** | $1,153 / $1,382 -> **$2,080 / $2,858** | 68% / 60% -> 46% / 29% |
| BrightFunded | $207 -> $187 | 33% / 39% -> 48% / 54% | 35% / 42% -> **59% / 72%** | $599 / $843 -> **$1,862 / $2,639** | 74% / 65% -> 46% / 32% |
| FXIFY | $182 -> $175 | 18% / 20% -> 30% / 34% | 83% / 94% -> 77% / 91% | $1,069 / $1,291 -> **$1,890 / $2,322** | 29% / 16% -> 28% / 14% |
| Blueberry Flex | $328 -> $248 | 14% / 18% -> 22% / 22% | 46% / 59% -> **64% / 75%** | $344 / $737 -> **$1,348 / $1,675** | 66% / 52% -> 42% / 32% |
| *Your plan, both tries at FundingPips* | *$154 at most* | *53% / 62%* | *73% / 87%* | *$2,928 / $3,899* | *28% / 14%* |

- More money and less own cash at all ten, and a better chance at nine. Only **FXIFY** alone gets paid more often (its tries cost $5 each), but earns about 43% less.
- Only at **CMC and Finotive** the first payout comes later: by day 45, 33% / 35% are paid at CMC instead of 47% / 49%, at Finotive 37% / 38% instead of 42% / 45%.
- **Starting at FundingPips right away is still the best start,** so nothing changes for you. AIFO first comes closest: 1% to 2% less in 2024-26, 5% to 6% less in 2016-23, 7 to 8 points less chance and $16 more own money, and its commission isn't confirmed. FXIFY first has a slightly better chance (77% / 91%), with 35% to 42% less money.
- **New trade sizes for the first account, now that the second one is FundingPips:** seven stay as they are. Audacity gets a little better with 1.4% instead of 1.8% on the funded account until the first payout (+0.8%). Two choices: CMC with 1.0% on clean mornings earns 4% more, but in 2016-23 the first payout came 2 to 3 days later. AIFO with 0.7% gets 3 in 100 more accounts paid for the same money. I make the file if you start there.
- With no limit on the number of tries it passed at Blueberry Flex, WSFunded, BrightFunded and FTMO: in the worst of four checks 11% to 148% more in the first year, the first payout on average 6 to 43 days sooner, 25% to 57% less own cash. At the six others something got worse.
- **A choice, not my advice:** three $5K accounts instead of two $10K, for the same $154. 86% / 96% get paid within a year instead of 74% / 88%, but the average first year is about a third lower ($1,955 / $2,350 instead of $2,843 / $3,703). It needs a $5K price of $52, which I only found on other websites.

### If both tries fail
**Your decision, 2 January (made before the start): one third try, but only if all four are true.** Until then $154 stays the limit.
1. Claude has checked every trade, and all were placed by the rule.
2. The results are still normal bad luck: fewer than 15 losses in a row, and more than 8 wins once there are 60 clean trades. With 15 to 19 in a row, Claude first compares every trade with the backtest: a third try only if they match. With 20 in a row, or 7 or fewer wins in 60: stop.
3. FundingPips' rules and price are still the same.
4. The strategy is unchanged and you can afford to lose about $79 more ($232 in total).

Not on the same day, and no fourth try.

That happens in about 29% / 12% of the cases. Your plan then stops, at $154 or less. By the backtest a third try is worth it, but it takes more of your own money, so decide only if it happens:

| After two failed tries | Your money at most | Paid within a year | Average first year |
|---|---|---|---|
| Stop (your plan) | $154 | 71% / 88% | $2,842 / $3,928 |
| **Third try at FundingPips, $77** (a reset can't be reset again) | $232 | 85% / 96% | **$3,258 / $4,176** |
| FXIFY's $5 challenge, up to three times, and $79 once you pass | $250 | **88% / 97%** | $3,024 / $4,022 |

All cases are counted, also those where the first two tries were enough. FXIFY's $5 tries also help after two failed tries at each of the ten others (+5% to +15% money).

## New on 30 December: a better second year
What gets better here is the step after one year: when the account fails then, buy the bigger one at **Audacity** instead of FundingPips.

| After one year, if the account fails and your payouts minus all fees are | Next account | Price |
|---|---|---|
| under $1,755 | as now | $77 or $111 |
| $1,755 or more | Audacity 2-Step $25K | $195 |
| $2,961 or more | Audacity 2-Step $50K | $329 |
| $4,941 or more | Audacity 2-Step $100K | $549 |

- **Why Audacity:** FundingPips lets you trade less and less per dollar as the account grows. Audacity doesn't, so a $100K there earns about ten times a $10K.
- **Checked:** two market periods, slow and quick payouts, a weaker and a stronger edge: better in all of them. If Audacity paid only 70% of every payout, the total after three years would still be about $39,000 / $59,000. A second program, written from Audacity's rules alone, gives the same money to the cent.
- **The open risk:** firms look harder at big payouts, and Audacity bans trades that are "disproportionately large" without giving a number. With half the trade size there, the average after three years would be $26,395 / $37,458, close to growing at FundingPips ($23,574 / $28,016). Before you'd buy, I check rules and prices again.
- **Does it pay such amounts?** Its rules name no payout cap. Its homepage names 22 traders with $2,850 to $43,576 each. That is its own claim, and at least one of these is six payouts added up.
- **CMC would be better still** ($74,436 / $109,418 by 2030), but only after its bot has run on a CMC login and we know it accepts Malaysia.
- **Blueberry Flex improved:** a winning challenge trade now runs until the pass or the end of the day. First money about 20 days sooner and about 5% to 12% more a year. Own cash is the same: typically $465 / $310 before and after, on 1,200 histories each (the $394 in the big table comes from a smaller sample).

**This step at all eleven $10K accounts** (two tries with your own cash, average total after three years, after all fees):

| You start at | $10K only | After one year bigger at Audacity | Ends below zero | Result |
|---|---|---|---|---|
| **FundingPips (your plan)** | $10,891 / $14,605 | **$58,959 / $87,240** | 28% / 11% | Passed |
| AIFO | $7,435 / $11,142 | **$42,984 / $67,185** | 51% / 37% | Passed |
| FTMO | $9,526 / $11,924 | $42,439 / $63,418 | 45% / 32% | Not passed |
| Finotive | $5,490 / $8,225 | $36,451 / $55,493 | 58% / 48% | Not passed |
| Audacity | $6,423 / $8,417 | **$35,914 / $49,990** | 61% / 55% | Passed |
| CMC | $7,620 / $8,112 | **$38,910 / $44,822** | 60% / 61% | Passed |
| FXIFY | $3,285 / $4,553 | $31,560 / $51,790 | 37% / 19% | Not passed |
| WSFunded | $3,679 / $4,612 | $29,875 / $42,468 | 57% / 49% | Not passed |
| Blueberry Prime | $3,646 / $4,498 | **$25,429 / $35,145** | 68% / 60% | Passed |
| BrightFunded | $1,911 / $2,416 | **$19,970 / $27,532** | 72% / 66% | Passed |
| Blueberry Flex | $1,947 / $3,904 | $14,287 / $29,160 | 67% / 49% | Not passed |

"Not passed": the average is far higher there too, but the typical second or third year was lower in at least one check. FundingPips stays the best start: it ends below zero least often. (Its figures differ a little from the projection above because these are other random histories.)

## New on 29 December: all $10K accounts searched three times
Same firm, one account, same bot. Own cash and days to the first money are the same as before, or better. The full figures are in the [big table](#all-cfd-firms-at-10k-no-limit-on-tries) below.

| $10K account | Profit a year on 28 Dec | **Now** | What changed |
|---|---|---|---|
| **CMC** | $2,924 / $3,132 | **$6,278 / $6,761** | 2.4% a trade after the first payout. Later accounts are the cheaper Classic, and from $1,203 ahead with both paid extras |
| **Audacity** | $3,656 / $4,157 | **$5,167 / $6,088** | 2-Step programme instead of Ability One. First money 8 weeks sooner, a third less own cash |
| **FundingPips (your plan)** | $4,989 / $5,471 | **$5,058 / $5,578** | 1.55% a trade once payouts are $308 more than all fees (1 January). Payout chance with $154: 71% / 88%. One choice for later, see below |
| AIFO | $4,470 / $5,117 | **$4,781 / $5,808** | Free account growth counted |
| **Finotive** | $3,852 / $4,500 | **$4,274 / $5,169** | From $1,870 ahead, the next account takes bigger positions (20x) |
| **FTMO** | $2,137 / $2,485 | **$5,361 / $5,611** | A £10,000 account costs the same €89 as $10,000. Trades close at +3% until the first payout. From $882 ahead, the next account is type Standard. Free growth counted |
| Blueberry Prime | $3,644 / $3,491 | $3,685 / $3,605 | Free growth counted |
| WSFunded | $2,610 / $2,674 | $2,742 / $2,833 | Free growth counted |
| BrightFunded | $1,980 / $1,962 | $1,981 / $2,025 | Free growth counted |
| FXIFY | $1,615 / $1,827 | same | Nothing passed |
| **Blueberry Flex** | $783 / $1,350 | **$1,484 / $2,077** | From $1,904 ahead, buy Prime instead. Since 30 Dec a winning challenge trade runs until the pass or the end of the day. Better still: start with Prime |

"Ahead" means: payouts received minus all fees paid at that firm. The stronger version is bought **only with money the firm already paid you**, so it can't cost you more of your own. [How to do it](2_BOT_SETUP.md#stronger-accounts-only-from-money-the-firm-already-paid-you-29-dec).

- **Checked on prices nobody tuned on (Nasdaq 2013-15), all better there too:** CMC $1,903 to **$3,933** a year, Audacity $2,688 to **$3,378**, Finotive $2,500 to **$2,730**, FTMO $1,166 to **$1,770** (still with a dollar account). Your plan: 66% payout chance with $154 (59% trading every morning).
- **Two mistakes of mine corrected:** CMC gives its paid extras back when you pass (I had counted them as lost), and FTMO can take 4 working days to open an account (I had used 2).
- **The bot files trade exactly like the backtest** at all accounts (0 differences), also the new ones.

### Faster first payout and less own cash: what is possible (29 Dec, third search)
**FTMO improved in all three:** 37% more a year, first money about 8 days sooner, own cash the same or a little lower. The rest is a trade: the funded trade can close at **+3% until your first payout**. Then more accounts reach a payout, sooner, but the first payout is only about $225.

| $10K account | Typical day of the first money | First payout | Own cash, average | Profit a year | First year |
|---|---|---|---|---|---|
| Blueberry Prime | 91 / 92 -> **84 / 84** | $411 / $393 -> $225 | -6% | 0% | -1% |
| Finotive | 45 / 44 -> **39 / 39** | $361 / $333 -> $225 | +1% | 0% | -1% |
| WSFunded | 94 / 93 -> **81 / 81** | $413 / $392 -> $225 | -7% | +1% | -1% |
| Audacity | 78 / 71 -> **60 / 59** | $557 / $587 -> $210 | -5% | -1% | -4% |
| AIFO | 70 / 64 -> **60 / 59** | $355 / $348 -> $225 | -2% | -1% | -4% |
| BrightFunded | 98 / 94 -> **85 / 84** | $349 / $383 -> $225 | -3% | -1% | -5% |
| Blueberry Flex | 191 / 169 -> **177 / 158** | $274 / $249 -> $240 | -4% | -1% | -4% |
| **FundingPips (your plan)** | 86 / 72 -> **77 / 66** | $469 / $445 -> $225 | -5% | -3% | -7% |

- None of these eight is switched on, because each makes something a little worse. At CMC the close would come at the smallest payout: first money about 14 days sooner and 1% more a year, but only $51 as the first payout and up to 5% more own cash in a bad case.
- **Your plan stays as it is:** it has no minimum trading days to save, its accounts are only in dollars, and closing early costs 7% of the first year.
- FXIFY needs 7 profitable days, so closing early doesn't work there. Blueberry Flex was measured before its change of 30 December.

### Your choice for later: next account at CMC
Once your payouts are **$668 more than all fees** and an account ends, the next one could be CMC's Classic with both extras ($134) instead of the same firm. Same own cash and same first payout, because it's bought from payouts.

| First account at | Profit a year, same firm again | **Next one at CMC** | Verdict |
|---|---|---|---|
| **FundingPips (your plan)** | $4,874 / $5,519 | **$5,483 / $6,294** | Your choice. Better on average in all four checks (+9% to +21%), but in one of them the typical first year was 4% lower ($3,355 to $3,216) |
| WSFunded | $2,704 / $2,909 | **$5,072 / $5,804** | Passed |
| FTMO, dollar account | $3,820 / $4,157 | $4,626 / $5,523 | Not needed any more: the pound account makes $5,361 / $5,611 by itself |
| The seven others | | +15% to +250% | Not passed: in at least one check a weaker first year or more own cash (up to 5%, at Audacity up to 31%) |

It needs two things first: that CMC accepts Malaysia, and one check of its bot on a CMC login. Nothing to decide now.

### With $154, which account is best? All 11, same money
$154 for each, or $158 where that buys a second try. Before card and payout fees, at all eleven.

| $10K account | Tries it buys | Chance of a payout | Typical day | First payout | Average after a year |
|---|---|---|---|---|---|
| **FundingPips, your plan** | 2 | **71% / 88%** | 67 / 63 | $515 / $460 | **$2,961 / $4,113** |
| AIFO, if it charges no commission | 2 | 56% / 65% | 45 / 51 | $399 / $363 | $2,602 / $3,673 |
| Audacity 2-Step | 2 | 40% / 47% | 45 / 45 | $577 / $668 | $2,102 / $2,921 |
| CMC | 1 | 31% / 36% | 17 / 18 | $260 / $161 | $1,603 / $1,815 |
| WSFunded | 2 | 45% / 55% | 57 / 64 | $428 / $393 | $1,230 / $1,627 |
| Finotive | 1 | 31% / 35% | 24 / 29 | $348 / $312 | $1,130 / $1,478 |
| FTMO (£10,000) | 1 | 34% / 43% | 65 / 77 | $291 / $291 | $1,295 / $1,917 |
| FXIFY Pay Later | $5 each, $79 at the pass | 60% / 79% | 107 / 106 | $455 / $450 | $846 / $1,299 |
| Blueberry Prime | 1 | 20% / 24% | 56 / 58 | $415 / $447 | $634 / $816 |
| BrightFunded | 1 | 20% / 21% | 44 / 46 | $391 / $385 | $389 / $482 |
| Blueberry Flex | 1 | 28% / 40% | 87 / 85 | $309 / $228 | $258 / $604 |

**FundingPips is first on both the chance and the money.** AIFO comes closest, but its commission isn't confirmed: at $5 a lot it drops to 45% / 52% and $1,366 / $2,168. CMC with $315 (2 tries): 54% / 60% and $2,522 / $3,106.

CMC gives its fee back after a pass, and the table uses it for one more try. One CMC try alone pays out in 24% to 30%.

**CMC and Audacity only win if you can keep buying after failures** (next table).

## All CFD firms at $10K, no limit on tries
<!-- table 10K -->
| Account | Status | Price | Profit a year | Days to first money, typical | Slow case (1 in 10) | First payout | Own cash, typical | Own cash, bad case (1 in 20) | First year, typical | Down after year 1, % | All fees a year | Profit ÷ fees, % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Audacity Ability Challenge 2-Step $10K | Ready | $79 | **$5,167 / $6,088** | 78 / 74 | 205 / 169 | $549 / $644 | $237 / $237 | $1,106 / $869 | $4,128 / $4,865 | 8.6 / 2.6 | $982 / $879 | 526 / 693 |
| FTMO 2-Step Swing in pounds (£10,000), later Standard $10K | Ready | $98 (€89) | **$5,361 / $5,611** | 106 / 115 | 276 / 247 | $291 / $291 | $196 / $196 | $784 / $490 | $2,281 / $2,982 | 12.5 / 7.9 | $974 / $855 | 550 / 656 |
| FundingPips 1-Step Flex $10K | Ready | $77 | **$5,058 / $5,578** | 86 / 70 | 217 / 168 | $446 / $466 | $145 / $77 | $374 / $226 | $3,480 / $4,377 | 3.8 / 1.1 | $819 / $657 | 618 / 849 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$3,685 / $3,605** | 91 / 92 | 189 / 205 | $425 / $390 | $336 / $336 | $1,232 / $1,008 | $2,908 / $2,649 | 9.4 / 5.8 | $910 / $636 | 405 / 567 |
| BrightFunded Bright $10K | Ready | $96 | **$1,981 / $2,025** | 94 / 93 | 245 / 234 | $343 / $350 | $384 / $384 | $1,748 / $1,384 | $1,421 / $1,505 | 23.2 / 19.2 | $1,005 / $798 | 197 / 254 |
| Blueberry Flex 1-Step, later Prime $10K | Ready | $155, later $112 | **$1,484 / $2,077** | 164 / 149 | 429 / 365 | $297 / $234 | $465 / $394 | $1,396 / $1,085 | $358 / $834 | 37.4 / 27.5 | $731 / $582 | 203 / 357 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$1,615 / $1,827** | 130 / 121 | 312 / 246 | $516 / $421 | $94 / $89 | $380 / $262 | $1,075 / $1,304 | 18.5 / 10.9 | $318 / $281 | 508 / 650 |
| CMC Direct, after the first payout Classic $10K | Passed (bot built, check it on a CMC login first) | $149, later $99, then $134 | **$6,278 / $6,761** | 37 / 42 | 108 / 105 | $260 / $196 | $447 / $383 | $1,464 / $1,192 | $5,235 / $5,322 | 5.5 / 2.5 | $2,637 / $2,436 | 238 / 278 |
| AIFO 2-Step $10K | ⚠ check the commission first: up to $5 a lot is fine | $79 | **$4,781 / $5,808** | 66 / 64 | 168 / 140 | $355 / $343 | $206 / $158 | $790 / $474 | $3,559 / $4,322 | 6.0 / 2.2 | $1,075 / $878 | 445 / 662 |
| Finotive 1-Phase, later at 20x $10K | Ready (some payouts cut to 10%) | $110 | **$4,274 / $5,169** | 43 / 43 | 115 / 98 | $359 / $333 | $330 / $220 | $1,336 / $880 | $3,562 / $4,208 | 6.6 / 1.9 | $2,138 / $1,777 | 200 / 291 |
| WSFunded Ultra $10K | Ready (some payouts refused) | $79 | **$2,742 / $2,833** | 91 / 94 | 240 / 224 | $409 / $382 | $237 / $237 | $936 / $632 | $2,116 / $2,215 | 10.5 / 9.0 | $586 / $426 | 468 / 665 |
<!-- end table 10K -->

- After card and payout fees, 3% to 5.5% of the profit goes away. FundingPips keeps $4,886 / $5,396, Audacity $4,995 / $5,893, CMC $5,990 / $6,474 ([list](3_ALL_FIRMS_ONE_ACCOUNT.md#after-card-and-payout-fees-29-dec)).
- FundingPips here is your 1.4% plan, with 1.55% once payouts are $308 ahead. The older 1.7% version made $5,294 / $5,783 with more own cash ($203 / $145 typical, $663 / $438 in a bad case).
- **FTMO** is counted at 1.277 dollars a pound (28 Dec). If the pound falls 10%, it still makes about 20% more than the dollar account. Since 17 December some countries have a 3% daily limit; not known if Malaysia is one. Then it is $4,867 / $5,257.
- **BrightFunded** also pays 15% of your challenge profit after 10% on the funded account, if you ask for it. Not counted: about 9% more.
- **AIFO** still needs its commission checked. Up to $5 a lot is fine.
- **Free growth:** if a firm raises your account, the bot must be told the new size ([how](2_BOT_SETUP.md#if-the-firm-raises-your-account-29-dec)).
- $100K accounts and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md). The ten $100K accounts that count make $275,781 / $264,442 a year (2024-26 / 2016-23) after fees, all at once, if every payout is paid in full.

## What if fewer trades win?
Your plan, $154 at most:

| Trades that win | Payout chance | Average after a year |
|---|---|---|
| About 2 in 10 (backtest) | 75% / 90% | $3,163 / $4,106 |
| 17% | 62% / 69% | $1,904 / $1,771 |
| 15% | 47% / 46% | $1,017 / $643 |
| 12.5% (1 in 8) | 36% / 30% | $297 / $103 |
| 1 in 10 | 23% / 19% | -$12 / -$69 |

The first line differs a little from the table at the top because these are other random draws.

In 2,822 trades since 2016, every year had 16% to 22% winners; 2018 and 2020 lost money after costs. All of 2026: 54 of 255, 21%, longest losing run 19. The last 8 months: 38 of 171, 22%. Clean mornings only: 314 of 1,380 won, 23%. [Your plan year by year](6_DAILY_LOG.md).

## When is it weird? (1 Jan)
| | Normal | Tell Claude, we check | Stop buying tries until it's checked |
|---|---|---|---|
| **Losses in a row** | up to 14 | 15 to 19 | 20 or more |
| **Wins in the last 60 trades** (about 5 months) | 9 to 19 | 8 | 7 or fewer |
| **A trade itself** | as the rule says | no trade without a reason, or a loss above about $170 on $10K ($190 once payouts are $308 ahead) | wrong side, two trades in one evening, or a trade without a stop |

For clean mornings, $10K at 1.4%. Since 2016 the longest losing run was 23 (31 counting every morning, like the trial). Two failed tries, about 16 losses, can happen without anything being broken.

## Waiting on you
1. **FundingPips free trial: one more trade on Monday, then buy if it was clean, win or lose (your decision, 2 Jan).** Four trades so far, **all four placed exactly by the rule, all four stopped out:** -$1,459, -$1,412, -$1,545, -$1,460. Balance $94,123 of $100,000. Trade 4 (31 December) is a win on the charts, but at FundingPips the price touched the stop at 10:59pm, by 0.15 points. Next: Monday 4 January at 10:36pm. Every evening: MT5 open, PC to sleep before 10:12pm, plugged in.
2. **This weekend, about 10 minutes (no trading until Monday):** put the new version on the PC. Download [`OpeningDriveBot.zip`](OpeningDriveBot.zip), extract it, double-click START. Then switch on the phone messages and two Windows settings ([6 steps](2_BOT_SETUP.md#once-at-a-weekend-new-version-phone-messages-windows-10-minutes-31-dec)). On Monday at about 10:15pm your phone should say "Ready". So we test for free what will later run your paid account.
3. **Tuesday 5 January, daytime:** send Claude `FOR_CLAUDE.txt` from the desktop and the photos of the Windows settings. I check it against [Monday's checklist](../docs/TRIAL_RECORD.md), written before the trade; its limits are fixed. Anything wrong, or no "Ready" message: don't buy until the cause is found.
4. **Buy only after Claude says the checklist is clean,** and send a photo of the checkout page before you pay. $154 in total is the limit, fees and one reset included: 1-Step Flex, $10K, 2% daily limit, Bi-Weekly 80%. Try the 20% codes `HELLO`, `FP` and `BRIDGE` at the checkout, or a friend's referral: $61.60 instead of $77. (`XMAS22` is gone. The year-end code `CLOSE22` now runs until Monday 4 January (checked 1 Jan): $60.06. That is only $1.54 less than the 20% codes, so no reason to hurry.) Without any code it is $77 + $68 = $145, still inside your $154. The page must show the lower price before you pay. Download `OpeningDriveBot.zip` again on that day, log in to the new account in MT5 and double-click START, **before 10pm or after 10:45pm**. Do the ID check right after paying (**Settings > Account Verification**).
5. **CMC (optional, later):** [five steps](2_BOT_SETUP.md#cmc-its-own-bot-27-dec).

Tell me "paid $60", "passed", "failed" or "payout $250" each time. I keep the count and tell you the next step.

## If a firm suddenly changes its rules
Firms tighten countries and payout methods when others commit fraud. We can't prevent that, only keep the loss small:
- **One small account first,** so the money at risk is the fee and any profit not yet paid.
- **Ask for every payout as soon as it is allowed** and don't leave profit in the account.
- **Finish ID checks early,** and use only your own ID, bank account and device.
- **Check that Malaysia is still accepted right before every purchase,** including a re-buy after a failure.
- **I check the firms' country lists and payout methods weekly.** FundingPips blocks automatic reading, so that one needs your look at checkout.

## Why is the return so high? (30 Dec)
Because you put in $154 and FundingPips puts up the $10,000. The dollars themselves are normal for a $10,000 account. First year, average, 2016-23 / 2024-26:

| | Your own $10,000, same trades | Your plan, $154 at most |
|---|---|---|
| As planned (57% of the edge) | +$3,009 / +$4,937, or 30% / 49% | +$2,780 / +$3,822, or 1,800% / 2,500% |
| Random trades | -$1,161 / -$990 | +$749 / +$526, but more than half of the cases lose money |

- **From the deal alone: 14% to 27% of the money.** A failed account costs you the fee, FundingPips carries the rest. The other 73% to 86% must come from the trades.
- **Is there a mistake in the arithmetic? Checked on 2 January.** I wrote the plan's first year again in a small separate program. On the same trades it gives about $2,860 / $4,160; the main program gives $2,868 / $4,180. An outside audit found two small errors in this check program, and with them fixed the two programs are closer. [All audit points answered](../docs/AUDIT_OUTSIDE_20270102.md). Chance of a payout and typical day agree too. I also rebuilt the trades from raw Nasdaq prices with new code: on all 2,988 shared days it gave the same clean or messy label and the same win or loss. This checks the past figures, not whether the trade keeps winning.
- **Could it be luck from trying thousands of settings? Tested on 2 January.** I repeated a search through 6,720 settings on 4,000 random versions of the market since 2016. None of them found a result as good as the bot's. In 2010-15 the bot also earned, but too weakly to prove anything by itself. The real profit can still be smaller than in the test.
- **Does the ROI make sense? Checked on 2 January.** About 1,900% / 2,600% a year on your $154 is 29% / 39% on the $10,000 the bot trades. If the trade is weaker than in the past, the first year looks like this (small check program, like 2016-23 / like 2024-26):

  | The trade's advantage | First year, average | Typical | Paid within a year | Below zero |
  |---|---|---|---|---|
  | As in the past | $2,864 / $4,113 | $2,755 / $4,273 | 72 / 89% | 29 / 12% |
  | Half | $2,038 / $2,440 | $1,339 / $2,284 | 64 / 75% | 39 / 27% |
  | None | $1,354 / $1,127 | $135 / $168 | 56 / 57% | 49 / 48% |

  Even the last row is above zero on average, because you lose at most your fees while FundingPips carries the rest of the loss. So FundingPips has to pay out, and has to keep these rules. That is the biggest open point.
- **The strategy is frozen since 2 January** ([details](../docs/FREEZE_20270102.md)): no new settings until 60 real clean trades are in, only repairs.
- **The trades lean on clean mornings.** They beat messy ones in 9 of 11 years, and 20,000 random shuffles never did as well. If that still turned out to be luck, the plan would make $1,407 / $1,399. After costs, 2016 to 2026: clean mornings +0.26 stops a trade, above zero in 10 of 11 years (2023 only just); messy ones -0.18; every morning together +0.04, close to nothing. So the public idea alone doesn't earn, which is also what [another tester](https://www.mql5.com/en/blogs/post/776235) found.
- **It doesn't grow with your money.** One $77 fee buys one $10K account, so $10,000 doesn't turn into $200,000.

**Is there a real reason behind it?**
- **The deal: yes.** $77 buys an account that may lose $1,200. FundingPips can sell that because most customers never get paid: in an industry count about 14% of challenges were passed and 7% of traders got a payout ([Audacity's guide](https://audacity.capital/trading-guides/prop-firm-pass-rate/)). Their fees pay the winners.
- **The trade: yes, but it's the weaker half.** Without any stop or target, the Nasdaq went on after a clean open by 0.08% / 0.15% until the close, after a messy one not at all. Turned around, the trade loses. Research explains it with option dealers and leveraged funds that must buy into a rise and sell into a fall.
- **Against it:** the S&P 500 shows only half to a third of this, the Dow and the Russell nothing. Someone else's test of a similar trade [found the same effect](https://www.mql5.com/en/blogs/post/776235), but costs ate all of it. Skipping the messy mornings is what makes ours pay, and it can fade.

## What a backtest can't prove
- **Your real fills.** The free trial measures them. On FundingPips' own prices the spread at the entry minute was 1.0 points usually, 4.65 at worst, in 45 mornings; the backtest charges about 3.
- **That FundingPips pays, and doesn't object to the trade size.** The first payout shows that.
- **That the edge continues.** 2024-26 is good but not statistically certain. Without any edge, the account rules alone still leave some profit on paper ([details](7_OLDER_RESULTS.md#what-if-the-edge-is-gone-26-dec)).
- The profit isn't a calculation bug as far as I can test: two separate programs agree on the trades (all 2,804 days) and on the account money.

## Later, once payouts come in
- **In the first 300 days:** if the account fails and $500 of your payouts is left, you can choose the $25K ([figures](#new-on-31-december-a-choice-once-youve-been-paid)).
- **After one year:** if the account fails and you are $1,755 or more ahead, buy a bigger one at Audacity ([table](#new-on-30-december-a-better-second-year)). If Audacity isn't possible by then, FundingPips' own bigger accounts from $2,295 ahead ([details](7_OLDER_RESULTS.md#one-account-only-grow-after-one-year-27-dec-passed-at-seven-firms)).
- **A second $10K account:** from payouts only ([best order](7_OLDER_RESULTS.md#two-10k-accounts-best-order-26-dec), older figures).

## Details
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Latest tests: [settings chosen together](../docs/PREREG_JOINT_20270102.md), [size after the first payout](../docs/PREREG_AFTERPAY_20270101.md), [a second, calmer trade](../docs/PREREG_CALM_20270101.md), [next account at FundingPips](../docs/PREREG_NEXTTRY_20261230.md), [every other pair of firms](../docs/PREREG_NEXTTRY2_20261230.md), [$5K first](../docs/PREREG_SMALLFIRST_20261230.md), [late clicks](../docs/PREREG_REMIND_20261230.md), [bigger account after a year](../docs/PREREG_GROWNEXT_20261230.md), [the same without the year's wait](../docs/PREREG_GROWSOON_20261230.md), [letting winners run](../docs/PREREG_RUNNER_20261230.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md). Older sections that were here (hidden costs, faster payouts, paid upgrades, firm checks, Christmas gifts): [older results](7_OLDER_RESULTS.md).
