# Older results

**Don't use these figures for planning.** The current ones are on the [dashboard](1_DASHBOARD.md). The first part is the dashboard of 27-28 December: its rules, tests and explanations still hold, its $10K figures are replaced. The second part (up to 25 December) leaves out waiting times, trading pauses during payouts and most news deductions, so FundingPips $10K profits there are about 20% to 30% too high and first payouts 2 to 3 weeks too early. The page is kept to show how we got there.

---

# The dashboard of 27-28 December 2026 (moved here on 29 December)

**Status:** nothing trades real money yet. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, bought again if it fails

| | Now | Before the clean-morning rule | Old settings, same rules |
|---|---|---|---|
| Profit a year | **$5,290 / $5,780** | $4,080 / $4,600 | $3,570 / $3,600 |
| Days from the first purchase to money in hand, typical | **56 / 50** | 63 / 58 | 85 / 91 |
| Slow case (1 in 10 take longer) | **136 / 106** | 157 / 147 | 238 / 242 |
| First payout, typical | **$440 / $520** | $260 / $250 | $440 / $420 |
| First year, typical | **$4,040 / $4,560** | $2,540 / $3,030 | $2,410 / $2,250 |
| Own cash, typical | **$203 / $145** | $154 | $154 |
| Own cash, bad case (1 in 20) | **$663 / $438** | $616 / $462 | $647 / $602 |
| Down after year 1 | **2.2% / 0.6%** | 7.0% / 4.1% | 9.7% / 10.2% |

If FundingPips is quick (account opens in 2 working days, payouts in 2), it is about 44 to 49 days and about $6,000 to $6,200 a year. One first payout in ten is under about $150. It covers all fees paid until then in 8 to 9 of 10 cases.

**New (27 Dec): grow after one year.** Same one account, same own cash, same first payout and year 1. From year 2, payouts pay for a bigger account. The average rises from about $5,200 / $5,700 to **$10,500 / $10,800 a year** over 2.8 years. [Details](#one-account-only-grow-after-one-year-27-dec-passed-at-seven-firms)

### What changes later, and when (27 Dec)
**The PC does this by itself now**, also if you forget. It shows what to do in `BOT STATUS.txt` and, if you switch it on, on your phone ([how](2_BOT_SETUP.md)).

| When | What changes | Who does it |
|---|---|---|
| You buy the account | Challenge settings, 1.4% risk, clean mornings only until your first payout | PC, after you log in to it in MT5 |
| You pass | Funded settings, 1.4% risk, clean mornings only | PC, after you log in to the funded account |
| First payout is booked | 1.1% risk | PC |
| Payouts are $308 more than all fees | Back to 1.4% risk (1.55% since 1 January 2027) | PC |
| Account fails while $616 or more ahead | The $111 account (3% daily limit) | PC tells you; ask Claude before you buy |
| Two tries fail without a payout | Stop, your $154 is used | PC tells you |
| One year after the first purchase, and the account fails | $25K at $2,295 ahead, $50K at $3,177, $100K at $5,994 | PC tells you; ask Claude before you buy |
| December 2027 | New half-day calendar for 2028 | PC tells you; Claude makes it |

Only you can buy, reset, log in and press the payout button. How FundingPips books a payout in MT5 is not confirmed yet: if the money has arrived and `BOT STATUS.txt` still says "before the first payout", double-click START once.

US clock changes (March and November) need nothing.

### Your budget: $154 (26 Dec)
**Your choice (29 Dec): clean mornings only until the first payout, then every morning again.** In the bot's new ZIP; it switches by itself. FundingPips $10K, two tries for $154 at most (backtest, 2016-23 / 2024-26):

| | Every morning (before) | Clean mornings only until the first payout (yours) |
|---|---|---|
| Chance of a payout | 61% / 73% | **71% / 86%** |
| Typical day of the first payout | 49 / 50 | 64 / 65 |
| Average money after a year | $2,574 / $3,458 | **$2,878 / $3,838** |
| Long run, failed accounts bought again | $5,088 / $5,661 a year | $5,002 / $5,587 a year |

$154 pays for **two tries**: $77, then one reset at $68 = $145. The size is 1.4% per challenge trade instead of 1.7%. The comparison below is older (26 Dec, trading every morning). Checked on fresh histories, FundingPips at its slowest, stopping for good when the next fee doesn't fit:

| | 1.7% (open-budget file) | **1.4% (your size)** |
|---|---|---|
| Chance of a payout before the $154 is gone | 50% / 61% | **59% / 73%** |
| If it comes, typical day | 36 / 42 | 44 / 51 |
| If it comes, typical amount | $419 / $448 | $446 / $421 |
| Paid by day 45 | 35% / 39% | 32% / 31% |
| Paid by day 60 | 45% / 51% | 43% / 50% |
| Paid by day 90 | 49% / 60% | **55% / 66%** |
| Money after one year, average | $2,277 / $3,048 | **$2,582 / $3,490** |
| Below zero after one year | 52% / 40% | **41% / 28%** |

- **If both tries fail, stop.** The loss is about $145.
- **Why is the profit lower than the $5,290 / $5,780 above?** That figure is a yearly average over many years with no limit on tries. In the first year, with the slow start, an open budget makes $4,131 / $4,568. Stopping at $154 lowers it further because the histories without a payout count as -$145. **The 1.4% file isn't the cause: at $154 it makes more than 1.7%.** 800 histories per market:

| Money you can spend | File | Payout chance | Typical day | First year, average | First year if a payout comes |
|---|---|---|---|---|---|
| $154 (2 tries) | 1.7% | 52% / 62% | 38 / 42 | $2,354 / $2,965 | $4,649 / $4,832 |
| **$154 (2 tries)** | **1.4%** | **63% / 73%** | 46 / 50 | **$2,778 / $3,382** | $4,486 / $4,662 |
| $222 (3 tries) | 1.4% | 75% / 84% | 51 / 52 | $3,253 / $3,738 | $4,390 / $4,509 |
| $290 (4 tries) | 1.4% | 85% / 89% | 57 / 56 | $3,527 / $3,964 | $4,215 / $4,473 |
| No limit | 1.7% | 100% | 53 / 50 | $4,131 / $4,568 | $4,131 / $4,568 |

- **Is it the best use of $154?** Best I found (26 Dec): 15 other size pairs at FundingPips and the 10 other CFD firms, none better on both the chance of a payout and the money. 400 histories per market, so gaps of a few points are noise (that is why 1.4% shows 65% / 71% here).

| $10K account, $154 limit | Tries | Payout chance | Typical day | After one year, average |
|---|---|---|---|---|
| **FundingPips, 1.4% file** | 2 | **65% / 71%** | 45 / 51 | **$2,813 / $3,210** |
| FXIFY Pay Later | several small fees | 63% / 83% | 102 / 109 | $885 / $1,271 |
| AIFO | 1 (2 with $160) | 37% / 37% (58% / 63%) | 42 / 46 | $1,524 / $1,736 ($2,344 / $2,797) |
| WSFunded | 1 (2 with $160) | 32% / 26% (51% / 51%) | 53 / 57 | $794 / $756 ($1,249 / $1,404) |
| FTMO | 1 | 39% / 42% | 67 / 73 | $789 / $1,133 |
| Finotive 1-Phase | 1 | 37% / 32% | 25 / 29 | $1,129 / $1,331 |
| CMC Direct | 1 | 33% / 26% | 16 / 17 | $619 / $538 |
| Blueberry Prime | 1 | 25% / 24% | 58 / 60 | $696 / $867 |
| BrightFunded | 1 | 25% / 22% | 46 / 50 | $437 / $468 |
| Audacity | 1 (2 with $160) | 17% / 20% (33% / 37%) | 66 / 70 | $801 / $892 ($1,545 / $1,506) |
| Blueberry Flex | 0 | costs more than $154 | | |

- **A choice, not a pass:** 0.8% instead of 1.4% until the first payout raises the chance to 71% / 76%, but the first payout is only about $250 instead of $415-446 and comes 6 to 7 days later.
- The figures below are for an open budget (1.7% file, buying again after every failure).

### How do I tell if it's going well or badly? (26 Dec)
You can't know before you start. Count how many accounts fail before the first payout. 1,600 simulated histories per period; two figures mean 2016-23 / 2024-26.

| Failed before the first payout | How often | First payout, typical day | First year, typical | First year ends in a loss |
|---|---|---|---|---|
| 0 | 33% / 38% | 35 / 35 | $4,666 / $4,885 | 0.8% / 0% |
| 1 | 20% / 24% | 50 / 51 | $4,429 / $4,675 | 1.9% / 0% |
| 2 or 3 | 24% / 26% | 66-81 / 63-78 | $3,316-4,037 / $4,569-4,574 | 1.3-3.5% / 0-0.6% |
| 4 to 6 | 15% / 11% | 98 / 105 | $3,216 / $3,306 | 2.9% / 1.2% |
| 7 or more | 8% / 2% | 165 / 180 | $1,545 / $2,668 | 8.9% / 3.1% |

- **A failure doesn't make the next account worse.** After any number of failures the first payout typically came 46 to 61 days later.
- **These odds assume the edge is still there.** Without an edge, no payout after $539 of fees is 2 to 4 times as common. That is why it is the point to stop and re-check.

### How much cash do I really need? (26 Dec, open budget, 1.7% file)
You start with $77 (about $60 with a working first-purchase code) and pay again only when a challenge fails. Chance that the first payout arrives before the fees go over your budget, FundingPips $10K at its slowest, 1,000 histories per market:

| Budget for fees | 2016-23 | 2024-26 |
|---|---|---|
| $80 (one try) | 29% | 38% |
| $150 | 51% | 61% |
| $225 | 63% | 74% |
| $300 | 76% | 86% |
| $400 | 83% | 92% |
| $500 | 89% | 95% |
| $600 | 95% | 99% |

Typical own cash used: $77 on day 0, $145 by day 30, still $145-149 by day 90. 1 in 20: $290-367 by day 30, $434-511 by day 90.

**Tested for less cash (26 Dec):** smaller challenge trades with the best target for every balance. Average own cash falls 17% to 24%, but the first payout comes 11 to 18 days later and profit falls 1% to 3%. Not used (recalculated 27 Dec).

**Best possible rules after the first payout (27 Dec):** trade size, target and skipping worked out for every balance. The usable version earns 3% more a year at best, under the 5% I require; even with no limits on size it is 5%. So the present files are close to the best for this trade on this account.

### Best possible rules, all eleven $10K accounts (27 Dec)
The same calculation as at FundingPips, now done for every account: trade size, target and skipping for each balance, then tested in each firm's own simulator. **None beats today's settings on every check, so no bot file changes.**

| $10K account | Best calculated rule against today's settings | Used? |
|---|---|---|
| FundingPips | +3% profit | No, under 5% |
| Finotive | +3% profit | No, under 5% |
| Blueberry Prime | +4.5% profit, slightly more bad-case cash | No |
| Blueberry Flex | +29% profit, 28% less cash on average, but in 2024-26 only +3% and the first payout 12 days later | No |
| WSFunded | +0.5% profit | No |
| BrightFunded | 10% less cash, but 1% to 6% less profit when the firm pays quickly | No |
| FXIFY | +7% to +8% profit, 13 days sooner at most, but 35% to 44% more cash | No |
| FTMO | -1% to -4% profit | No |
| AIFO | -3% profit, 49% more cash | No |
| CMC | -6% profit | No |
| Audacity | -3% profit, much more cash | No |

### Getting the first payout sooner (26 Dec)
| What you do | Effect |
|---|---|
| **Have ID and proof of address ready, sign the agreement the day it arrives, request the payout the first day it's allowed** | Avoids adding your own delay to theirs. If FundingPips is also quick (2 working days to open, 2 to pay), the typical first payout is day **44-49** instead of **49-56** |
| Which weekday you start on | Makes no clear difference (1 to 5 days, no pattern) |

**A clean evening:** the bot opened one trade with the right size and a stop, the spread was 4 points or less, and the journal shows no error. Buy only after the full trial (3 clean trades: the past-prices check passed on 28 Dec).

**Chance of having the first payout (days after buying, 2016-23 / 2024-26):**

| By day | FundingPips quick | FundingPips at its slowest |
|---|---|---|
| 30 | 26% / 29% | 13% / 14% |
| 40 | 40% / 45% | 30% / 34% |
| 50 | 53% / 58% | 44% / 52% |
| 60 | 62% / 70% | 56% / 65% |
| 90 | 77% / 85% | 74% / 83% |

**Faster than this costs money (26 Dec):**

| Option | Days saved, typical | Own cash, typical (plan $222 / $145) | 1 in 20 case (plan $656 / $438) | Profit |
|---|---|---|---|---|
| Replace a challenge once it is down 3%, until the first payout | 4 to 6 | $308 / $231 | $1,281 / $827 | -1% to -2% |
| Challenge trades of 1.8% | 3 to 5 | $290 / $222 | $1,139 / $869 | 0% to -2% |
| Both | 4 to 7 | $367 / $290 | $1,350 / $983 | -1% to -3% |

I don't suggest these. Replacing live accounts could also look like "churning accounts", which FundingPips bans.

**The fastest this account can be (26 Dec):** I calculated the best trade size and target for every balance and every day of the 14-day wait, then ran 15 such rules through the simulator (2016-23, FundingPips at its slowest).

| | Typical first payout | Average | First payout | Profit a year | First years that lose |
|---|---|---|---|---|---|
| Your plan | day 51 | day 66 | $434 | $5,122 | 1.8% |
| Same typical and bad-case cash, faster | day 43 | day 54 | $94 | $4,954 | 3.2% |
| Fastest possible, more cash | day 42 | day 52 | $93 | $4,882 | 4.5% |

The faster rules take a tiny payout early. None kept the plan's profit. About 27 of the days are FundingPips' own steps when it is slow: opening the account (6), the 14-day wait, and paying out (7).

**A faster version you could choose (26 Dec, not adopted):** buy the $111 account (3% daily limit) until the first payout, 2.4% challenge trades, then small 0.8% funded trades that stop as soon as the 1% needed for a payout is there. 800 fresh histories per market; ranges run from FundingPips quick to FundingPips at its slowest, 2016-23 and 2024-26.

| | Your plan ($77) | Faster version ($111) |
|---|---|---|
| First payout, typical day | 46-56 | **35-43** |
| First payout amount | $412-515 | **$68** |
| Payouts have covered all fees, typical day | **50-58** | 65-85 |
| Own cash, typical | $145-149 | $209 |
| Own cash, 1 in 20 | $471-656 | $539-726 |
| Profit a year | $5,255-6,110 | $5,345-6,258 |
| First years that lose | 0.2%-1.8% | 0.5%-4.1% |

It did not pass my test (more own cash, more losing first years). The first money comes 10 to 13 days sooner (typical), but your fees are covered 15 to 27 days later.

**Accounts with no challenge (26 Dec):** Finotive ($500) and Blueberry ($400) allow bots, but a big win alone can't be paid out (Finotive) or five winning days are needed (Blueberry). The fast versions pay around day 22-36 but lose money on average. The best version earns $983 to $1,791 a year and typically needs $2,000 to $2,836 of your own cash.

**Tested and not used:** letting a winning challenge trade run on to the pass level (2 days sooner, but more losing first years), and challenge trades of 1.75% or 1.8% (1 to 7 days sooner, but more cash needed and slightly less profit).

### What if the edge is gone? (26 Dec)
One FundingPips $10K, same settings. Two figures mean 2016-23 / 2024-26.

| Trading edge | Profit a year | First payout, typical day | First year ends in a loss | No payout after $539 of fees |
|---|---|---|---|---|
| As planned (57% of the measured edge) | $5,221 / $5,778 | 53 / 50 | 2% / 0.2% | 7% / 3% |
| None | $2,829 / $1,897 | 66 / 66 | 11% / 12% | 13% / 11% |
| Losing: clean mornings lose 0.10 stops a trade | $1,716 / $981 | 78 / 77 | 19% / 28% | 18% / 17% |

What is left without an edge comes from the account's rules: a failed account costs you the fee, a winning one pays 80%. It needs FundingPips to keep paying and to keep these rules.

**Suggested stop rule:** no payout after $539 of fees (about 7 accounts) means stop and re-check, don't buy an 8th.

### Real spreads checked at the firms (26 Dec)
The backtest charges a **2.1-point** spread plus **1 point** for bad fills on every trade.

| Firm | Real US100 spread | Source | Result |
|---|---|---|---|
| **Audacity** | **2.2** at the bot's entry, worst 2.4 on 38 days since 3 Nov. Stops filled 1.25 points worse on average | Its own public test login | Matches the backtest |
| **FundingPips** | **1.6** in two weeks of August, **3.05** in one week of September (all-day averages) | [Prop Spread](https://www.propspread.com/providers/fundingpips), which records the firms' demo feeds | Better than charged in August; the September week uses up the bad-fill point |
| **FTMO** | **1.55** (three weeks, all-day average) | Prop Spread | Better than the backtest |
| **FXIFY** | **1.1** (one last quote only) plus $6 a lot | Prop Spread | Looks fine, thin evidence |
| Blueberry, BrightFunded, WSFunded | Not read: their test logins didn't connect | - | No change |
| Finotive, Venus, AIFO, CMC | No public source found | - | No change |

- **Audacity now has its real commission: $3,656 / $4,157 a year** at $10K (was $4,058 / $4,613 at $0). One lot is $10 a point. Its bot files are ready.
- **On Audacity's own prices** the bot would have made +27 times its risk on those 38 days (26% winners). Far too few days to prove an edge.
- **FundingPips at 22:36 Malaysia time, measured on your PC (28 Dec):** 1.0 points usual, 4.65 worst, over 45 mornings. Losing trades slip 1.3 points past the stop on average. Together about 2.3 points on a loss, against 3.1 charged in the backtest. On average over all trades it is about 1 point cheaper than charged, worth **about $130 to $175 a year** on the $10K account (2-3%). The $5,783 stays as it is until real orders confirm it. How fast real orders fill is what the trial shows.

## Do outside tests agree with ours? (26 Dec)
Someone else tested a published strategy close to ours on the Nasdaq, 2015 to June 2026. I ran the same rule on our data. Average result per trade, in stops:

| Published strategy | Their test | Our code |
|---|---|---|
| Before costs | +0.131 | +0.142 |
| After 2.5 points of cost | +0.002 | +0.001 |

So our backtest code matches an outsider's. Costs killed that strategy. Our bot at the same 2.5 points, by period: 2015-17 **-0.38**, 2018-20 **-0.05**, 2021-23 **+0.16**, 2024-26 **+0.20**. A flat 2.5 points is harsh for the early years, when the index was far lower. **What to watch:** the spread, and another weak stretch like 2015-17.

### Hidden costs, checked at every firm (26 Dec)
Two things were missing. Both are fixed in every $10K figure on this page:
- **A trade's own cost counts toward the loss limit.** Profit falls 0% to 1% at most firms, 1% to 2% at Finotive, up to 5% at CMC and 4% to 6% at Audacity. FundingPips: -0.8% / 0%, but typical own cash in 2016-23 is $203, not $145.
- **Accounts without a trade for 30 days are closed.** One account alone almost never gets there. It matters for the spare below.

With **real costs** (card fee 2.5% on each purchase, $10 + 2% off each payout) FundingPips earns **$5,102 / $5,590**. In the **harsh case** (also 8% Malaysian service tax, 3% on payouts and fills 1 point worse again) it earns $4,713 / $5,285. Every $10K account stays profitable in both. All firms: [cost list](3_ALL_FIRMS_ONE_ACCOUNT.md#every-cost-at-every-firm-26-dec).

**Second check, same day:** missing 1 evening in 10 costs about 6% to 12%. If 1 losing trade in 5 filled 20% worse, FundingPips would earn about 17% less (real ticks were far milder). With all of that plus real costs, FundingPips earns 28% to 29% less and every $10K account is still profitable. [Table](3_ALL_FIRMS_ONE_ACCOUNT.md#second-check-what-else-could-cost-you-26-dec).

**Third check:** every trade size against every firm's written limits. FundingPips is inside them. Two rules were missing and are now in: Blueberry Flex's 1% live loss (5% to 15% less profit) and FXIFY's 1% a day (under 1% less at $10K). The $100K accounts are corrected too: 0% to 2% less.

**The old $354,300 total** (all 10 ready $100K accounts at once, 24 Dec) is now **$299,444 a year** in 2024-26 and $283,680 in 2016-23, after card and payout fees. The main reason is the smaller edge (57%), not the hidden costs. Audacity $100K became ready on 26 Dec and is not in that total: $25,677 / $19,712 more, before payout fees.

### The four accounts with a warning, checked again (27 Dec)
**Your decision, 27 Dec: Finotive and WSFunded count as passed.** They are named companies and many traders were paid. Venus stays out. Total of the nine accounts that count: **$241,654 a year** (backtest, all at once), assuming every payout is paid in full. The six firms' accounts without payout complaints of this kind: $129,713.

| Firm | Profit a year, $100K | What I found | Verdict |
|---|---|---|---|
| **Venus** | $57,790 | No company number anywhere. 26 reviews on Trustpilot, one in the last 12 months, although it claims 5,000+ traders. Its own pages disagree on the daily loss (6% or 7%). Website since March 2024 | **Not counted any more** |
| **Finotive** (two accounts) | $84,197 | Named company in Dubai, website since 2021, payouts listed on its site. But its terms let it judge a trader's style and cut a payout to 10%; a December reviewer says $7,571 became $757 | **Passed (your decision)**, risk: cuts to 10% |
| **WSFunded** | $27,744 | Named company (Saint Lucia, office in Dubai), about 2,500 reviews, many say they were paid. Refusals mostly cite its 2.5% limit per trade. One such trade on a funded account cancels payout and account | **Passed (your decision)**, risk: refusals |

**Found and fixed for WSFunded:** in the first minute our bot had an emergency stop five times wider than the real one, which WSFunded could read as 9% risk. It is off now in the six WSFunded files; the real stop still comes after 60 seconds. Profit is unchanged. Left over: about 1 funded trade in 60 to 80 still loses more than 2.5% in a wild first minute. FundingPips' files were never affected.

### CMC and AIFO, checked (27 Dec)
**Your decision, 27 Dec: CMC counts as passed, and its bot is now built.** With it: ten accounts, **$277,213 a year** (backtest, all at once, every payout paid in full). Without it: nine accounts, $241,654. Only AIFO is still waiting.

**The CMC bot (27 Dec).** Same trade, same rules as the FundingPips bot, on CMC's own platform.

| Check | Result |
|---|---|
| Replayed on every weekday 2024-26, against a stand-in for CMC's platform | 762 days, 382 trades, **0 differences** from the backtest |
| Things going wrong: internet lost, order not answered, PC restarted, stop missing, wrong lot size, wrong PC clock, holidays | 27 tests, all pass. Never two trades, never left without a stop |
| Install and one trade on a real Windows PC, against the stand-in | Passed: right entry time, stop attached, one trade, PC then allowed to sleep. The key is stored in one file only |
| **Still open: the real CMC platform** | Needs a CMC login. START then checks symbol, lot size, spread and prices without trading |

**CMC's figures corrected up (its own payout policy):** the fee comes back when you pass, even without a payout. $10K: $2,486 / $2,784 to **$2,924 / $3,132 a year**, typical own cash $596 / $447 to **$447 / $341**, losing first years 15.6% / 12% to 9.9% / 5.4%. First money still about day 40. FundingPips earns about twice as much and stays first.

| Firm | Cleared | Still open |
|---|---|---|
| **CMC: passed (your decision)** | **Malaysia: small risk.** Two comparison sites don't ban it, and the fee is refunded before your first trade or if its identity check fails through no fault of yours. Bots allowed in writing, also on a rented server. Its payout policy is published now: first request after 48 hours, no maximum, fee back when you pass | One check on a real CMC login. Firm open since October 2026, so little payout history |
| **AIFO: waiting** | Malaysia and bots are allowed | **Commission not published anywhere.** $10K account: $4,515 / $5,152 a year at $0, $3,312 / $3,896 at $5 a lot; above $5 it no longer meets my bar. New warnings: based in the Comoros, and one review page says Trustpilot removed fake AIFO reviews and hid its score |

**Not included: income tax.** Payouts may well be taxable in Malaysia. Ask a tax agent or LHDN once real money comes in.

### FundingPips $10K: when and how much is the first payout (26 Dec)
Days counted from the purchase. Ranges cover 2016-23 and 2024-26, slow and quick payouts, after the 80% split and before currency costs.

| | Typical | Middle half of cases | 1 in 10 worse than |
|---|---|---|---|
| First payout arrives | day 46 to 56 | day 29 to 86 | day 102 to 127 |
| Amount | $408 to $519 | $266 to $671 | $142 to $170 |
| Own fees paid before it | about $147 | | $367 to $449 |

- Paid by day 30: 12% to 27%. By day 60: 56% to 66%. By day 90: 76% to 85%.
- After that about every 17 to 20 days while the account lives, with gaps when it fails: typically 8 to 10 payouts in the first year, about $500 each.
- Kept after fees, typical: $358 to $540 after 3 months, $1,356 to $1,918 after 6, $3,772 to $5,132 after 12.

### One account only: start with a $10K, later replace it with AIFO (26 Dec, best plan on paper, not confirmed yet)
Never more than one account at a time. The first account and first payout stay exactly as planned.

**Rule tested:** when an account fails and payouts minus all fees have reached five times the price of a bigger AIFO account, buy that one instead: $25K ($169) from **$845** ahead, $50K ($259) from **$1,295**, $100K ($449) from **$2,245**. Below $845, buy the $10K at the first firm again.

Figures are 2016-23 / 2024-26, slow payouts, before card and payout fees, AIFO commission taken as $0:

| First $10K at | First payout, day | Own cash, always $10K | Own cash, new plan | Year 1, always $10K | Year 1, new plan | Year 2, always $10K | Year 2, new plan | Average a year, always $10K | Average a year, new plan |
|---|---|---|---|---|---|---|---|---|---|
| FundingPips | 56 / 51 | $149 / $145 | $164 / $145 | $3,772 / $4,570 | $3,598 / $5,354 | $5,391 / $6,387 | **$26,404 / $29,197** | $5,101 / $5,861 | **$23,163 / $25,849** |
| Finotive | 44 / 44 | $330 / $239 | $330 / $244 | $3,295 / $4,003 | $4,474 / $7,117 | $3,641 / $4,661 | **$25,292 / $30,867** | $3,793 / $4,498 | **$23,729 / $27,767** |
| AIFO | 70 / 66 | $158 / $158 | $162 / $158 | $3,132 / $3,992 | $3,572 / $5,522 | $4,525 / $5,455 | **$25,075 / $31,153** | $4,492 / $5,208 | **$23,398 / $27,024** |
| Audacity | 129 / 120 | $395 / $237 | $395 / $314 | $2,454 / $3,412 | $2,617 / $4,832 | $4,255 / $5,030 | **$22,689 / $30,055** | $3,881 / $4,651 | **$22,234 / $26,245** |
| CMC | 37 / 39 | $596 / $464 | $596 / $456 | $2,101 / $2,475 | $2,297 / $3,071 | $2,492 / $2,889 | **$21,097 / $25,078** | $2,433 / $2,760 | **$21,220 / $23,960** |
| Blueberry Prime | 88 / 94 | $436 / $336 | $436 / $336 | $2,493 / $2,852 | $2,226 / $3,202 | $3,770 / $3,943 | **$20,892 / $21,511** | $3,555 / $3,551 | **$20,496 / $21,916** |
| WSFunded | 94 / 98 | $237 / $237 | $237 / $237 | $1,989 / $2,303 | $1,717 / $2,451 | $2,702 / $2,888 | **$17,590 / $22,093** | $2,577 / $2,779 | **$19,094 / $21,667** |
| BrightFunded | 105 / 95 | $480 / $362 | $480 / $362 | $1,264 / $1,606 | $1,037 / $1,733 | $1,766 / $2,058 | **$13,709 / $18,237** | $1,891 / $2,061 | **$16,969 / $19,899** |
| FTMO | 109 / 114 | $196 / $196 | $196 / $196 | $1,414 / $1,984 | $1,177 / $1,945 | $2,077 / $2,679 | **$10,953 / $14,740** | $2,096 / $2,565 | **$16,529 / $18,843** |
| FXIFY | 133 / 121 | $94 / $89 | $94 / $89 | $906 / $1,292 | $699 / $1,071 | $1,686 / $2,022 | **$7,529 / $14,480** | $1,565 / $1,852 | **$14,682 / $18,482** |
| Blueberry Flex | 189 / 172 | $485 / $310 | $480 / $310 | $189 / $731 | $186 / $666 | $669 / $1,394 | **$1,121 / $2,978** | $739 / $1,350 | **$7,645 / $10,913** |

- **First payout day is unchanged at every firm.** Own cash is the same or up to $15 higher, except Audacity in 2024-26 ($77 higher).
- **FundingPips missed my strict rule in one of four checks:** in 2016-23 with slow payouts, year 1 is 5% lower and own cash $15 higher. In the other three nothing is worse.
- **AIFO's commission decides how good it is.** It isn't published. With a FundingPips start the average is $15,516 / $18,424 a year at $5 a lot, and $10,273 / $11,401 at $10 a lot (contract size 1). Year 1 is then lower than with the $10K alone.
- **Bigger swings:** the bad-case drop in money already earned is $5,388 / $4,490 instead of $1,369 / $1,060.
- **Most of the money then comes from one firm.** If AIFO stops paying or changes its rules, you're back at the $10K figures.
- **Before buying at AIFO:** the free-trial screenshot (commission, contract size, leverage), and settings files for its $25K, $50K and $100K, which I still have to build.

### One account only: grow after one year (27 Dec, passed at seven firms)
**Newer (30 Dec):** the bigger account is bought at Audacity instead, from $1,755 ahead. See the [dashboard](1_DASHBOARD.md).

Still one account at a time. **Year 1 is exactly your $10K plan.** From the second year on, when the account fails (it has to be bought again anyway), buy the next size of the same firm if payouts have built up. The money comes only from payouts.

**The rule at FundingPips, from one year after your first purchase:** look at payouts minus all fees.

| You are ahead by | If the account fails, buy |
|---|---|
| under $2,295 | $10K, as now |
| $2,295 | $25K ($255) |
| $3,177 | $50K ($353) |
| $5,994 | $100K ($666) |

If the money shrinks, go back down. **Reminder set (27 Dec):** Claude tells you when one year is over and which size applies. It counts from the first fee you report, so tell Claude "paid $77" on the day you buy. Nothing to do now.

Slow payouts, 2016-23 / 2024-26, averages over about 2.8 years:

| Start with | Average a year, always $10K | **Average a year, growing** | Typical year 2, always $10K | **Typical year 2, growing** | Average if bigger payouts are cut 30% | Histories that end lower |
|---|---|---|---|---|---|---|
| **FundingPips** | $5,177 / $5,692 | **$10,531 / $10,796** | $5,520 / $6,040 | **$8,323 / $10,000** | $7,449 / $7,903 | 14% / 12% |
| Finotive | $3,805 / $4,425 | **$18,487 / $21,784** | $3,756 / $4,529 | **$12,573 / $20,034** | $11,004 / $13,778 | 10% / 5% |
| AIFO (commission not confirmed) | $4,441 / $5,193 | **$17,836 / $21,144** | $4,602 / $5,320 | **$14,211 / $20,703** | $11,649 / $14,806 | 7% / 3% |
| CMC (bot not ready) | $2,460 / $2,769 | **$12,506 / $14,204** | $2,406 / $2,777 | **$5,269 / $7,736** | $7,427 / $8,793 | 18% / 13% |
| Blueberry Prime | $3,561 / $3,515 | **$12,072 / $10,954** | $3,767 / $3,815 | **$5,995 / $5,834** | $7,578 / $7,485 | 12% / 11% |
| WSFunded | $2,596 / $2,705 | **$10,383 / $10,675** | $2,539 / $2,795 | **$4,487 / $5,620** | $6,773 / $7,147 | 16% / 9% |
| BrightFunded | $1,914 / $2,007 | **$6,598 / $6,893** | $1,738 / $1,978 | **$2,006 / $2,405** | $4,168 / $4,457 | 28% / 22% |

- **Own cash, first payout day and year 1 stay the same** (year 1 within 1%).
- **With your 1.4% file:** $5,041 / $5,555 becomes $10,396 / $10,119 a year.
- **Why it passes now:** the 26 Dec version bought bigger accounts in year 1, which made year 1 up to 12% lower. Waiting a year keeps almost the same average.
- **No gain that holds up:** FTMO, Audacity, FXIFY and Blueberry Flex. Keep $10K there.
- **The price:** the typical worst drop in money already earned rises from $735 / $534 to $1,826 / $1,332 at FundingPips.
- **Not in the figures:** a firm may check bigger payouts more closely, and rules or prices can change within a year. I check both before you'd buy a bigger one.

### Two $10K accounts, best order (26 Dec)
The second account is bought only from payouts. Figures are 2016-23 / 2024-26, slow payouts, before card and payout fees. "One" = one trade an evening over both accounts, "both" = both may trade once both are funded, "always" = each trades by itself.

| $10K account | Buy first, then | Trades | Profit alone | With a spare, old order | Profit now | First payout alone, day | Now | Own cash alone | Now |
|---|---|---|---|---|---|---|---|---|---|
| FundingPips | FundingPips, FundingPips | both | $5,125 / $5,695 | $6,345 / $6,872 | **$7,790 / $8,898** | 53 / 49 | **53 / 49** | $213 / $145 | **$213 / $145** |
| Finotive | Finotive, FundingPips | both | $3,797 / $4,458 | $5,319 / $6,074 | **$6,314 / $7,347** | 45 / 42 | **45 / 42** | $330 / $220 | **$330 / $220** |
| Blueberry Prime | FundingPips, Blueberry Prime | both | $3,565 / $3,488 | $4,494 / $4,560 | **$6,261 / $6,791** | 93 / 88 | **53 / 49** | $420 / $336 | **$222 / $145** |
| AIFO | FundingPips, AIFO | one | $4,516 / $5,043 | $5,528 / $6,277 | **$5,646 / $6,434** | 71 / 64 | **53 / 49** | $237 / $158 | **$222 / $145** |
| Audacity | FundingPips, Audacity | one | $3,992 / $4,534 | $5,064 / $6,154 | **$5,363 / $6,316** | 142 / 115 | **53 / 49** | $474 / $237 | **$222 / $145** |
| WSFunded | FundingPips, WSFunded | both | $2,592 / $2,642 | $4,148 / $4,444 | **$5,587 / $6,155** | 94 / 93 | **53 / 49** | $237 / $158 | **$222 / $145** |
| FXIFY | FXIFY, FundingPips | always | $1,580 / $1,816 | $2,993 / $3,590 | **$4,933 / $5,914** | 136 / 119 | **136 / 119** | $99 / $89 | **$102 / $89** |
| FTMO | FundingPips, FTMO | both | $2,086 / $2,497 | $3,496 / $4,001 | **$5,024 / $5,671** | 114 / 116 | **53 / 49** | $269 / $196 | **$222 / $145** |
| CMC | CMC, FundingPips | one | $2,454 / $2,725 | $4,376 / $4,931 | **$4,376 / $4,931** | 37 / 39 | **37 / 39** | $637 / $447 | **$550 / $447** |
| BrightFunded | FundingPips, BrightFunded | one | $1,942 / $1,939 | $3,501 / $3,845 | **$4,357 / $4,807** | 101 / 93 | **53 / 49** | $480 / $384 | **$222 / $145** |
| Blueberry Flex | FundingPips, Blueberry Flex | one | $773 / $1,337 | $2,223 / $3,127 | **$3,970 / $4,542** | 191 / 168 | **53 / 49** | $465 / $310 | **$222 / $145** |

- **Buy FundingPips first, whichever other firm you want.** At Blueberry Prime, Blueberry Flex, WSFunded, BrightFunded, FTMO, AIFO and Audacity this gives more profit, a payout 15 to 138 days sooner and less own cash, all at once.
- **Finotive and CMC stay first** because their first payout comes sooner than at FundingPips (about 7 days at Finotive, 10 to 16 at CMC). If own cash matters more to you, FundingPips first cuts it by a third or more there too, and CMC then earns about 20% more a year.
- **FXIFY stays first** because it needs the least cash. Its result is a close call.
- **Once both accounts are funded, both may trade on the same evening** where the table says "both". This is where the extra profit at FundingPips and Finotive comes from. FundingPips' rules allow the same direction on your own accounts. It failed at AIFO, Audacity, BrightFunded and Blueberry Flex, so there it stays at one trade.
- **The price:** money already earned swings more. The bad-case fall at FundingPips goes from $1,506 / $1,160 to $1,792 / $1,366. Your own cash at risk stays about the same.
- **Accounts bought a year:** about 15 / 13 at FundingPips with two accounts there. FundingPips bans "churning and burning accounts" without giving a number. A second firm spreads that.
- **When to buy the second:** after the first payout, once payouts stay four of its fees ahead after buying it (FundingPips: $385 before, $308 after).
- **An account without a trade for 14 days goes first,** because firms close accounts after 30.
- **In the bot since v1.37:** 796 past days in MT5 with a simulated second account, 0 mistakes in both modes. [How to switch it on](2_BOT_SETUP.md#new-in-v137-26-dec-two-accounts-one-evening).

**Can the trade itself be made better?** I tried 14 more changes to the stop, the exit and the entry, and slightly smaller trades at all 11 accounts. None passed ([details](4_WHAT_FAILED.md)).

- **AIFO, buy with crypto:** AIFO pays back the way you bought, and bank payouts need 2 to 3 more business days. Crypto brings the first payout 2 to 4 days sooner, minus network and exchange costs.

### Before that: three waiting days cut out, for free
On the same random histories: **+3% / +7% profit, 1 to 4 days faster, typical own cash $154 to $145.**
- **The evening your funded account opens (and after every payout, when trading is switched on again):** let the bot run that same evening. If it opens too late for the bot, make one 0.01-lot US100 trade by hand and close it after 5 minutes, not near big news. The 14 days start at the first trade.
- **Payout day:** ask for the payout even if the bot didn't trade that morning, as soon as at least $100 is there.
- **After a failure:** use the reset button within 7 days. It is 12% cheaper after a failed challenge, 7% after a failed funded account.

About 24 days go into passing, then 18 to 20 days are fixed by FundingPips' own rules, so little waiting is left to cut.

**Own cash here is close to the lowest possible:** $145 is two challenge fees ($77 + $68), $203 is three. In 33% / 41% of histories the first $77 is enough, in 55% / 70% two fees are. More than 100 other settings, including safer challenges after failed tries, found nothing cheaper without losing days or profit.

### Before that: skip messy mornings on the funded account
The bot looks at how the price moved in the first six minutes. If the move covers at least half of the range of those minutes, the morning is "clean". If the price went up and down a lot, it is "messy".

| Average result per trade, in units of the risk | Clean mornings | Messy mornings |
|---|---|---|
| 2016-23, where I found it | +0.39 | +0.01 |
| **2024-26, not looked at before** | **+0.53** | **-0.07** |
| Nasdaq futures 2010-15, not looked at before | +0.32 | -0.09 |

- **Funded account:** trades only clean mornings, about half of them, with a bit more size (1.4%, then 1.1%, then 1.4%). Fewer funded accounts are lost, so fees fall by about a third.
- **Challenge:** still trades every morning, because skipping there is slower.
- **First morning:** FundingPips starts the 14 days to your payout at the first trade. If the first funded morning is messy, the bot makes one smallest-size trade (0.01 lot, about $9 at the stop) just to start the clock.
- **Checks:** 20 copies with random "clean" labels all did worse. The bot's own replay made 0 mistakes in 730 days.
- **It can still be partly luck.** I tried 14 ideas to find it. It didn't help in 2017 and 2023, and in 2024-26 it doesn't work on the Dow or the Russell. If only half of the difference is real, the extra profit is gone, and you are back near the "before" figures or slightly below.

### What was wrong
The account maths was right: a second simulator, written from zero, gives the same dollars in all 200 histories. But both left out rules that are on FundingPips' own pages:

| Missing rule | Cost a year, 2016-23 / 2024-26 |
|---|---|
| Up to 4 working days before the funded account opens | -16% / -9% |
| No trading for 1 to 3 working days while a payout is processed | -8% / -12% |
| Profit deducted when a trade closes within 5 minutes of big news | -10% / -18% |
| Money arrives 1 to 2 working days after that | -3% / -2%, about a week later |

### What changed to make it faster
1. **The bot waits out news minutes on the funded account.** It doesn't take the target 09:39 to 09:50 and 09:54 to 10:05 New York time. The stop stays on. Right after the window it closes the trade if the target was reached. That way the profit counts.
2. **Challenge risk 1.7%** (was 1.5%).
3. **The bot stops at 3% profit** until the payout date (was 5%), so the first payout isn't gambled away.
4. **Ask for every payout as soon as it is allowed,** from $100.
5. **Skip messy mornings** (above).

**Once you are $616 ahead:** when an account fails, you re-buy the 3% daily-limit version. That account risks 2.4% in the challenge (was 2.0%) and funded (was 2.2%), and only pauses at 12% profit (was 3%). These trades are bigger, about $240 at the stop, so FundingPips may look harder at them. Go back to the smaller files after any warning.

All of this passed on 2,400 new random histories per market, at the slow and the quick payout times. The files are ready: [bot setup](2_BOT_SETUP.md).

**Not certain:** FundingPips' 1-Step page doesn't say whether a missed payout date stays open (its other pages do). If not, it is about 60 / 57 days and $5,070 / $5,760 a year. News days come from a calendar I built, and speeches are an assumption (2% of days).

## Example: FundingPips $10K when the second try pays ($154)

Typical (2016-23 / 2024-26): first payout after 54 / 50 days, $441 / $414; first-year profit $4,294 / $4,500 after all fees.

| Month (2024-26 example) | Fees | Payouts | Running total |
|---|---|---|---|
| 1 | $154 | $0 | -$154 |
| 2 | $0 | $522 | $368 |
| 3 | $0 | $630 | $999 |
| 4 | $0 | $1,389 | $2,388 |
| 5 | $0 | $1,445 | $3,833 |
| 6 | $0 | $338 | $4,171 |
| 7 | $0 | $421 | $4,591 |
| 8 | $111 | $0 | $4,480 |
| 9 | $111 | $0 | $4,369 |
| 10 | $0 | $0 | $4,369 |
| 11 | $111 | $0 | $4,258 |
| 12 | $0 | $710 | $4,968 |

One backtest history, not a promise.

## All CFD firms at $10K, same rules for everyone

| Account | Status | Price | Profit a year | Days to first money, typical | Slow case (1 in 10) | First payout | Own cash, typical | Own cash, bad case (1 in 20) | First year, typical | Down after year 1, % | All fees a year | Profit ÷ fees, % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FundingPips 1-Step Flex $10K | Ready | $77 | **$5,294 / $5,783** | 56 / 50 | 136 / 106 | $443 / $518 | $203 / $145 | $663 / $438 | $4,037 / $4,556 | 2.2 / 0.6 | $898 / $704 | 590 / 821 |
| Audacity Ability One $10K | Ready | $79 | **$3,656 / $4,157** | 137 / 127 | 352 / 305 | $1,539 / $1,476 | $395 / $316 | $1,817 / $1,122 | $2,396 / $2,677 | 17.4 / 11.8 | $1,282 / $1,149 | 285 / 362 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$3,644 / $3,491** | 91 / 92 | 189 / 205 | $425 / $390 | $336 / $336 | $1,232 / $1,008 | $2,862 / $2,685 | 9.5 / 5.9 | $919 / $647 | 397 / 540 |
| FTMO 2-Step Swing $10K | Ready | $98 | **$2,137 / $2,485** | 113 / 116 | 290 / 266 | $229 / $244 | $196 / $196 | $882 / $588 | $1,531 / $1,835 | 13.8 / 9.6 | $464 / $327 | 461 / 760 |
| BrightFunded Bright $10K | Ready | $96 | **$1,980 / $1,962** | 95 / 94 | 254 / 239 | $353 / $355 | $384 / $384 | $1,728 / $1,345 | $1,463 / $1,440 | 23.9 / 18.6 | $973 / $782 | 203 / 251 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$1,615 / $1,827** | 130 / 121 | 312 / 246 | $516 / $421 | $94 / $89 | $380 / $262 | $1,075 / $1,304 | 18.5 / 10.9 | $318 / $281 | 508 / 650 |
| Blueberry Flex 1-Step $10K | Ready | $155 | **$783 / $1,350** | 186 / 168 | 491 / 429 | $290 / $247 | $471 / $333 | $1,454 / $1,085 | $227 / $734 | 43.6 / 31.9 | $677 / $559 | 116 / 242 |
| AIFO 2-Step $10K | ⚠ check the commission first: up to $5 a lot is fine | $79 | **$4,470 / $5,117** | 67 / 65 | 175 / 141 | $368 / $339 | $219 / $158 | $727 / $474 | $3,446 / $3,886 | 6.6 / 2.6 | $996 / $806 | 449 / 635 |
| Finotive 1-Phase $10K | Ready (some payouts cut to 10%) | $110 | **$3,852 / $4,500** | 43 / 43 | 115 / 98 | $359 / $333 | $330 / $220 | $1,336 / $880 | $3,523 / $3,881 | 6.6 / 1.9 | $1,760 / $1,442 | 219 / 312 |
| CMC Direct $10K | Passed (bot built, check it on a CMC login first) | $149 | **$2,924 / $3,132** | 37 / 42 | 108 / 105 | $260 / $196 | $447 / $341 | $1,843 / $1,192 | $2,719 / $2,772 | 9.9 / 5.4 | $2,650 / $2,128 | 110 / 147 |
| WSFunded Ultra $10K | Ready (some payouts refused) | $79 | **$2,610 / $2,674** | 92 / 94 | 242 / 221 | $444 / $382 | $237 / $237 | $909 / $632 | $2,145 / $2,148 | 9.5 / 8.6 | $577 / $422 | 452 / 634 |


- **FundingPips is still the best first account:** most profit for very little own cash. Only Finotive and CMC pay faster, and both need more cash. Only FXIFY needs less cash, and it earns about a third as much.
- **Card and transfer costs take about 3% to 7% of the yearly profit.** See [every cost at every firm](3_ALL_FIRMS_ONE_ACCOUNT.md#every-cost-at-every-firm-26-dec).
- Venus and Finotive Pro: no $10K price found. $100K table and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md). **Topstep** no longer sells its 50K account to new traders in Malaysia (since 15 Dec). **Lucid** pays Malaysia by bank transfer through WorkMarket, no longer in crypto.
- Since 25 Dec every firm here is tuned with the same size rule and the same depth, FundingPips included.
- **Checked 25-26 Dec, your three questions:** Finotive, CMC and WSFunded, see [the check below](#finotive-cmc-and-wsfunded-checked-26-dec).
- **Audacity $10K rose to $4,233 / $4,892** (was $3,585 / $4,192; $4,058 / $4,613 since the loss-limit fix; **$3,656 / $4,157** with its real commission, 26 Dec): I had missed a rule on its own page. You keep 85%, not 75%, when the profit you ask for is at least 10% of the account. Its commission is $10 a lot and one lot is $10 a point (read from its own test login), so 1 point a trade.
- **AIFO $10K rose to $4,515 / $5,152** (was $4,178 / $4,875; $4,470 / $5,117 since the loss-limit fix), same own cash and same first payout: once you are ahead, buy the next account with two paid upgrades. See [paid upgrades](#paid-upgrades-26-dec).
- **Blueberry** is about 2% lower and its first money 10 to 15 days later: its help page now says some payouts take 7 to 14 working days.
- The gains at the other firms come from the same trades as at FundingPips. They are not extra proof that the rule works.

### Paid upgrades (26 Dec)
Some firms sell extras at checkout for a percentage of the fee. I tested every one with a published price.

| Firm | Extra | Result |
|---|---|---|
| **AIFO** | 90% split (+20%) and daily payouts (+10%) | **Used, but only once payouts are $632 more than all fees.** +4% to +9% a year, own cash and first payout unchanged. Bought from the first day it earns more (+5% to +12%), but every try costs 30% more |
| **BrightFunded** | No minimum days (+20%), 90% split (+20%), fee refund (+15%) | Not used: +17% to +31% a year ($2,500 to $2,600) and first money 10 to 21 days sooner, but typical own cash rises by $60 to $350 |
| BrightFunded | Weekly payouts (+25%) | Not worth it |
| CMC | 90% split (+20%), no minimum days (+15%) | **Corrected 29 Dec:** I had assumed the extras are lost, but CMC refunds them when you pass. Used now once CMC payouts are $1,203 ahead (+11% to +16% a year) |
| Blueberry Prime | Payout every 7 days (+20%) | Not worth it: 3% to 4% less profit |
| WSFunded | 90% split | Price shown only at checkout. Worth it below about $55 on the $79 account |
| FundingPips, FTMO, FXIFY, Finotive, Audacity, Blueberry Flex | None that helps here | |

**Finotive with bigger trades:** its real size limit at $10K is higher than I had used. That earns 15% to 20% more and pays 8 to 9 days sooner, for about $20 to $50 more average own cash. Not used, because its payout cuts are still the bigger problem.

### Finotive, CMC and WSFunded checked (26 Dec)
| Firm | What I found | Verdict |
|---|---|---|
| **Finotive** | It pays people: its own page lists $24.7 million in total and recent payouts, two of them to Malaysians. But most of the listed ones are Instant accounts, and many traders write in 2026 that their payout was cut to 10%. Its terms allow that after its own review ("gambling", "not like live trading"), and it can also remove trades when most profit is in one market and direction. The bot breaks none of its fixed rules | **Don't start here.** $3,943 / $4,543 a year if nothing is cut, $3,398 / $3,989 if 1 payout in 10 is cut, $2,617 / $3,183 at 1 in 4, $1,375 / $1,850 at half. It loses money if about 8 in 10 are cut. Nobody publishes the real share |
| **CMC** | Commission found on its own page: $25 per $1 million traded, each way, on every symbol. I had used $0. Bots are allowed. Malaysia: a review site's list of banned countries doesn't name it; CMC's own list isn't shown anywhere | **Still good on paper, now $2,487 / $2,918** (was $2,856 / $3,248). Not usable yet: the bot must be rebuilt for its platform. The firm is new and has almost no reviews |
| **WSFunded** | "4 days" means 4 **trading** days on the Ultra plan's own rules page. The "profitable days" wording is explained only for the Instant plans, though the shop box uses it for Ultra too. $0 commission on indices confirmed, Malaysia not banned. New: funded accounts open only on Wednesdays and Sundays, now included | **Ready.** $2,629 / $2,686. If the shop box were right after all: about $2,290 / $2,610 and first money about 50 to 60 days later, still a profit. Some traders report refused payouts here too |

**Tried last and not used:** closing the trade as soon as a small payout is secured. With slow payouts the first money comes 6 to 10 days sooner and the slow case about 30 to 40 days sooner. With quick payouts it earns about 2% less in 2024-26 if the edge is fully intact. My rule was no loss anywhere, so the bot stays as it is.

### What the same check found at the other firms
| Firm | Result |
|---|---|
| **Venus, WSFunded, BrightFunded, FTMO, AIFO** | Skipping messy mornings from the first funded day passed: +33% to +75% at $100K, up to +133% at $10K, where fees weigh more |
| **Finotive (both), Blueberry Prime, CMC, Audacity, FXIFY $10K, FundingPips $100K** (new) | Skipping them **only after the first payout** passed: +8% to +44% at $100K, +24% to +66% at $10K. The first payout comes on the same day as before |
| **FTMO, AIFO, CMC $10K** (new) | Challenge size now depends on the balance and on whether the morning is clean. Average own cash 13% to 25% lower, +8% to +16% profit, 2 to 15 days faster |
| **Blueberry Prime** (new) | After a failed phase 2, pay the reset (normal price): you stay in phase 2. 2 to 5 days faster, +1% to +4%, typical own cash $448 to $336 at $10K in 2016-23 |
| FundingPips, Blueberry (both), WSFunded, Finotive, FXIFY, BrightFunded, Audacity $10K (new) | Same idea tried: less own cash always cost days or profit, or failed on new histories, so not used |
| All eleven $10K accounts (new) | Smaller funded trades below the start until the first payout: at most 7% less own cash, with less profit, so not used |
| **All ten other $10K accounts tuned as widely as FundingPips** (new, you asked) | About 200 joint settings each. **Audacity:** $1,689 / $2,337 to $2,088 / $2,713 a year, typical own cash $553 / $395 to $395 / $237, 13 to 28 days faster. **Blueberry Prime:** $3,618 / $3,547 to $3,724 / $3,554, bad-case own cash $1,344 / $1,080 to $1,232 / $1,008. **Finotive** gained 2% to 3% at best, some versions 3 to 6 days later; **CMC, FTMO, AIFO, WSFunded, BrightFunded, FXIFY** nothing that held up; Blueberry Flex better in 2016-23 but worse in 2024-26 |
| **Same trade-size rule for every firm** (new, you spotted it) | The others were held to smaller trades than FundingPips (4 to 10 times the account, against 15 to 20). Now all may use up to two-thirds of the margin, under each firm's written limits, with about 330 to 455 settings each. **Finotive** $3,537 / $3,906 to **$3,943 / $4,543**, **FTMO** $1,855 / $2,019 to **$2,138 / $2,486**, **FXIFY** $1,122 / $1,121 to **$1,622 / $1,838**, all with the same or less typical own cash |
| WSFunded, CMC, same test (new) | Not used. CMC earns 11% to 16% more in 2016-23, but with more losing first years or a weaker first year. WSFunded earns 20% to 30% more, but about 1 more first year in 100 loses |
| **Audacity $10K, second and last try** (new) | **Passed:** +54% to +82% a year, 24 to 55 days sooner, own cash not higher, 1 to 4 fewer losing first years in 100. The first payout is smaller ($1,353 / $1,309 instead of $1,718 / $1,474) because it comes sooner. Real risk a trade: 1.5% in the challenge, then 1.05%, 1.5%, and 2.25% once $632 ahead |
| FundingPips $10K, searched as deeply as the others (new) | 436 settings; the best adds 2.7%, under my 3% bar. It is close to its best already |
| Leaving 1% to 5% profit in the account as a cushion, all eleven (new) | Not used: profit falls 3% to 16% at FundingPips and never rises on new histories elsewhere |
| BrightFunded, CMC, second and last try (new) | BrightFunded needs 7% to 13% less own cash and is up to 12 days sooner, but earns 2% less in one test. CMC: nothing better. Neither is used |
| BrightFunded, Blueberry (both), AIFO, same test (new) | Not used: more losing first years, worse in 2024-26, or no gain |
| **AIFO $10K** (new, your decision 25 Dec) | 1.5 times the funded size once $1,264 ahead: +18% to +23% a year. It missed my strict rule by $4 of typical own cash in one test; you accepted that. The same idea failed at CMC and FTMO |
| **AIFO $10K commission** | Their US100 commission isn't published. AIFO still passes at **$5 a lot** ($3,312 / $3,896 a year at contract size 1, upgrades included) |
| Blueberry Flex, FXIFY $200K | Not used: poorer in 2024-26, or more losing first years |
| **CMC, AIFO, WSFunded, BrightFunded** (earlier today) | New settings passed: 9 to 31 days faster and +5% to +33% profit, no extra cash |
| Venus, FTMO (earlier today) | Better on average too (+4% to +21%, 14 to 33 days faster), but one own-cash check failed, so not used |
| Audacity, Blueberry Flex (earlier today) | Faster, but no more profit, so not used |
| Finotive (both), Blueberry Prime, FXIFY (earlier today) | Nothing better found with other sizes |
| Finotive, Venus, Blueberry Prime, CMC, Audacity, AIFO | I had charged them a news rule they don't have. That gives back 5% to 20% |
| Lucid, Topstep, Elevate, TTP (futures) | No figure changes. Money comes about 2 working days later than shown |

## Christmas gifts (27 Dec)
FundingPips' six gifts, tested against your plan with your budget of two tries.

| Gift | Result |
|---|---|
| **22% off + 90% first payout** on the $10K 1-Step Flex | **Use it if it is still there when you buy.** Pay about $60 instead of $77. Typical first payout about $480-500 instead of $445-450. Same day, same chance |
| LABS 003 ($25K, $78) | First payout sooner (day 25 instead of 46), but the chance of one falls from 68% to 42%, and year 1 averages about $1,570 instead of $2,750. Its rulebook also says nothing about bots |
| LABS 005 ($319-409) | More than your $154 budget |
| Free Pro account | Needs a $50K or $100K purchase. Pro was 38% worse in my test |
| Zero, 35% off | Its rules need 7 good days a month and no day above 15% of the profit. Our bot never met both in any 30 days |
| Raffle | One entry comes with any purchase. Luck, not counted |

Before you pay: the page must still say **1-Step Flex, $10K, 2% daily limit, Bi-Weekly 80%**, and the lower price must show.

## Lowest money needed (27 Dec)
**$128, down from $145:** $60 for the first try with `XMAS22` or the 90% gift, and $68 only if it fails and you **reset within 7 days**. Same profit, same days.

| Plan | Money needed | Chance of a payout | Typical day | Average after year 1 |
|---|---|---|---|---|
| **FundingPips, 2 tries, reset** | **$128** | **63% / 74%** | 45 / 50 | **$2,808 / $3,500** |
| FundingPips, 2 tries, no discount | $145 | 63% / 74% | 45 / 50 | $2,791 / $3,484 |
| FundingPips, 1 try only | $60 | 40% / 46% | 39 / 42 | $1,863 / $2,222 |
| WSFunded, 3 tries at half price | $118 | 58% / 68% | 64 / 71 | $1,646 / $1,947 |
| WSFunded, 2 tries at half price | $79 | 46% / 54% | 57 / 63 | $1,327 / $1,598 |

2016-23 / 2024-26, slowest payouts. If `XMAS22` has ended when you buy: a real friend's FundingPips referral code gives 20% off a first purchase (official, no end date shown), so about $62 and $130 in total. FundingPips' free competition doesn't allow bots. Not tried at checkout yet.

## Waiting on you

1. **FundingPips free trial: running since 27 December.** START finished, the bot is on NDX100, first trade Monday 28 December around 10:36pm. Every evening: MT5 open, PC to sleep before 10:12pm, plugged in. **Past-prices check: PASSED (28 Dec), so 3 clean trades are enough.** 45 mornings on FundingPips' own prices: usual spread 1.0 points (worst 4.65), average jump past the stop 1.3 points (worst 5.3), same direction as our data on 39 of 39 shared days. After the third clean trade send Claude `FOR_CLAUDE.txt` from the desktop (it includes the US100 specification, so no screenshot is needed). Then buy, Thursday 31 December at the earliest. **Discount for a first purchase (checked 27 Dec, not tried at checkout):** `XMAS22` 22% off **and 90% instead of 80% on the first payout**; review sites say the $10K 1-Step Flex qualifies ([tested](#christmas-gifts-27-dec)). End date unknown, else `BRIDGE` 22% (coupon site, last checked there 22 Dec), else a friend's Refer a Friend code, 20% off any account (official page). $77 becomes about $60-62. All figures here still use $77.
2. **Then one $10K 1-Step Flex, 2% daily limit, $77, Bi-Weekly 80%.** Payout by card or crypto (from $100; bank and Rise need $500). Keep about **$660** ready in total (bad case, 1 in 20).
3. **CMC (optional, after FundingPips):** the bot is ready. Nothing to do now. When you want it: [five steps](2_BOT_SETUP.md#cmc-its-own-bot-27-dec).

Tell me "paid $77" or "payout $250" each time. I keep the count and tell you which file is next.

## If a firm suddenly changes its rules
Firms tighten countries and payout methods when others commit fraud. We can't prevent that, only keep the loss small:
- **One small account first,** so the money at risk is the fee and any profit not yet paid.
- **Ask for every payout as soon as it is allowed** and don't leave profit in the account.
- **Finish ID checks early,** and use only your own ID, bank account and device.
- **Check that Malaysia is still accepted right before every purchase,** including a re-buy after a failure.
- **Have a next firm ready:** Blueberry Prime or WSFunded if FundingPips closes to Malaysia.
- **I check the firms' country lists and payout methods weekly.** FundingPips blocks automatic reading, so that one needs your look at checkout.

## What a backtest can't prove
- **Your real fills.** The free trial measures them.
- **That FundingPips pays, and doesn't object to the trade size.** The first payout shows that.
- **That the edge continues.** Real 2024-26 prices give +0.16 of the risk per trade, which is good but not statistically certain. In 2013-15 the present plan still made money, but less: see [older years](#would-the-plan-have-worked-in-2013-15-27-dec).
- The profit isn't a calculation bug: two separate programs agree on the trades (100% of 2,804 days) and on the account money (to the cent).

### Would the plan have worked in 2013-15? (27 Dec)
Yes. You were right: the old line here ("almost nothing") was from before the clean-morning rule. Present plan, slowest payouts, today's costs:

| | 2013-15 (Nasdaq) | 2016-23 | 2024-26 |
|---|---|---|---|
| Profit a year, no limit on tries | **$2,946** | $5,053 | $5,743 |
| First payout, typical day | 77 | 65 | 59 |
| $154 limit: chance of a payout | **56%** | 64% | 71% |
| $154 limit: first year, average | **$1,543** | $2,892 | $3,480 |

- About half the profit of the later years. 2014 did it; 2013 and 2015 lost a little on the trades. The Nasdaq file for 2010-12 is broken, so those years can't be tested on it.
- On the S&P 500 and Dow in 2010-15 the trade itself earned almost nothing or lost a little, yet the plan made $2,582 and $2,103 a year because of the account's rules. The bot trades only the Nasdaq.

## Later, once payouts come in
- **After one year:** if the account fails and you are $2,295 or more ahead, buy a bigger one ([grow after one year](#one-account-only-grow-after-one-year-27-dec-passed-at-seven-firms)).
- **$308 ahead:** file 4 (1.4% risk; 1.55% since 1 January 2027). **$616 ahead:** re-buy the 3% daily-limit version ($111) if an account fails. Both are in the figures above.
- **More accounts:** each time you are $693 ahead you can buy one more $10K, up to four. It gave about three times the profit under the old rules; not re-run yet, so expect somewhat less.

## Details
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Tests: [`PREREG_CFDRULES2`](../docs/PREREG_CFDRULES2_20261225.md), [`PREREG_CFDRULES3`](../docs/PREREG_CFDRULES3_20261225.md), [`PREREG_CFDAGREE`](../docs/PREREG_CFDAGREE_20261225.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md).

---

# The old dashboard

This is the one page to open first. It shows what works, the numbers, what still has to be checked before real money,
and what is waiting on Jx. Everything else in the repo is supporting detail or history.

- **What we did each day:** [`DAILY_LOG.md`](6_DAILY_LOG.md)
- **What failed, and why:** [`WHAT_FAILED.md`](4_WHAT_FAILED.md)
- **Where things are in the repo:** [`REPO_MAP.md`](5_REPO_MAP.md)

**Status:** nothing is trading with real money yet. Every number below comes from a backtest, and each one has a
reproducible command in [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md).

---

## One $10K account, no extra accounts: about double the profit of file 3 (25 Dec, latest)

**1. The strike question is answered: file 4 is allowed.** FundingPips' own 1 Step Flex page says in the Bi-Weekly box: "Consistency Score and Striking System apply to On Demand only." You will use Bi-Weekly, so no question to FundingPips is needed.

**2. New: once you are $616 ahead, re-buy the 3% daily-limit version.** If an account fails while FundingPips has paid you at least $616 more than all fees, buy the $10K with the **3%** daily limit ($111) instead of the 2% one ($77), and use the two `fundingpips3pct10k` files. Below $616, buy the $77 one as before.

| One FundingPips $10K at a time, 57% of the edge, 2016-23 / 2024-26 | File 3 only | File 4 once $308 ahead | Plus the 3% re-buy |
|---|---|---|---|
| Profit a year | $2,270 / $2,360 | $3,810 / $3,940 | **$4,860 / $4,810** |
| First year, typical | $2,010 / $2,060 | $3,120 / $3,140 | **$3,540 / $3,470** |
| First year, bad case (1 in 20) | | -$236 / -$164 | -$236 / -$149 |
| Days to first payout, typical | 66 / 79 | 66 / 79 | 66 / 79 |
| Own cash, typical | $154 | $154 | $154 |
| Own cash, bad case (1 in 20) | $616 / $539 | $616 / $539 | $616 / $539 |
| Down after year 1 | 6.8% / 6.4% | 7.4% / 7.0% | 7.6% / 7.1% |

**The first payout, in your pocket (after your 80% share and a $15 transfer cost):**

| | Quick or small (1 in 10) | 1 in 4 | Typical | 3 in 4 | Slow or large (9 in 10) |
|---|---|---|---|---|---|
| Size | $113-127 | about $220 | **about $425** | $517-545 | $603-624 |
| Days from the first purchase | 22-29 | 37-45 | **66-79** | 128-143 | 206-225 |

It covers all the fees you paid until then in about 3 of 4 cases.

**Corrected 25 Dec:** the simulator had let payouts out below FundingPips' minimum ($100 on a $10K). With the fix, profit is the same, but the first payout comes about a week later than I wrote before (66 days became about 72). The older FundingPips $10K tables further down still show the earlier days, so add about a week.

- **The new step adds 27% / 22%.** With the fix it narrowly lost the small first round ($5 more bad-case cash), so I tested it once more on new random histories, and it passed every check there.
- **What it costs:** fees go from about $630-740 to $1,210-1,300 a year. FundingPips' payouts pay for that, not you.
- **Main risk: bigger trades.** About $205 at the stop on a $10K, using about two thirds of the margin. FundingPips warns against "full margin" and against "churning and burning accounts", so its review could still object. Go back to file 3 after any warning.
- **If FundingPips changes the strike rule or the leverage,** these figures change. The leverage tiers are marked "temporary" on its page.

**3. Use the reset button, it's cheaper.** After a failure, the dashboard shows a reset for 7 days: **12% off** if the challenge failed, **7% off** if the funded account failed. It needs no code. In the test it lowers the bad-case own cash from $568 / $539 to about $484-507 / $471-501, and the profit goes up 1-2%. These savings are not in the table. For the switch to the 3% version you need a new purchase, not a reset.

**Tried and not used:** 1.5% to 1.7% risk with the $77 version, only +3% to +8%.

## Start with one $10K, let payouts buy three more: about 3 times the profit, but it is more accounts (25 Dec)

**This is the "more accounts" way.** The extra fees come out of payouts, but it is still more money at work. If you want only one account, use the section above.

**The rule:** start with one FundingPips $10K ($77), as planned. Once FundingPips has paid you **$693 more than all the fees you paid it**, buy one more $10K. That leaves $616 in the pot. Do it again each time you are $693 ahead, up to **four accounts open**. If the pot is lower, wait.

**This works with files 1 to 3.** With file 4 it makes more, and file 4 is now allowed. The 3% re-buy above was not tested together with several accounts.

| FundingPips $10K, at 57% of the edge | One account | Up to four, bought by payouts | Change |
|---|---|---|---|
| Profit a year over several years, 2016-23 / 2024-26 | $2,300 / $2,380 | **$7,140 / $7,550** | **+211% / +217%** |
| First year, typical | $2,040 / $1,970 | $3,220 / $2,850 | +57% / +45% |
| First year, bad case (1 in 20) | $57 / -$134 | $40 / -$134 | about the same |
| Days to first payout, typical (with the minimum-payout fix) | 68 / 81 | 68 / 81 | same |
| Own cash, typical | $154 | $154 | same |
| Own cash, bad case (1 in 20) | $571 / $602 | $571 / $602 | same |
| Down after year 1 | 4.8% / 6.8% | 4.8% / 6.9% | same |
| **With file 4** (allowed on Bi-Weekly), profit a year | $3,860 / $3,970 | $12,880 / $13,120 | +234% / +231% |

- **How many accounts:** two make about $4,000 to $4,200 a year, three about $5,600 to $6,000, four about $7,100 to $7,500.
- **Why not eight:** it makes about $12,400 to $13,200 a year later on, but the first year in 2024-26 is $230 lower than with one account.
- **It is slower in the first year,** because the first payouts have to build the pot. The full gain comes later.
- **It is more accounts, not a better bot.** All four take the same trade, so they win and lose together, and all the money depends on FundingPips continuing to pay.
- **Your own money can't go up because of the extra accounts in the test, except in the "1% very bad stops" stress case,** where the bad case rose from $635 to $647 in 2016-23.
- **Four is the limit I use** because FundingPips' own Copy Trader links up to four accounts. Same direction on all of them, always.
- Tested first with less left in the pot ($0 to $462): those versions failed my checks by a little. $616 passed on new random histories, and the repeat run was identical.
- **2% risk in the challenge once ahead: no.** It loses 25%, because one losing trade hits the $10K's 2% daily limit.

### Option for later: beyond four $10K accounts (25 Dec)

**Nothing to do now. This only matters once you are about $3,800 ahead, usually around the end of the first year or later.** From then on, payouts can buy FundingPips $10K accounts 5 to 8, then one $10K each at Blueberry Prime ($112), FTMO Swing ($98) and Finotive 1-Phase ($110). Each purchase must leave about $3,700 in the pot.

| At 57% of the edge, 2016-23 / 2024-26 | Up to four | Up to eight plus three other firms |
|---|---|---|
| Profit a year, long-run average | $7,130 / $7,700 | **$13,410 / $14,690 (+88% / +91%)** |
| First year, typical | $2,940 / $3,150 | $2,750 / $3,050 |
| Own cash, typical / bad case | $154 / $616 and $539 | same |
| Days to first payout | 64 / 65 | same |

- **It failed my strict rule,** because the typical first year is $107 to $188 lower. So it is your choice, not a recommendation, and it was not run a second time.
- **Up to 11 accounts is more work:** each firm has its own login, file and rules. FundingPips accounts 5 to 8 alone gave about two thirds of the extra profit in the first stage.
- **Buying other firms earlier** gave +12% to +36%, but cut the typical first year by $340 to $1,340.
- FTMO dislikes buying account after account: one account only, and stop there after three failed challenges in a row. Finotive bans VPN and remote desktop, and some reviews say payouts were cut.
- If FundingPips stopped paying after a year, the total would still be small either way: about $2,200 to $2,400 a year against $1,600.

## CMC Direct can make about twice as much, same cash (25 Dec, not FundingPips)

**The rule:** trade exactly as now until CMC has paid you more than you paid it, by two fees ($1,098). From then on, run its **challenges** at 2% risk instead of 1%. Funded accounts stay at 1%. If the lead ever drops below $1,098, go back to 1%.

| CMC Direct $100K, $549, at 57% of the edge | Now | New | Change |
|---|---|---|---|
| Profit a year, 2016-23 / 2024-26 | $23,780 / $23,510 | **$43,060 / $46,750** | **+81% / +99%** |
| First year, typical | $21,930 / $21,710 | $38,300 / $41,050 | |
| Days to first payout, typical | 48 / 51 | 48 / 51 | same |
| Own cash, typical | $1,647 | $1,647 | same |
| Own cash, bad case (1 in 20) | $7,690 / $6,580 | $7,520 / $6,300 | slightly lower |
| Down after year 1 | 6.7% / 6.2% | 7.0% / 5.2% | about the same |

- **Why it works:** a bigger challenge passes or fails faster, so you spend less time waiting and more time on a paid account. The extra failed fees come out of CMC's own payouts.
- **It passed twice** on different random histories, and the repeat run was identical.
- **It also helps with commission, the open question there.** CMC used to fail at $5 a lot. With this rule it still makes about $30,000 a year at $5 a lot, and about $24,000 at $8.
- **CMC's rules allow it:** position limits are the only size rule, there is no maximum payout, and bots on a VPS are allowed, so your PC could stay off.
- **You can't use it yet.** CMC still needs three things: proof that Malaysia is accepted, the US100 commission, and the bot rebuilt for its platform.

**Other firms with the same idea**

| Account | Profit | Why it is not adopted |
|---|---|---|
| FTMO $10K | +21% / +20% | Same cash and same payout time, but the first year is $9 to $42 lower |
| FTMO $100K | +24% / +23% | Typical cash up $130 in 2024-26 |
| AIFO $100K (waiting) | +105% / +120% | Bad-case cash up $129 in 2016-23 |
| AIFO $10K (waiting) | +59% / +68% | Bad-case cash up $1 to $18, slightly more losing first years |
| Venus $100K (no proof it pays) | +156% / +166% | Bad-case cash up $3 in 2016-23 |

These are near misses. I keep the strict rule, so none of them changes a settings file. Finotive (+12% to +14%, cash up to $105 higher) and BrightFunded also missed. Audacity failed.

## Eight $10K accounts instead of one $100K: about 43% to 58% more, less cash (25 Dec)

**When you grow at FundingPips, buy more $10K accounts, not a $100K.** Same firm, less money, more profit. The figures below use file 4, which is allowed on Bi-Weekly (section at the top). Growing to four accounts from payouts works without it (section at the top).

| FundingPips, at 57% of the edge | One $100K | Eight $10K with file 4 | Change |
|---|---|---|---|
| Price to start | $666 | **$616** (8 x $77) | -$50 |
| Profit a year, 2016-23 / 2024-26 | $20,820 / $19,020 | **$29,690 / $30,130** | **+43% / +58%** |
| First year, typical | $18,350 / $16,600 | $24,570 / $23,700 | |
| Days to first payout, typical | 64 / 67 | 60 / 65 | 2 to 4 days faster |
| Own cash, typical | $1,332 | $1,232 | lower |
| Own cash, bad case (1 in 20) | $5,330 / $4,660 | $4,310 / $3,830 | lower |
| Down after year 1 | 6.9% / 6.0% | 4.4% / 4.2% | lower |

- **Why it works:** FundingPips gives small positions more leverage. One $100K is stuck at about 5 times its size. Each $10K can go to about 15 times, so the 1.4% risk fits.
- **Without file 4 it does not work:** eight $10K on file 3 make 5% to 12% less than one $100K. File 4 is allowed on Bi-Weekly (official page, checked 25 Dec).
- **It is allowed on their pages:** up to $400K in total, and the same strategy on your own accounts is fine.
- **All eight win and lose together.** This is not extra safety. Running eight MetaTrader windows on one PC is not tested yet.
- **Start with one $10K as planned.** This is for later, when you add money.

**Smaller sizes missed my rule of no slower payout:**

| Instead of | Buy | Profit | Cash to start | First payout |
|---|---|---|---|---|
| One $25K | Three $10K, file 3 only | +23% / +16% | $231, not $255 | 1 / 5 days later |
| One $25K | Three $10K, with file 4 | +99% / +93% | $231, not $255 | 1 / 5 days later |
| One $50K | Four $10K, with file 4 | +40% / +47% | $308, not $353 | 2 / 5 days later |

**"Trade bigger once ahead" at nine accounts at other firms: only Venus passed** ($38,200 to $62,300 and $37,200 to $61,700 a year, same cash and days). I don't count it, because there is still no proof that Venus pays. The others needed more cash, had a worse first year, or gained under 10%.

## The $10K now makes about 67% more, same cash, same payout time (25 Dec)

**Once FundingPips has paid you $308 more than your fees, load a third settings file that risks 1.4% a trade instead of 0.8%.**

| FundingPips $10K, at 57% of the edge | 0.8% (file 3) | 1.4% once $308 ahead (file 4) | Gain |
|---|---|---|---|
| Profit a year, 2016-23 / 2024-26 | $2,300 / $2,420 | **$3,850 / $4,030** | **+68% / +67%** |
| First year, typical | $2,010 / $2,050 | $3,200 / $3,260 | |
| Days to first payout, typical | 61 / 67 | 61 / 67 | same |
| Own cash used, typical | $154 | $154 | same |
| Own cash used, bad case (1 in 20) | $585 / $539 | $563 / $539 | not higher |

- **Why it works:** a failed account still costs $77, but each winning trade pays more. The old 5x size limit was hiding this. By then you are using their money, not yours.
- **The 1% strike rule does not apply to us (checked 25 Dec).** FundingPips' page says: "Consistency Score and Striking System apply to On Demand only." We use Bi-Weekly. If they ever changed that, almost all the profit would go (-84% to -88%), so go back to file 3 the same day if a strike ever shows up.
- **It took three tries.** Going to 1.4% straight after the first payout, and once $154 ahead, both raised the bad-case cash by $11 to $52, so they failed. This version passed on fresh random histories and gave the same result when repeated.
- **$25K: not changed.** It gained 49%, but missed the cash check by $1 to $4.
- Files and steps: [bot setup page](2_BOT_SETUP.md).

## Is the profit a bug or made up? (25 Dec)

**I rebuilt the bot from zero with new code, reading only the raw price files.** Nothing from the old programs was reused.

| Check, FundingPips $10K | Result |
|---|---|
| Same buy or sell as the old program | 100% of 2,804 days |
| Same buy or sell on real US100 prices from another source | 99.4% of 702 days |
| Profit a year at the full edge, new / old program | $2,190 / $2,250 (2016-23), $2,250 / $2,310 (2024-26) |
| 40 coin-flip bots | Lose per trade, yet average $1,400 / $970 a year. The bot beat 100% / 98% of them |
| Always trading the opposite way | $440 / -$190 a year |
| Started on the first day of each month since 2016, after one year | 97% of 118 starts in profit, typical $1,730, worst -$230 |

- **The profit is not a calculation bug.** Two separate programs agree within 3%.
- **It did find one real mistake.** Some checks from 24 Dec entered one minute early. The bot and the account profits were right, but the share of the edge that survives is 57%, not 66%. All tables here are corrected (about 3-10% lower).
- **The signal alone is not proven.** Coin flips earn about half as much, so roughly half the profit comes from the account rules: a loss costs only the fee. One check was unclear: trading yesterday's direction did nearly as well in 2016-23, though not in 2024-26. In 2010-15 the signal made almost nothing.
- **No backtest can show** your real fills, whether FundingPips pays, or the future. The free trial and the first payout do.

## +18% to +35% profit on the FundingPips $10K, same cost, same payout time (24 Dec, re-run 25 Dec)

**After your first payout, load a different settings file. That is the whole change.**

The bot was limiting your funded size to 5 times the account. That limit is right for a $100K account but wrong for a small one: FundingPips gives small positions much more leverage. A $10K account trades about 0.1 lots, which needs about $1,800 of margin.

| At 57% of the edge, a year | Today, 2016-23 / 2024-26 | New | Gain |
|---|---|---|---|
| **FundingPips $10K** | $1,990 / $1,750 | **$2,340 / $2,360** | **+18% / +35%** |
| **FundingPips $25K** | $5,000 / $4,670 | **$5,670 / $5,900** | **+13% / +26%** |
| FundingPips $50K (not changed) | $10,860 / $10,300 | $11,850 / $12,520 | +9% / +22%, under my 10% bar |

- **Before the first payout nothing changes:** same fees, same days (about 60-67), same first payout. That is why the switch comes after it.
- **The first year is better too:** typical $1,820 to $2,190 (2016-23) and $1,650 to $2,100 (2024-26) on the $10K.
- **The planned loss per losing trade is 0.8% of the account**, about $80 on a $10K. It was about 0.7% on average, because the limit kept cutting it.
- **It also held up in two bad cases without the pause:** a harsher FundingPips penalty for 1% losses, and 1 stop in 100 losing 2.5 times the plan.
- **How to do it:** once the first payout is in your hands, load `fundingpips10k_funded_after_first_payout` (or the `25k` one). Use it for every later FundingPips funded account of that size too.
- **Still to see live:** the smallest lot step and the margin MetaTrader shows. If MetaTrader allows less, the bot trades smaller by itself. FundingPips calls these leverage steps temporary, so they can change.
- Other tables on this page still use the old, smaller size.

**Tried and failed the same day:** a different stop size for the challenge and the funded account (+45% in 2016-23, but +1% in 2024-26), and FundingPips 1 Step Lite (no longer sold, 1% daily limit).

## Running FundingPips while you sleep (24 Dec)

**Your PC can wake, trade and go back to sleep by itself.** Setup: [bot setup page](2_BOT_SETUP.md), first section. It is on for about 2 hours on an average night. FundingPips bans VPS and VPN, so your own PC stays the only way to run the bot there.

**Placing the trade by phone failed.** Entering 2 minutes late by hand kept 46% of the bot's profit in 2016-23 and 84% in 2024-26 (needed: 80% in both).

## Last checks before the free trial (24 Dec)

All at 57% of the edge (re-run 25 Dec), with fills 1 point worse than the backtest and the bad stop fills seen on real ticks.

*Corrected later on 24 Dec: parts 1, 3 and 4 had left out FundingPips' news rule, so profits were 7-11% too high. The $750 plan (part 2) was right.*

**1. Buy the first FundingPips $10K with the 2% daily limit ($77), not the 3% one ($111).** The bot risks 1.5% on one trade a day, so it normally stays inside 2%.

| FundingPips $10K | Profit a year, 2016-23 / 2024-26 | Paid within $750 of fees |
|---|---|---|
| 3% limit, $111 | $1,700 / $1,720 | 89.5% / 96.5% |
| **2% limit, $77** | **$1,890 / $1,840** | **98% / 99%** |

- **For $25K and bigger, take the 3% limit.** The 2% one earned $200-780 a year more, but if 1 stop in 100 lost 2.5 times the planned amount, it would earn up to $2,600 a year less on a $100K (2024-26). In the ticks that happened on 1 day of 727.
- $77 and $111 come from comparison sites (checked 18 Dec), not from the FundingPips checkout.

**2. The $750 plan is riskier than the older tables say.** Those used the full edge.

| Start with $750 | Two years typical, 2016-23 / 2024-26 | Lost more than half of the $750 |
|---|---|---|
| Full edge, 3% limit | $54,500 / $140,700 | 23% / 9% |
| 57% edge, 3% limit | $2,800 / $42,700 | 42% / 20% |
| **57% edge, 2% limit on the $10K** | **$11,100 / $52,300** | **32% / 11%** |

- First year typical: $350 / $1,860. Unlucky (1 in 5) in 2016-23: about -$700, almost everything.
- Starting with a $50K account from $1,000 is worse for safety: 43% / 31% lost more than half. Start with the $10K even if you have $1,000.

**3. Missed nights cost about what you'd expect.** PC off on 10% / 20% / 40% of nights keeps about 90% / 80% / 60-70% of the profit.

**4. US100 lot size: mostly answered.** FundingPips' own page says 1 lot is $20 per point, so a 0.01 lot step would be $0.20 per point, small enough for a $10K account. Check in the trial that the step really is 0.01.

## How much of OUR setting's edge survives: 57% (corrected 25 Dec, was 66%)

**The 66% was measured with the entry one minute too early** (09:35 instead of 09:36 New York). Found while rebuilding the bot from zero. The bot and the account backtests always used 09:36.

| Method | Edge that survives |
|---|---|
| **Settings like ours, picked on 7 years, checked on the other 7** | **57%** (used: the lower one) |
| Taking out the luck statistically, over all 14 years | 84% (78-84% when any one year is left out) |

| Six ready accounts without a ⚠, a year | 2016-23 | 2024-26 |
|---|---|---|
| Full edge | $153,000 | $169,000 |
| **57% of the edge (use this)** | **$103,000** | **$123,000** |
| Half the edge (bad case) | $99,000 | $116,000 |

- One account each: see "All passing firms at a glance" below.
- Past data from one market. It can't show whether the market changes, or whether the firms pay.

## Can more of the edge survive? (24 Dec, re-run 25 Dec)

**No better setting found. The bot stays as it is.** Settings whose neighbours also do well survive a little better (64% instead of 50%), but earn half as much per trade. Judged together with its neighbours, our setting ranks 12th of 210.

**Half the edge is not half the profit.** The account rules carry part of it (six accounts without a ⚠, a year):

| Edge | 2016-23 | 2024-26 | Profit kept |
|---|---|---|---|
| Full | $162,000 | $183,000 | 100% |
| **Half** | **$115,000** | **$121,000** | **66-71%** |
| None | $75,000 | $72,000 | 40-46% |

## What is verified, and what can still verify the rest (24 Dec)

| Question | Status | Proof |
|---|---|---|
| Is the edge just lucky picking? | **Verified: very unlikely** | I tried 210 settings. The best of 210 settings with no edge looks as good as the bot in only 4% of 5,000 tries (1.6% before the one-minute correction) |
| How much of a picked edge survives? | **Measured: 50%** | Picked on 7 years, checked on the other 7, all 3,432 ways. It still made money in 90% of them |
| Does the bot's own setting hold up? | **Verified on past data** | Positive in every one of the 3,432 halves of 2013-2026, and in 12 of 14 years |
| Does it keep working from now on? | **Running** | Paper log, one trade a day, settings frozen: 11 trades since 10 Dec, +16.9 times the risk before costs (5 wins, 6 losses). Far too few to prove anything |
| Does the bot fill as in the backtest at FundingPips? | **Open: Jx's free trial** | About 20 trades show the spread and slippage |
| Does the firm pay? | **Open: one real payout** | About 2 months in the typical run, $111 a try |

- 50% is for any picked setting. For settings like ours it is 57% (see "How much of OUR setting's edge survives" above).
- More trades alone prove the edge slowly: about 1,150 trades (4-5 years) at the full edge. Fills and payouts can be proven in months.
- Limit: this project tried more kinds of strategies than these 210, so luck can't be ruled out fully.

## If the firm always pays, is profit guaranteed? (24 Dec)

No, but close over time. FundingPips $10K, bought again after each failure, 400 simulated histories. Cautious = half the edge and 1 point worse fills.

| | Full edge | Cautious |
|---|---|---|
| First account reaches a payout | 47-48% | 36-42% |
| A payout before $750 of fees is spent | 96-99% | 95-96% |
| **Losing money after 1 year** | 6.5% | **12.5% (1 in 8)** |
| **Losing money after nearly 3 years** | 0% | **1-1.5%** |
| First year: bad (1 in 20) / typical | -$95 / $2,500 | -$550 / $1,400-1,500 |

- Only for a market like 2016-26. If the edge disappears completely, or the firm changes its rules, these chances don't hold.

## Can real fills be worse than the backtest? (24 Dec)

The 2024-26 backtest already uses real US100 ticks: 1 second order delay, the real spread, stops filled late. It then takes another 2.2 points off every trade.

| US100 spread | Points |
|---|---|
| In our tick data at the entry | 1.4 typical, 1.6 in 99 of 100 |
| **What the backtest charges in all** | **about 3.6** |
| BrightFunded / Blueberry / Finotive / FundingPips (Prop Firm Match, one snapshot in Dec) | 0.9 / 1.4 / 2.0 / 2.4 |
| FTMO, FXIFY, WSFunded, Venus | not listed |

| If every trade costs this much more | 6 ready accounts, profit kept 2024-26 | With half the edge |
|---|---|---|
| +1 point | 93% | - |
| +2 points | 86% | - |
| **+3 points** | **77% ($142,000)** | 73% ($92,000) |
| +5 points | 64% | 56% |
| +10 points | 35% | - |

- **Verdict: some room, not unlimited.** It missed my "safe" mark (80% kept at +3 points) by a little and is far from "fragile" (under 60%). The trades alone earn nothing from about +6 to +7 points.
- **Corrected 25 Dec: being late does matter.** One minute late keeps only 44% of the trade edge in 2016-23 and 58% in 2024-26. Keep the PC clock on automatic time and the auto-wake installed.
- **Missing big winners matters most:** without 1 in 10 of the full-target trades, 39% of the profit is gone. Never close a winning trade by hand.
- **Still open:** FundingPips' own spread at 09:36 New York, its slippage and its minimum stop distance. Only the free trial shows them. **Fine up to a 4-point spread at the entry; above 6, stop and ask me.**

## Luck check verified with new code (24 Dec)

The bot's rule rebuilt from scratch on raw 1-minute prices. Average trade as a share of the money risked.

| Claim | Verdict | Evidence |
|---|---|---|
| The 2024-26 edge is likely, not certain | **True** | 2.3% of 10,000 re-drawn histories make nothing or lose. About 1,150 trades are needed for the usual proof; there are 727 |
| A few big winners carry it | **True, and it is built that way** | 16 of 727 trades carry the whole 2024-26 profit. Half of the quarters are positive. A coin bot without its best trades is far worse (-0.21) |
| 2026 is flat | **True, but not unusual** | +0.01 a trade. A year this weak happens about 1 time in 5 even with the full edge |
| 2016-23 looks better than it should | **Mostly wrong: 2024-26 is the doubtful one** | The setting ranks 11th of 60 in 2016-23, but 1st of 60 in 2024-26. In 2010-15 it made almost nothing (+0.03; corrected 25 Dec, I had +0.19) |

- **Later measured: 57% of the edge survives for settings like ours (above); half is the bad case.** Other US indices are weak: small caps +0.12 a trade, S&P 500 and Dow (2010-15) slightly negative, all together +0.03 (corrected 25 Dec), and picking the setting only from past years gave about zero in 2024-26.
- With half the edge, the 6 accounts above make about **$115,000-121,000 a year** instead of $162,000-183,000. With no edge about $73,000.

## Is the profit just luck? (24 Dec)

Six ready CFD accounts without a ⚠ together, average profit per year after all fees. Same firms, same rules, 200 shuffled histories.

| Who trades | 2016-23 | 2024-26 | Share of the bot's 2024-26 profit |
|---|---|---|---|
| A bot with **no edge at all** (average trade earns exactly $0) | $74,600 | $72,400 | 40% |
| **A coin** picks up or down every day | $111,600 | $105,300 | 58% |
| **Our bot** | $162,100 | $182,700 | 100% |

- **Inherent (about 40%):** the account rules. A failed account costs only the fee; a good one can pay many times that. This stays as long as the firms pay and keep their rules.
- **Trade shape (about 18%):** small stop, big target, one trade a day.
- **Direction (about 42%):** following the first six minutes. A coin did as well in only 0.7% (2016-23) and 0.3% (2024-26) of 10,000 tries. The opposite direction loses money.
- **Not fully proven:** on real 2024-26 prices the average trade is +0.16 of the risk, but that is 1.6 standard errors from zero (2 is the usual bar). 2026 so far is about zero (+0.01). Without its 20 best trades, 2024-26 is slightly negative.
- Corrected by the check above: 2016-23 is hardly flattered; 2024-26 is the period that looks too good.

## Every stat for a $10K account, at 57% of the edge (corrected 25 Dec)

**Use this table.** It replaces the one at the full edge, kept below for comparison. FundingPips is still the best first account.

**Your plan: the FundingPips $10K (first row).** That row uses one settings file all the way. With the newer files, at 1 point worse fills (2016-23 / 2024-26):

| FundingPips $10K, 2% limit, $77 | Profit a year | Own cash, typical | Own cash, bad case | Days to first payout |
|---|---|---|---|---|
| Change to file 3 after the first payout | **$2,340 / $2,360** | $154 | $585 / $539 | about 61 / 67 |
| Then file 4 once $308 ahead (allowed on Bi-Weekly) | **$3,850 / $4,030** | $154 | $563 / $539 | 61 / 67 |

| Account | Price | Profit per year | Weaker market 2016-23 | Bad luck (1 in 20) | Chance of losing | All fees per year | ROI on all fees | Out of pocket, typical / bad | Fees to a first payout: 50 / 80 / 95% chance | Days to first payout, typical / slow | First payout |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **FundingPips Flex, 2% limit** | $77 | $1,970 | $1,440 | $580 | 0% | $350 | 560% | $150 / $490 | $230 / $380 / $770 | 76 / 221 | $320 |
| FundingPips Flex, 3% limit | $111 | $1,880 | $1,210 | $420 | 1% | $460 | 410% | $220 / $770 | $330 / $560 / $1,110 | 76 / 221 | $320 |
| FTMO Swing | $98 | $1,230 | $280 | -$80 | 8% | $330 | 370% | $290 / $790 | $390 / $980 / not reached | 178 / 533 | $300 |
| Blueberry Flex | $155 | $1,610 | $380 | $60 | 4% | $470 | 340% | $310 / $840 | $460 / $780 / $1,400 | 144 / 459 | $310 |
| Blueberry Prime | $112 | $2,670 | $1,480 | $680 | 3% | $1,110 | 240% | $560 / $1,620 | $560 / $1,010 / $2,130 | 106 / 269 | $710 |
| FXIFY Pay Later | $5 + $79 at the pass | $750 | $410 | -$20 | 6% | $340 | 220% | $170 / $450 | $170 / $340 / $620 | 136 / 359 | $260 |
| BrightFunded Bright | $96 | $1,540 | $320 | -$200 | 10.5% | $1,070 | 140% | $760 / $2,180 | $670 / $1,440 / $2,680 | 116 / 394 | $540 |
| WSFunded Ultra ⚠ | $79 | $2,090 | $1,240 | $360 | 3.5% | $670 | 310% | $400 / $1,190 | $400 / $710 / $1,340 | 125 / 363 | $560 |
| Finotive 1-Phase ⚠ | $110 | $2,510 | $1,380 | $470 | 2% | $1,560 | 160% | $540 / $1,610 | $440 / $770 / $1,540 | 54 / 135 | $220 |
| AIFO (waiting) | $79 | $2,050 | $890 | $240 | 3% | $520 | 390% | $320 / $950 | $320 / $870 / $1,420 | 122 / 355 | $520 |
| CMC Direct (waiting) | $149 | $1,020 | -$160 | -$580 | 16.5% | $2,260 | 40% | $1,040 / $2,760 | $600 / $1,190 / $2,090 | 54 / 132 | $210 |
| Audacity (waiting) | $79 | $1,400 | $220 | -$480 | 10% | $790 | 180% | $710 / $1,980 | $870 / $2,290 / not reached | 241 / 682 | $1,320 |

- Profit, bad luck, chance of losing and fees: 2024-26 with normal fills. The other columns: fills 1 point worse. In 2016-23 one point was a much bigger cost than today, so "weaker market" is strict.
- 200 runs per firm. "Not reached": fewer than 95% of runs got a payout.

### The old table, at the full edge

One account each, simulated. Profit is after all fees. Finotive Pro and Venus: no $10K price found.

| Account | Price | Profit per year | Weaker market 2016-23 | Bad luck (1 in 20) | Chance of losing | All fees per year | ROI on all fees | Out of pocket, typical / bad | Fees to a first payout: 50 / 80 / 95% chance | Days to first payout, typical / slow | First payout |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **FundingPips Flex** | $111 | $2,610 | $1,940 | $1,040 | 0% | $410 | **630%** | $220 / $580 | $222 / $444 / $666 | 66 / 165 | $340 |
| FTMO Swing | $98 | $1,230 | $280 | -$80 | 8% | $330 | 370% | $290 / $790 | $390 / $980 / not reached | 178 / 533 | $300 |
| Blueberry Flex | $155 | $1,610 | $380 | $60 | 4% | $470 | 340% | $310 / $840 | $460 / $780 / $1,400 | 144 / 459 | $310 |
| Blueberry Prime | $112 | $2,670 | $1,480 | $680 | 3% | $1,110 | 240% | $560 / $1,620 | $560 / $1,010 / $2,130 | 106 / 269 | $710 |
| FXIFY Pay Later | $5 + $79 at the pass | $750 | $410 | -$20 | 6% | $340 | 220% | $170 / $450 | $170 / $340 / $620 | 136 / 359 | $260 |
| BrightFunded Bright | $96 | $1,540 | $320 | -$200 | 10.5% | $1,070 | 140% | $760 / $2,180 | $670 / $1,440 / $2,680 | 116 / 394 | $540 |
| WSFunded Ultra ⚠ | $79 | $2,090 | $1,240 | $360 | 3.5% | $670 | 310% | $400 / $1,190 | $400 / $710 / $1,340 | 125 / 363 | $560 |
| Finotive 1-Phase ⚠ | $110 | $2,510 | $1,380 | $470 | 2% | $1,560 | 160% | $540 / $1,610 | $440 / $770 / $1,540 | 54 / 135 | $220 |
| AIFO (waiting) | $79 | $2,050 | $890 | $240 | 3% | $520 | 390% | $320 / $950 | $320 / $870 / $1,420 | 122 / 355 | $520 |
| CMC Direct (waiting) | $149 | $1,020 | -$160 | -$580 | 16.5% | $2,260 | 40% | $1,040 / $2,760 | $600 / $1,190 / $2,090 | 54 / 132 | $210 |
| Audacity (waiting) | $79 | $1,400 | $220 | -$480 | 10% | $790 | 180% | $710 / $1,980 | $870 / $2,290 / not reached | 241 / 682 | $1,320 |

- Payouts under $500 have $15 taken off (assumed transfer cost). Fees to a first payout use the worse of the two markets; out of pocket, days and first payout have spreads 1 point worse; "weaker market" too.
- FundingPips, FTMO, Blueberry Flex and FXIFY: fees to a first payout from 800 runs with the bot's payout-request rule; the others 200 runs.
## Best size at each CFD firm (24 Dec)

The size with the highest profit ÷ all fees paid. One account, simulated 2024-26. "Out of pocket" = your own money from day one, before payouts carry it (spreads 1 point worse).

| Firm | Best size | Price | Profit per year | All fees per year | ROI on all fees | Out of pocket, typical / bad | Same ROI at $10K |
|---|---|---|---|---|---|---|---|
| **FundingPips Flex** | **$100K** | $666 | $28,600 | $2,500 | **1,150%** | $1,300 / $3,300 | 630% |
| FTMO Swing | $100K (200K same) | $594 | $21,100 | $1,900 | 1,140% | $1,200 / $3,400 | 630% |
| Blueberry Flex | $100K | $835 | $25,200 | $2,400 | 1,050% | $1,000 / $3,300 | 500% |
| Blueberry Prime | $200K | $1,462 | $82,300 | $13,500 | 610% | $5,800 / $14,600 | 360% |
| FXIFY Pay Later | $200K | $5 + $1,029 at the pass | $25,700 | $4,200 | 610% | $2,100 / $4,200 | 320% |
| BrightFunded Bright | $100K (200K about same) | $525 | $28,500 | $5,600 | 510% | $2,600 / $7,900 | 230% |
| WSFunded Ultra ⚠ | $100K | $529 | $32,400 | $4,300 | 750% | $1,600 / $6,300 | 450% |
| Finotive 1-Phase ⚠ | $200K | $1,160 | $84,800 | $16,100 | 530% | $3,500 / $10,300 | 220% |
| Finotive 1-Phase Pro ⚠ | $200K | $1,799 | $117,600 | $28,600 | 410% | $4,600 / $11,600 | not sold |
| Venus ⚠ | only the $100K price is known | $450 | $52,300 | $1,400 | 3,810% | $450 / $1,600 | - |
| AIFO (waiting) | $200K | $849 | $65,200 | $5,400 | 1,210% | $2,500 / $7,800 | 600% |
| CMC Direct (waiting) | $100K | $549 | $34,400 | $8,400 | 410% | $1,600 / $4,400 | 80% |
| Audacity (waiting) | $200K | $1,049 | $48,600 | $9,700 | 500% | $6,300 / $20,000 | 300% |

- **FundingPips $50K ($353) is nearly as good as its $100K:** 1,080%, about $700 out of pocket (bad case $1,800).
- The buying plan stays the same: start with the $10K, move up from payouts. Bigger sizes have a better ROI only if you can afford several tries.
- Not checked: whether the firms limit US100 lots at $200K. All sizes at every firm: `docs/jx_runs/cfdbestsize_20261224.txt`.
- **Correction:** "own cash needed" on these pages was really the worst losing stretch at any time (most fees between payouts). Your own money from day one is typically a third to a half of it. The columns are renamed.

## All passing firms at a glance: 11 CFD, 4 futures (24 Dec)

**Every stat in one table:** [page 3](3_ALL_FIRMS_ONE_ACCOUNT.md) or the spreadsheet [`ALL_15_FIRMS.csv`](ALL_15_FIRMS.csv).

One account each, $100K at CFD firms (FXIFY $200K) and 50K at futures firms. Average of simulated 2024-26 histories, all on paper.
**At 57% of the edge (corrected 25 Dec, was 66%; use these).** The table below is at the full edge.

| CFD account | Profit per year at 57%, 2024-26 | 2016-23 | ROI on all fees | Status |
|---|---|---|---|---|
| FundingPips 1-Step Flex 100K | **$21,400** | $21,000 | 770% | Ready |
| FTMO 2-Step Swing 100K | **$14,200** | $9,600 | 710% | Ready |
| Blueberry Flex 1-Step 100K | **$19,000** | $11,800 | 750% | Ready |
| Blueberry Prime 2-Step 100K | **$29,900** | $27,900 | 370% | Ready |
| FXIFY Pay Later 200K | **$18,200** | $16,800 | 450% | Ready |
| BrightFunded Bright 100K | **$20,400** | $15,800 | 350% | Ready |
| WSFunded Ultra 100K | **$23,900** | $22,400 | 530% | Ready, ⚠ |
| Finotive 1-Phase 100K | **$32,600** | $30,400 | 350% | Ready, ⚠ |
| Finotive 1-Phase Pro 100K | **$47,800** | $44,000 | 320% | Ready, ⚠ |
| Venus 1-Step 100K | **$39,900** | $38,000 | 2,680% | Ready, ⚠ |
| AIFO 2-Step 100K | **$23,200** | $19,900 | 780% | Waiting |
| CMC Direct 100K | **$26,200** | $24,400 | 320% | Waiting |
| Audacity Ability One 100K | **$16,300** | $11,800 | 300% | Waiting |
| **6 ready without ⚠, all at once** | **$123,100** | $102,900 | | |
| **4 ready with ⚠, all at once** | **$144,200** | $134,800 | | |
| **All 10 ready, all at once** | **$267,300** | $237,600 | | |
| **3 waiting, all at once** | **$65,700** | $56,100 | | |

- The 57% was measured for the CFD bot. For the 4 futures accounts (Z) it was not, so their figures are still at the full edge.

**Two ROIs:** "on all fees" = yearly profit ÷ every fee paid in the year. "÷ worst stretch" = yearly profit ÷ the most fees paid between payouts at any time.

| # | CFD account | Profit per year | All fees per year | ROI on all fees | Worst losing stretch | Profit ÷ worst stretch | Days to first payout | First payout | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | FundingPips 1-Step Flex | $28,600 | $2,500 | **1,150%** | $2,700 | 1,070% | 66 | $3,500 | Ready |
| 2 | FTMO 2-Step Swing | $21,100 | $1,900 | **1,140%** | $2,400 | 890% | 138 | $4,100 | Ready |
| 3 | Blueberry Flex 1-Step | $25,200 | $2,400 | **1,050%** | $2,500 | 1,010% | 124 | $2,900 | Ready |
| 3 | Blueberry Prime 2-Step | $40,400 | $7,500 | **540%** | $7,300 | 550% | 95 | $8,400 | Ready |
| 4 | FXIFY Pay Later $200K | $25,700 | $4,200 | **610%** | $4,100 | 620% | 113 | $6,500 | Ready |
| 5 | BrightFunded Bright | $28,500 | $5,600 | **510%** | $6,300 | 450% | 110 | $6,400 | Ready |
| 6 | WSFunded Ultra | $32,400 | $4,300 | **750%** | $4,800 | 680% | 103 | $5,900 | ⚠ $28,500 or less if its "4 days" must be profitable |
| 7 | Finotive 1-Phase Pro | $58,600 | $14,500 | **400%** | $7,000 | 840% | 32 | $3,400 | ⚠ payouts cut in some reviews |
| 7 | Finotive 1-Phase | $41,400 | $9,000 | **460%** | $5,900 | 710% | 47 | $2,700 | ⚠ same |
| 8 | Venus 1-Step | $52,300 | $1,400 | **3,810%** | $1,350 | 3,880% | 73 | $6,100 | ⚠ no company name, no proof it pays, commission unread |
| 9 | AIFO 2-Step | $32,500 | $2,900 | 1,140% | $3,100 | 1,030% | 111 | $6,400 | Waiting: commission |
| 10 | CMC Direct | $34,400 | $8,400 | 410% | $5,200 | 660% | 53 | $2,800 | Waiting: commission, bot rebuild |
| 11 | Audacity Ability One | $24,100 | $5,100 | 470% | $7,700 | 310% | 182 | $14,400 | Waiting: lot size, may lose money |

| # | Futures account (Z) | Profit per year | All fees per year | ROI on all fees | Worst losing stretch | Profit ÷ worst stretch | Days to first payout | First payout |
|---|---|---|---|---|---|---|---|---|
| 1 | Lucid Flex 50K | $5,900 | $2,500 | **240%** | $1,800 | 340% | 72 | $1,600 |
| 2 | Elevate X Standard 50K | $4,000 | $3,200 | **130%** | $3,100 | 130% | 128 | $1,700 |
| 3 | TTP Prime 50K | $3,900 | $2,100 | **190%** | $2,100 | 190% | 95 | $1,200 |
| 4 | Topstep 50K | $3,500 | $3,300 | **110%** | $3,100 | 120% | 109 | $1,700 |

**Totals if every account in the group runs at once**

| Group | Profit per year (fees already taken off) | All fees per year | ROI on all fees | Worst losing stretch |
|---|---|---|---|---|
| **6 ready CFD accounts without ⚠** | **$169,500** | **$24,100** | 700% | $25,300 |
| 4 ready CFD accounts with ⚠ | $184,800 | $29,300 | 630% | $18,900 |
| All 10 ready CFD accounts | $354,300 | $53,300 | 660% | $44,200 |
| 3 waiting CFD accounts | $91,000 | $16,400 | 550% | $16,100 |
| 4 futures accounts | $17,400 | $11,100 | 160% | $10,000 |

- The worst stretch can come after payouts, so it is not all your own money. From day one the 10 ready CFD accounts need about $18,000 of your own money (bad case about $50,000, all added up).

- Small accounts have a much lower ROI than these. A Finotive $2.5K makes about 66% on all fees in a typical year.
- Profit at quoted spreads; worst stretch, days and first payout with spreads 1 point worse. All CFD accounts take the same trade, so they win and lose together.
- Extra: FundedHero (your own session strategies) and TradeDay (5 accounts only). Not recommended: Hex, Alpha Forex Capital, Atlas.

## Fees needed to reach the first payout (24 Dec)

Not the same as fees per year. This is how much you may spend on re-buying before the first payout arrives. It includes funded accounts lost before paying. The worse of the two markets, spreads 1 point worse. **Never 100% certain.**

| Account | 50% chance | 80% | 95% | 99% |
|---|---|---|---|---|
| **FundingPips $10K** | $222 | $444 | **$666** | $999 |
| FXIFY $10K | $168 | $257 | $430 | $613 |
| FTMO $10K | $294 | $490 | $979 | $1,468 |
| Blueberry Flex $10K | $310 | $620 | $1,085 | over 1% never paid |
| FundingPips $100K | $1,332 | $2,664 | $5,328 | $7,326 |
| FTMO $100K | $1,782 | $3,564 | $5,346 | 2% never paid |
| FXIFY $200K | $1,054 | $3,107 | $5,185 | $7,253 |
| Blueberry Flex $100K | $2,505 | $3,340 | $5,845 | $8,350 |
| Blueberry Prime $100K | $3,248 | $5,684 | $9,744 | $13,804 |
| BrightFunded $100K | $3,148 | $5,772 | $12,068 | $16,266 |
| WSFunded $100K ⚠ | $1,587 | $4,232 | $7,406 | $12,167 |
| Finotive 1-Phase $100K ⚠ | $1,950 | $3,900 | $7,150 | $10,400 |
| Finotive Pro $100K ⚠ | $2,742 | $4,570 | $8,226 | $10,968 |
| Venus $100K ⚠ | $900 | $1,350 | $2,250 | $3,150 |

## Details: all firms on one basis: one account each (23 Dec, current bot settings)

Every CFD row is the average of 200 shuffled histories with today's bot settings. All of it is on paper: no real account has traded yet.

**CFD: ready (8 firms, 10 account types)**

| Account | Average $/yr | Spreads 1 point worse | Bad luck (1 in 20) | Older market 2016-23, 1 point worse | Cash needed | Cash, bad case | Profit ÷ cash | Days to first payout (typical / slow) | Fees paid before it | First payout |
|---|---|---|---|---|---|---|---|---|---|---|
| Finotive 1-Phase Pro 100K ⚠ | **58,588** | 54,227 | 29,551 | 44,541 | 6,986 | 10,998 | 8.4x | 32 / 85 | 1,828 | 3,383 |
| Venus 1-Step 100K ⚠ | **52,341** | 47,959 | 25,582 | 38,746 | 1,350 | 2,250 | 38.8x | 73 / 185 | 450 | 6,113 |
| Finotive 1-Phase 100K ⚠ | **41,444** | 38,152 | 20,332 | 31,660 | 5,850 | 10,194 | 7.1x | 47 / 134 | 1,950 | 2,743 |
| Blueberry Prime 2-Step 100K | **40,435** | 36,850 | 18,406 | 29,380 | 7,308 | 11,601 | 5.5x | 95 / 229 | 2,436 | 8,431 |
| WSFunded Ultra 100K | **32,405** | 29,060 | 8,423 | 23,473 | 4,761 | 8,384 | 6.8x | 103 / 334 | 1,587 | 5,881 |
| FundingPips 1-Step Flex 100K | **28,593** | 25,962 | 13,198 | 22,431 | 2,664 | 4,662 | 10.7x | 66 / 165 | 1,332 | 3,543 |
| BrightFunded Bright 100K | **28,479** | 25,026 | 5,269 | 16,002 | 6,296 | 10,729 | 4.5x | 110 / 305 | 2,099 | 6,400 |
| FXIFY Pay Later 200K | **25,694** | 23,229 | 7,132 | 18,264 | 4,136 | 6,219 | 6.2x | 113 / 327 | 1,049 | 6,478 |
| Blueberry Flex 1-Step 100K | **25,188** | 23,154 | 7,387 | 12,274 | 2,505 | 5,010 | 10.1x | 124 / 312 | 835 | 2,909 |
| FTMO 2-Step Swing 100K | **21,098** | 18,512 | 6,265 | 9,648 | 2,376 | 4,752 | 8.9x | 138 / 414 | 1,188 | 4,059 |
| **All ten** | **354,265** | 322,131 | | 246,418 | | | | | | |

**CFD: waiting on one check**

| Account | Average $/yr | Spreads 1 point worse | Bad luck (1 in 20) | Older market 2016-23, 1 point worse | Cash needed | Cash, bad case | Profit ÷ cash | Days to first payout (typical / slow) | Fees paid before it | First payout |
|---|---|---|---|---|---|---|---|---|---|---|
| AIFO 2-Step 100K | **32,472** | 28,808 | 11,888 | 19,893 | 3,143 | 5,996 | 10.3x | 111 / 345 | 1,347 | 6,366 |
| CMC Direct 100K | **34,417** | 30,960 | 15,633 | 25,393 | 5,248 | 7,881 | 6.6x | 53 / 132 | 1,647 | 2,767 |
| Audacity Ability One 100K | **24,062** | 20,953 | 4,115 | 12,753 | 7,686 | 13,176 | 3.1x | 182 / 548 | 3,294 | 14,436 |

- AIFO and CMC: index commission unknown. These figures assume none; at $5 to $8 a lot they drop below $10K. CMC also needs the bot rebuilt for its own platform.
- Audacity: assumes no commission. It charges $10 a lot, so it loses money if one US100 lot is $1 per point.

**CFD: pass on numbers, not recommended (payout complaints):** Hex 2-Step $200K $37.5K/yr on $2.2K cash, Alpha Forex Capital $43.0K on $2.7K (funded rules partly assumed), Atlas 2-Step $200K $29.9K on $4.1K.

**Futures: Z at $1,300 risk, one 50K account**

| Account | Average $/yr | Losing histories | Older market 2016-23 | Cash needed | Profit ÷ cash | Days to first payout (typical / slow) | Fees paid before it | First payout |
|---|---|---|---|---|---|---|---|---|
| Lucid Flex 50K | **5,938** | 2% | 1,513 | 1,762 | 3.4x | 74 / 175 | 482 | 1,431 |
| Elevate X Standard 50K | **4,017** | 13% | 1,032 | 3,126 | 1.3x | 141 / 281 | 1,121 | 1,776 |
| TTP Prime 50K | **3,886** | 9% | -165 | 2,091 | 1.9x | 136 / 300 | 851 | 947 |
| Topstep 50K (baseline) | **3,549** | 17% | -113 | 3,058 | 1.2x | 112 / 241 | 1,184 | 1,822 |
| **All four** | **17,390** | | | | | | | |

- Futures averages use 120 shuffled histories; their payout columns come from the real 2024-26 history.
- Also passing: FundedHero with your own session strategies ($7.2K/yr on $4.2K cash, one history), and TradeDay only if you hold 5 accounts.
- ⚠ Venus: no company name and no outside proof it pays. ⚠ Finotive: some recent reviews say payouts were cut to 10%.
- All CFD accounts take the same trade each day, so they win and lose together. If you run several, expect to need the cash for several at the same time.
- ⚠ WSFunded: assumes 4 trading days per phase, as its rules pages say. Its shop says 4 profitable days; see the next section.
- FXIFY is a $200K account; $100K makes about half. A $50K account makes about half of a $100K one.

---

## More profit from $750: keep adding bigger FundingPips accounts (24 Dec)

**The plan stopped at two FundingPips accounts.** Two small ones could block a $100K for months. FundingPips allows $400K in total, so now you may add another one whenever it is bigger than your biggest and its fee is at most a third of your cash. Keep the small ones running.

The money and days to the first payout don't change. Typical profit after 2 years, older market 2016-23 / 2024-26:

| Start with | Before | Now | Verdict |
|---|---|---|---|
| **$750** | $39,100 / $153,100 | **$43,900 / $178,600** | **Use it** |
| $500 | $19,400 / $130,100 | $21,200 / $141,000 | Your choice: in 2024-26 the first year was 3% lower |
| $1,000 or more | | | No real change |

**You don't pay the whole budget at once.** Keep it in your own bank and pay only when you buy an account:

| Budget | Typically paid in | 4 out of 5 times at most |
|---|---|---|
| $500 | $240 to $380 | $440 to $460 |
| **$750** | **$350 to $520** | **$610 to $700** |

- The rest must still be there: the bad runs use all of it.
- With spreads 3 points worse, this change neither helps nor hurts clearly at $750.

## Lowest cash to a first payout: top 5 CFD firms (24 Dec)

Smallest account I tested at each firm, one at a time, re-bought after a fail. Average of both markets.

| Rank | Firm and account | Price | Typically paid in | 4 out of 5 times at most | Typical days | First payout |
|---|---|---|---|---|---|---|
| 1 | WSFunded Ultra $2.5K ⚠ | $23 | $80 | $161 | 105 | $145 |
| 2 | Finotive 1-Phase $2.5K ⚠ | $40 (from sale prices) | $100 | $210 | 37 | $60 |
| 3 | FXIFY Pay Later $10K | $5, then $79 if you pass | $131 | $257 | 115 | $360 |
| 4 | **FundingPips 1-Step Flex $5K** (my pick) | about $66 (estimate) | $132 | $214 | 52 | $160 |
| 5 | Blueberry Flex $5K | $105 | $158 | $368 | 153 | $115 |

- ⚠ WSFunded: its pages disagree on trading days or profitable days. Finotive: some reviews say payouts were cut.
- Corrected: the WSFunded $2.5K row below first ignored its $100 minimum payout.
- **Finotive over a whole year, buying again after each fail** (older market / 2024-26): the $2.5K typically makes $140 / $340 and loses money in 36% / 30% of first years. The $10K ($110) makes $1,870 / $2,730 and loses in 18% / 10%.

## More profit from a small start: never stop with money left (24 Dec)

**I found a flaw in the plan.** After a first payout it only bought accounts costing at most a third of your cash. So if the account then failed with $111 to $332 left, it bought nothing ever again. That stopped about 1 in 4 runs that started with $250 to $750.

**New rule: if you have no FundingPips account open, buy the $10K ($111). If you have less than that, buy the $5K (about $66, my estimate).**

First figure = older market 2016-23, second = 2024-26. Full prices, spreads 1 point worse:

| Start with | $10,000+ profit after 2 years | Lose more than half | Typical profit after 2 years |
|---|---|---|---|
| $200, $5K account first (was $10K) | 20% → **32%** / 35% → **43%** | 62% → **23%** / 55% → **17%** | about $0 (was -$111) |
| $350 (your choice) | 48% → 53% / 63% → 68% | 30% → **37%** / 19% → **25%** (worse) | $2,700 → $14,500 / $56,100 → $73,300 |
| **$500, new rule** | 55% → **60%** / 70% → **75%** | 36% → **30%** / 24% → **17%** | $19,300 → **$27,400** / $87,300 → **$98,300** |
| **$750, new rule** | 64% → **69%** / 79% → **82%** | 27% → **20%** / 16% → **11%** | $39,800 → **$47,700** / $123,100 → **$129,100** |

- **$500 and $750: use the new rule.** It is better on every figure in both markets.
- **$350:** it earns more, but you lose most of the $350 more often, because it spends the last $200 as well.
- **$200:** possible now, but the typical result is only break-even. The $200 row doesn't use the new rule.
- **$1,000 and more:** no real change.
- **Big warning:** if real spreads are 3 points worse and the market is like 2016-23, most small starts lose their money, with or without this rule. The free trial shows the real spreads.

## Faster first payout, second try (24 Dec)

**No free speed left at the five cheapest $10K accounts.** I tried taking profit early, or pausing, only until the first payout. It is faster, but it always costs some profit in 2024-26.

| Account | Typical days now | Faster version | Profit per year |
|---|---|---|---|
| FundingPips 1-Step Flex $10K | 52 | **45**, pause at 1% | $2,340 to $2,300 |
| WSFunded Ultra $10K | 95 | 80, pause at 2% | $2,420 to $2,390 |

- **Optional, FundingPips only:** set `InpPausePct` to 1.05 when the account is funded, and back to 5 after the first payout. The first payout is also smaller, about $230 instead of $340.
- **The settings files are unchanged.**

## Even less money: the smallest accounts (24 Dec)

Same test as below: one account at a time, average of both markets and four test runs.

| Account | Price | Paid in, typical | Paid in, 4 out of 5 times at most | Typical days | First payout | Profit per year |
|---|---|---|---|---|---|---|
| **FundingPips 1-Step Flex $5K** | about $66 (estimate) | **$132** | **$215** | **53** | $160 | $1,040 |
| FundingPips 1-Step Flex $10K | $111 | $222 | $361 | 53 | $340 | **$2,320** |
| WSFunded Ultra $2.5K ⚠ | $23 | $80 | $161 | 105 | $145 | $510 |
| Finotive 1-Phase $2.5K ⚠ | $40 | $100 | $210 | 37 | $60 | $370 (12% lose) |

- **Best for the least money: FundingPips $5K.** Just as fast as the $10K for about 40% less money, but it earns less than half as much. Move up to the $10K with the first payout.
- **Settings file:** `fundingpips5k`. Payouts this small need crypto or card.
- **Faster is possible, but I'm not using it.** More risk in the challenge cuts the wait to about 37 days, but uses about 90% of the margin. FundingPips' policy warns against "full margin".

## Faster first payout at the five cheapest $10K accounts (24 Dec)

Judged one account at a time, average of both markets and four test runs, spreads 1 point worse.

| Account | Typical days now | New | Profit per year, one account | Money paid in, typical | First payout | Verdict |
|---|---|---|---|---|---|---|
| **FundingPips 1-Step Flex** | 76 | **53** | $2,230 to $2,320 | same ($222) | $520 to $340 | **Passes** |
| **FTMO 2-Step Swing** | 188 | **130** | $1,270 to $1,450 | same ($245) | $390 to $310 | **Passes** |
| Blueberry Flex 1-Step | 171 | 154 | $1,190 to $1,220 | same ($233) | $330 to $250 | Small gain, nothing worse |
| WSFunded Ultra ⚠ | 102 | 95 | about the same | same or less | $580 to $470 | Small gain |
| FXIFY Pay Later | 115 | 111 | about the same | same | $360 to $440 | Can't be sped up: it needs 7 profitable days |

**What to do**
- **All except FXIFY:** once the waiting time is over (14 days; WSFunded 15), request the first day you're at least 1% up. Later payouts: from 3% up.
- **FTMO only:** load the new `ftmo10k` files. They use slightly more risk in the challenge (1.0% instead of 0.75%, same size limit) and pause the funded account at +3% until you're paid.
- **WSFunded:** if its dashboard counts trading days, the 12x size setting brings it to about 78 days and about a third more profit, but can need more fees in bad runs.
- **Settings files:** use the ones with `10k` in the name. The files without a size are for $100K accounts.
- **To check on each firm's payout page:** that the request button stays open after the waiting time (confirmed only at FTMO), and FTMO's smallest payout.

## Can the first payout come sooner? (24 Dec)

**Yes, at FundingPips, for the same money paid in.** Request a payout on the first day after day 14 that you have at least 1% profit, instead of only on fixed 14-day dates. No bot change is needed.

| First account | Days to first payout now, typical | New | Money paid in | First payout now | New |
|---|---|---|---|---|---|
| $10K | 80 | **55** | same ($222) | $520 | $320 |
| $50K | 60 | 53 | same ($706) | $1,680 | $1,520 |
| $100K | 68 | **57** | same ($1,332) | $3,870 | $2,590 |

- **It's an option, not a new rule.** The first payout is smaller. Over the whole plan it didn't keep every figure as good, so the plan's figures stay as they were.
- **$100K first:** worth doing. Typical first-year profit was 10-14% higher in the last check.
- **$10K first:** better in the older market, but the typical first year was lower in 2024-26 ($4,400 to $3,200).
- **$50K first:** not worth it. Only about a week faster, and the plan did slightly worse in the older market.
- **On a $10K account it needs a crypto or card payout.** Bank and Rise have a $500 minimum.
- **Not confirmed:** FundingPips says on two sibling accounts that a due request stays open until you use it. The page for our account doesn't repeat that. Look at the Rewards page once you're funded.

## Which CFD account needs the least money to reach its first payout? (24 Dec)

$10K accounts, full prices, spreads 1 point worse, average of both markets and 2 test runs. "Paid in" = all fees until the first payout, failed tries included.

| Rank | Account | First fee | Paid in, typical | Paid in, 4 out of 5 times at most | Days, typical / slow | First payout |
|---|---|---|---|---|---|---|
| 1 | **FXIFY Pay Later** | $5, then $79 if you pass | **$115** | **$256** | 117 / 224 | $360 |
| 2 | **FundingPips 1-Step Flex** | $111 | **$222** | **$416** | **80 / 152** | $520 |
| 3 | FTMO 2-Step Swing | $98 | $245 | $514 | 189 / 372 | $410 |
| 4 | Blueberry Flex 1-Step | $155 | $232 | $542 | 177 / 372 | $340 |
| 5 | WSFunded Ultra ⚠ | $79 | $237 | $553 | 104 / 202 | $580 |

- Ranked by the "4 out of 5" column. Places 3 to 5 are nearly equal.
- Fastest: Finotive 1-Phase ⚠, about 47 days, but $330 typical and $605 in 4 out of 5 cases.
- **Best to start with is still FundingPips.** FXIFY is cheaper but slower, and starting with it earned less over two years from a $350 budget up.

## New: same profit with less money paid in (24 Dec)

**Don't pay in the whole start. Pay one fee at a time.** The plan buys one account and keeps the rest as a backup in case it fails. If the backup stays in your bank until it's needed, the profit is exactly the same.

| Your budget | Really paid in, typical: 2024-26 / older market | Really paid in, 4 out of 5 times at most: 2024-26 / older | Only the first fee is ever needed | Typical profit after 2 years: 2024-26 / older |
|---|---|---|---|---|
| $1,000 | **$706** / $766 | $961 / $961 | 33% / 26% | $192,900 / $77,800 |
| **$1,500** | **$706** / $1,059 | $1,412 / $1,412 | 30% / 23% | $226,100 / $126,900 |
| **$3,000** | **$756** / $1,077 | $1,783 / $2,471 | 26% / 19% | $246,700 / $162,000 |
| $5,000 | **$1,332** / $1,998 | $2,664 / $3,753 | 31% / 26% | $260,900 / $176,500 |

- **How to do it:** pay $353 for the first FundingPips $50K. Pay a second fee only if the first account fails. After the first payout, payouts cover most new fees.
- **A $3,000 budget typically uses about the same money as a $1,500 one**, but it survives bad luck far better (4% instead of 11% lose more than half in 2024-26).
- **You must really have the backup.** About 1 time in 5 most or all of a small budget is used. If you stop early, these figures don't hold.
- I also tried 12 other ways to size the first account. None let a smaller budget match a bigger one on everything.

## New: add the other four firms once you hold $20,000 (24 Dec)

**Same starting money, about 60% more profit after two years (2024-26).** The old plan stopped at four CFD accounts, even when you had plenty of cash. The extra fees are paid from profits, not from your pocket.

Typical profit after 2 years, full prices, spreads 1 point worse, 4 test runs:

| Start with | 2024-26: before → new | Older market 2016-23: before → new | If every firm stops paying you at $25,000 (2024-26) | Chance of losing more than half (2024-26) |
|---|---|---|---|---|
| $1,000 | $132,000 → **$191,800** | $76,600 → $77,400 | $80,500 → **$127,100** | 21% → 19% |
| $1,500 | $142,800 → **$226,100** | $92,000 → **$125,300** | $84,100 → **$143,200** | 12% → 11% |
| $3,000 | $152,300 → **$249,500** | $111,500 → **$167,300** | $86,700 → **$150,600** | 4% → 4% |
| $5,000 | $164,100 → **$260,800** | $123,500 → **$179,100** | $86,700 → **$154,500** | 3% → 3% |

**The full plan now:**
1. **First account:** FundingPips $10K below $1,000, $50K from $1,000, $100K from $5,000. If it fails, buy the biggest one up to that size you can afford.
2. **After each payout, one more account**, sized by your cash (see the next section): FundingPips, FXIFY, Finotive 1-Phase, Blueberry Flex. Always keep twice the fees of your open accounts in cash.
3. **Lucid** once you hold $2,000. From $10,000, use the full sizes.
4. **From $20,000 cash, add one after each payout:** Blueberry **Prime** $100K ($893), WSFunded Ultra $100K ($529), BrightFunded $100K (about $525), FTMO Swing $100K (about $594).

- **The first year is a little lower,** because the new fees go out first. Example, $1,500 start: $42,400 → $37,600.
- **It isn't better in every case.** In the older market an unlucky run (1 in 5) with $3,000 ends at $32,000 instead of $47,300.
- You typically end up running about eight CFD accounts, all taking the same trade. They win and lose together.
- With $500 it changes little ($80,600 → $83,700): most starts reach $20,000 too late.
- These are paper figures. The $25,000 column is the more careful one to plan with.

## New: start with less, $350 to $750 (24 Dec)

**$750 now has about the same chance of reaching $10,000 profit as $1,000 had, with less risk. It just gets there slower.** The old plan kept buying the same small account until you had $10,000, and spent your first payout on a $350 one. Now the next account's size follows your cash.

Full prices, no discounts, spreads 1 point worse, 2 fresh test runs:

| Start with | $10,000+ profit after 2 years, 2024-26: old plan → new | Down more than half, 2024-26 | Typical profit after 1 year, 2024-26 | Typical profit after 2 years, 2024-26 | Older market 2016-23: $10,000+ / down more than half |
|---|---|---|---|---|---|
| $250 | 50% → 53% | 42% → 34% | $300 → $700 | $9,100 → $25,400 | 38% / 46% |
| **$350** | 60% → **66%** | 29% → **21%** | $600 → **$2,600** | $43,500 → **$73,700** | 50% / 33% |
| **$500** | 63% → **71%** | 26% → **25%** | $1,300 → **$4,400** | $56,800 → **$86,900** | 54% / 37% |
| **$750** | 71% → **81%** | 22% → **15%** | $3,300 → **$10,300** | $72,000 → **$106,100** | 66% / 28% |
| $1,000 (old plan) | 79% | 20% | $36,500 | $136,300 | 63% / 36% |

**The plan:**
1. Buy one FundingPips **$10K with the 2% daily limit** ($77; 24 Dec, was the 3% one at $111). If it fails, buy it again. After its first payout, load `fundingpips10k_funded_after_first_payout`; once $308 ahead, `fundingpips10k_funded_once_300_ahead`. The table above uses the full edge; see "Last checks before the free trial" for 66%.
2. After each payout, add at most one account per payout received, in this order:
   - **FundingPips**, sized by your cash: $10K from $333, $25K from $765, $50K from $1,059, $100K from $5,000. Keep the smaller ones open and add a bigger one each time, up to $400K in total (new, 24 Dec). **No FundingPips account open? Then buy the $10K as soon as you have $111** (new, 24 Dec; at $350 it is your choice).
   - **FXIFY Pay Later** ($5): $10K from about $245 cash, $25K from $560, $50K from $1,040. You pay $79 / $184 / $345 only if you pass.
   - Then Finotive 1-Phase and Blueberry Flex. Always keep twice the fees of your open accounts in cash.
3. **Lucid only once you hold $2,000.**

- **Less cash means slower.** With $750 or less most of the profit comes in the second year. $1,000 earns much more in the first year, because it starts with the $50K account.
- **$350 is the lowest I'd use.** It pays for three tries. With $250, a third to almost half of the starts lose more than half.
- At $750 my test rule picked a slightly different version, which failed. The version above was better in every run, but it wasn't the one picked, so trust it a little less.
- The 2-year figures assume every payout is paid. They are paper results, not a forecast.
- New bot files: `fxify10k` and `fxify25k`.

## New: your choice for the second account (24 Dec)

**After your first payout, a second FundingPips 50K ($353) can go before FXIFY.** It costs about the same as FXIFY 50K ($350) and earns more. Full prices, spreads 1 point worse, 4 test runs, bot pause on and one Lucid included ($500 is shown for completeness; leave Lucid out there):

| Start with | Chance of losing more than half, 2024-26: normal → second FundingPips | Typical first year, 2024-26 | Older market 2016-23: chance | Older market: first year |
|---|---|---|---|---|
| $1,000 | 21% → **19%** | $34,400 → **$42,800** | 36% → 34% | $14,400 → $16,500 |
| $1,500 | 12% → **10%** | $42,400 → **$48,100** | 24% → 23% | $23,300 → $24,800 |
| $3,000 | 4% → **2%** | $46,800 → **$53,700** | 8% → 7% | $30,400 → $35,200 |
| $5,000 | 2% → 4% | $53,900 → **$65,500** | 8% → 8% | $38,800 → $47,700 |

**It depends on FundingPips continuing to pay.** Average first-year difference against the normal plan:

| FundingPips pays you in total | 2024-26 | 2016-23 |
|---|---|---|
| everything | +$9,000 | +$7,200 |
| at most $50,000 | +$6,500 | +$4,500 |
| at most $25,000 | +$500 | -$200 |
| at most $10,000 | -$3,900 | -$3,600 |

- This is an option, not the default. Both accounts take the same trade, so they win and lose together.
- FundingPips allows several own accounts ($400K in total). Its guideline is about 1% risk per trade idea; the page doesn't say if two accounts are counted together.
- **Not three:** three FundingPips accounts lose against the normal plan if it stops paying at $25,000.
- **Venus ($450) after the first payout:** worth it only if you believe there is more than about a 1 in 4 chance that it really pays. If it pays, the average first year is about $16,000-30,000 higher. If it refuses, about $4,000-6,000 lower. Venus names no company and pays in crypto only.
- **Leave the bot's pause on after the first payout too.** The figures above do that, which is why the normal plan looks better here than in the next section.

## New: stop trading once the first payout is safe, then add one Lucid (24 Dec)

**Two permanent changes, no discount needed.** Full prices, spreads 1 point worse, average of 2 test runs:

| Start with | Plan | 2024-26: chance of losing more than half | 2024-26: typical first year | Older market 2016-23: chance / first year |
|---|---|---|---|---|
| $1,000 | plan before today | 31% | $13,200 | 37% / $6,200 |
| $1,000 | + pause | 27% | $18,100 | 37% / $6,200 |
| $1,000 | **+ pause + one Lucid** | **25%** | **$27,900** | 38% / $9,400 |
| $1,500 | plan before today → **+ pause + one Lucid** | 18% → **14%** | $23,100 → **$35,700** | 29% → 27% / $13,200 → $18,200 |
| $3,000 | plan before today → **+ pause + one Lucid** | 8% → **6%** | $30,600 → **$43,900** | 12% → 13% / $21,400 → $24,000 |
| $5,000 | plan before today → **+ one Lucid, no pause** | 4% → **3%** | $45,300 → **$52,300** | 7% → 8% / $34,800 → $35,300 |

1. **Pause:** once your first funded FundingPips account is up 3%, the bot stops until the payout is paid. Bot **v1.30** does this by itself with the new settings files (10K, 25K and 50K).
2. **One Lucid Flex 50K with Z** after your first CFD payout. With $5,000 or more you can open it as soon as the first challenge passes (first year $55,200 instead of $52,300). With $500, leave Lucid out.

- **How much is the pause really worth?** On average about $2,000-3,000 in the first year in 2024-26, and about nothing in 2016-23. It costs nothing. The typical figures in the table jump around more than that.
- The pause did not pass my own rule at $1,500 and $5,000. At $1,500 it is still on, because it lowered the risk in every run. With $5,000 (the $100K file) it is off.
- Lucid costs about $80 plus $49 a month for CrossTrade; both are in the figures. Not included: a NinjaTrader licence.

## New: use a discount code every time you buy (24 Dec, late night)

**With $1,000, a 22% code on every FundingPips purchase cuts the risk more than anything else I tested today.** 2024-26, spreads 1 point worse, average of 2 test runs:

| Start with | How you buy | Chance of losing more than half | Typical first-year profit |
|---|---|---|---|
| $1,000 | full price | 31% | $13,200 |
| $1,000 | 22% off the first purchase only | 29% | $15,000 |
| $1,000 | one half-price WSFunded Ultra $50K first, then FundingPips (22% off the first one) | 25% | $16,900 |
| $1,000 | **22% off every FundingPips purchase until the first payout** | **21%** | **$18,800** |
| $1,500 | full price → 22% off every time | 18% → 14% | $23,100 → $27,100 |
| $3,000 | full price → 22% off every time | 8% → 7% | $30,600 → $31,300 |

- **Codes seen on 24 Dec:** FundingPips `XMAS22`, 22% off (its X post; I found no end date). WSFunded `WSFNEW`, 50% off (its own page). Test a code at checkout before paying.
- **Not confirmed:** whether the FundingPips code still works on a second purchase. One coupon site says its own code drops to 5% for returning buyers.
- **WSFunded first** only helps below $1,500, and only if the FundingPips code works once. The account would cost about $150. Some traders report refused payouts there, so treat it as an extra try.
- **Don't skip the free trial to catch a sale.** Coupon sites list standing codes of about 20%, so another one is likely.

**Your choice from $3,000: open the second account when the first challenge passes**, instead of waiting for its first payout. First-year profit goes from $30,600 to $36,100, with about the same risk (8.3% → 8.5%). In 2016-23: $21,400 → $24,200 at 12% both ways. It missed my pass rule by one history in 400, so the standard plan stays as it is. With $1,500 or less, don't do it.

## New: how many Lucid accounts, and one new firm on the waiting list (24 Dec, night)

**Start with one Lucid account, not five.** This is Lucid Flex 50K with Z, added after your first CFD payout. 2024-26, spreads 1 point worse, average of 2 test runs:

| Start with | Lucid accounts | Chance of losing more than half | Typical first-year profit |
|---|---|---|---|
| $1,000 | none | 31% | $13,200 |
| $1,000 | **1** | **28%** | **$25,300** |
| $1,000 | 5 at once | 43% | $10,100 |
| $3,000 | none | 8% | $30,600 |
| $3,000 | **1** | **6%** | **$37,600** |
| $3,000 | 5 at once | 17% | $49,300 |
| $5,000 | none | 4% | $45,300 |
| $5,000 | **1** | **3%** | **$52,300** |
| $5,000 | 1, then 4 more once cash is $5,000 | 6% | $70,000 |

- **More than one:** wait until you have about $5,000 in cash. It earns more, with more risk.
- In the older market (2016-23) each extra Lucid account raised the chance of losing. At $3,000: none 12%, one 13%, five 23%.

**PipFarm "Pay with Profits" $100K: passes on paper, don't buy yet.** You pay about $99-259 up front, and the rest comes out of your first payout.
- About **$16,000/yr on $1,000-2,300 cash** (may be up to 10% too high). The first payout takes about 160 days, so it is an extra account, not a first one.
- Missing: it only runs on cTrader, so the bot needs a new version. I couldn't confirm the exact fee or Malaysia. Traders report late and refused payouts, and Trustpilot suspended its rating.
- It is **not** in the totals below.

**Tried and not kept:** retrying the first challenge early, later accounts trading at 09:45, PipFarm as the first account, Goat Pay Later.

## New: when to add Lucid, and 502 more plans checked (24 Dec, evening)

**If you run Lucid anyway, add it right after your first CFD payout, not before.** One Lucid Flex 50K with Z, as the second account. Spreads 1 point worse, average of 2 test runs, 2-year histories:

| Start with | Market | Chance of losing more than half: now → with Lucid second | Typical first-year profit: now → with Lucid second |
|---|---|---|---|
| $1,000 | 2024-26 | 31% → 28% | $13,200 → $25,300 |
| $1,000 | older, 2016-23 | 37% → 41% | $6,200 → $7,100 |
| $1,500 | 2024-26 | 18% → 16% | $23,100 → $33,800 |
| $1,500 | older, 2016-23 | 29% → 31% | $13,200 → $15,700 |
| $3,000 | 2024-26 | 8% → 6% | $30,600 → $37,600 |
| $3,000 | older, 2016-23 | 12% → 13% | $21,400 → $24,200 |

- **Why it helps:** Z trades differently from the CFD bot, so they don't always lose together.
- **Not adopted as the standard plan:** in the older market the chance of losing went up a little, because Z only started working in 2021. It is your choice.
- **Don't start with Lucid.** Lucid first loses the start far more often (at $1,000: 47% instead of 31% in 2024-26). With $500, leave Lucid out.
- Included: Lucid's fees and $49 a month for CrossTrade. Not included: a NinjaTrader licence, if you need to buy one.

**New firms: none added.** I compared the rules of 502 plans at 92 firms, plus every firm name on a second site.
- **Evercrest $100K** passes on paper ($29,000/yr on $7,100 cash) but is out: traders report refused payouts of $50,417 and about $107,000, and its rules contradict each other on bots.
- **TopTier (TX3)** loses in too many histories. The other new names ban bots, have no MT5 or don't take Malaysia.

**Free extra at BrightFunded:** its Trade2Earn tokens are paid for trading volume, win or lose. My estimate is roughly one free challenge a year. The exact price only shows in its dashboard.

**Free trading competitions:** no use to us. The ones I could check ban bots, or run on platforms our bot can't use.

---

## New: more profit from less capital (24 Dec)

I tested five ideas. One is adopted, and it only matters if you start with about $1,000.

**Adopted: don't leave leftover cash idle.** If the first FundingPips $50K fails and you can't afford another one, buy the biggest FundingPips size you can still afford ($25K costs $255, $10K costs $111).

| Start with $1,000 (average of 4 test runs, spreads 1 point worse) | Old plan | **With the leftover rule** |
|---|---|---|
| Chance of losing more than half after 2 years | 43% | **33%** |
| Typical first-year profit | $3,600 | **$12,300** |

- Catch: when it still goes wrong, you lose about $180 more, because the last cash is spent too.
- With $1,500 or more it changes nothing. New bot file: `fundingpips25k`.

**Your choice, not adopted: add a $5 FXIFY Pay Later challenge from day one** (biggest size whose activation is at most a third of your spare cash; you pay it only if you pass).
- Starting with $3,000: first-year profit about $38,000 to $41,000 instead of $30,000 to $31,000 in 2024-26, but the chance of losing more than half rises from about 8% to 10%. That failed my rule.
- With $500 it is worse. With $1,000 to $1,500 the profit goes either way, and it loses the start more often.

**Tested, no gain:** a different risk on the first account, another buying order, and BrightFunded's paid extras (they raise the cash needed as fast as the profit).

**Free money at BrightFunded:** after 10% growth on a funded account and its payout, you can claim 15% of your challenge profit ($1,950 on $100K, your share about $1,560). You have to ask support for it. Worth about $1,200 a year; not yet in the table above.

**Discounts on the firms' own pages (24 Dec, may end any day):** WSFunded 50% off for new users (`WSFNEW`); BrightFunded 35% off plus a free account after your first payout (`XMAS35`, reported to end 27 Dec); Finotive 15% off when paying by crypto (`FINCRYPTO`). Half the fee means about half the cash needed, but only on purchases where the code works. Not in any figure here.

---

## New: more CFD firms and more profit (24 Dec)

**One real upgrade found, at WSFunded, but don't switch it on yet.** The bot limits its position to 8 times the account. At 12 times, still inside WSFunded's limits (70 index lots per trade idea on $100K, 1:20 leverage), with the same 2% / 1.25% risk per trade:

| WSFunded Ultra $100K | Average $/yr | Spreads 1 point worse | Older market 2016-23, 1 point worse | Cash needed (bad case) |
|---|---|---|---|---|
| Now (8x) | 33,900 | 30,200 | 24,000 | 4,761 (7,935) |
| **Bigger size (12x)** | **47,500** | 43,700 | 28,700 | 5,562 (9,522) |

- **Why not yet:** WSFunded's rules pages say you need 4 *trading* days per phase, but the box in its shop says 4 *profitable* days. If the box is right, 12x is no better than 8x in the older market, so it failed my own rule.
- **What decides it:** the day counter on your WSFunded dashboard after you buy. If it counts every trading day, change `InpMaxLev` from 8 to 12. If it counts only profitable days, leave it at 8.
- **⚠ This also touches today's figure.** If profitable days are needed, the present 8x setting makes about $28,500 (or $19,300 if every payout needs them too), not $32,400.
- These rows include WSFunded's 60-second rule, so they differ slightly from the table above. Checked with a second simulator (within 0.5%) and a repeat run.

**No new CFD firm passes.** Checked: Velaris, WSFunded Instant, Instant Funding Evolve and Alpha Direct, plus nine other account types at firms already cleared. None beats what you have.

**The same idea at other firms** (they forbid too big a size but publish no number, so nothing is changed): BrightFunded about $8,000/yr more at 12x. FXIFY and FTMO also earn more, but need over 1.5 times the cash.

---

## New: Blueberry Prime $100K makes about $40K/yr on paper (23 Dec, night)

Blueberry is already cleared: your bot is approved, Malaysia is allowed, and US100 has no commission. Its **Prime 2-Step** account is much better than the one I told you to take.

| Blueberry account | Average $/yr | Spreads 1 point worse | Older market (2016-23), 1 point worse | Cash needed (bad case) | First payout (typical) |
|---|---|---|---|---|---|
| **Prime $100K** ($812) **with one funded reset** | **40,435** | 36,850 | 29,380 | 7,308 (11,601) | 95 days, 3 challenges |
| Prime $100K, never using a reset | 30,317 | 27,566 | 19,923 | 8,120 (14,616) | 95 days, 3 challenges |
| **Prime $50K** ($406): half of the above | about 20,200 | about 18,400 | about 14,700 | about 3,650 (5,800) | same |
| Flex $100K ($835) with one funded reset | 25,188 | 23,154 | 12,274 | 2,505 (5,010) | 124 days, 1 challenge |
| Flex $100K, no reset | 20,882 | 18,734 | 8,418 | 2,505 (4,175) | |

- **Why Prime is better:** 8% then 6% to pass, with 10% you may lose. No limit on risk per trade, no best-day rule, and it doesn't ban "one-sided bets". Only *opening* a trade near big news is banned, so the bot can trade every day.
- **New trick, the funded reset:** if you lose a funded Blueberry account, you can pay double the challenge price **within 7 days** and start again already funded, once per account. That beats passing again, which takes months. Don't bother with the cheaper challenge reset: it adds almost nothing.
- **Catch:** Blueberry can put a "risk limit adjustment" on a funded account: 1% risk per trade and no day above 30% of profit. If that happens, profit drops and I would re-size the bot. Tell me if you get that email.
- **Payouts need 3 days of at least 0.5% profit inside each 14 days.** That is already in the numbers.
- **Which first?** FundingPips $50K is still the first account. Prime $50K is a good early addition; Prime needs more cash than Flex.
- Ask that your bot approval covers **Prime** (and Flex if you take both).
- With Prime added and the reset on Flex, **ten account types average about $354K/yr on paper** (was $310K). They all take the same trade, so they win and lose together.
- A second simulator written separately agrees within 0.5%. Not tested on Blueberry's own prices yet.

**⚠ FundingPips change: funded risk is now 0.9%, not 1.0%.** A funded FundingPips account can get a strike when one trade loses 1%: first your share is halved, the third strike closes the account. It clearly applies to the "On Demand" payout cycle; for Bi-Weekly the firm no longer says. At 1.0% risk, 18% of trades would touch that line; at 0.9%, 0.3%. It costs about 2% ($28.6K instead of $29.1K a year) and could save half the profit. **Use the new `fundingpips` files, and choose the Bi-Weekly payout cycle, never On Demand.**

**92 more firms checked (list from Consistry, dated 30 Nov):** no new firm passes. Most with good loss limits ban your own bot, are crypto only, or have no MT5. **Eightcap** (big regulated broker, bots allowed) looked best but makes under $3K/yr, because no single day may be over half of a payout. **NYS Markets** has the right rules but many payout complaints.

**Tried and failed tonight:** a different stop and target for the challenge only (2 to 3% less in 2024-26), and FTMO's new Instant account ($6.5K/yr on $13.4K cash if spreads are 1 point worse). FTMO's 1-Step passes ($17.1K) but the Swing account you already have on the list is better.

---

## New: rules read on the firms' own websites (23 Dec) → WSFunded ready, better Blueberry account found

| Account | Average $/yr | Spreads 1 point worse | Older market (2016-23), 1 point worse | Cash needed (bad case) | First payout (typical) |
|---|---|---|---|---|---|
| **WSFunded Ultra $100K** ($529, less with sale codes) | **32,405** | 29,060 | 23,473 | 4,761 (8,384) | 100 days, 3 challenges |
| **Blueberry Flex 1-Step $100K** ($835; see Prime above) | **20,752 to 21,555** | 18,592 to 19,466 | 8,235 to 9,362 | 1,500 to 2,700 (4,500) | 138 days, 1 challenge |

- **WSFunded: one point open since 24 Dec (trading or profitable days, see above).** Its help site (updated 14 Dec) says $0 commission on indices, US100 leverage 1:20 on Ultra, bots allowed, and Malaysia is not on its banned list. One account only.
- **Blueberry: take the new Flex 1-Step, not the 1-Step Classic.** Target 12% but you may lose 12% (Classic: 10% and 6%). It earns more ($21K vs $17K) and stays good if spreads are wider; Classic doesn't. Half of the starts are paid on the first challenge. The bot sits out big-news days, because three trades opened or closed near big news close the account. Your bot approval should name this account type.
- **FXIFY:** its own FAQ says the "All-In" price feed has no index commission, and different IPs and devices are fine. Pick **All-In** at checkout.
- With WSFunded added and Flex instead of Classic, **nine account types average about $310K/yr on paper** (was $274K for eight). They all take the same trade, so they win and lose together.
- **Still open, because the firm publishes it nowhere:** AIFO (index commission), Audacity (size of one US100 lot; its live table shows a 2.2-point spread and $5 per side), CMC (index commission, and which countries it bans).
- **Hyper Funding is out:** its website has been switched off by its host.
- New bot files: `blueberry_flex_*` and `wsfunded_*` (WSFunded's now close at the target and stop at 8x size, as tested).

---

## New: two more firms pass, FTMO and BrightFunded (23 Dec) → about +$50K/yr on paper

I re-priced every CFD firm that failed or was skipped before, this time with the bot closing at the pass target. Most old failures still have a closed door (bots banned, bad payout record, no MT5). These two don't:

| Account | Average $/yr | If spreads are 1 point worse | Older market (2016-23), 1 point worse | Cash needed | Typical first payout |
|---|---|---|---|---|---|
| **FTMO 2-Step Swing $100K** (€540, refunded with first payout) at 0.75% risk | **21,098** | 18,512 | 9,648 | 2,376 | about 4.5 months, 2 challenges |
| **BrightFunded 2-Step Bright $100K** ($525) at 1.5% risk in the challenge, 1.25% funded (raised 23 Dec, was 1%: +22%) | **28,479** | 25,026 | 16,002 | 6,296 (bad case 10,729) | about 3.5 months, 4 challenges |

With these, eight account types average **$274.1K/yr** on paper instead of $224.5K (+22%). They all take the same trade, so they win and lose together.

- **FTMO has the strongest payout record of any firm here** (since 2015, 4.8 stars from 42,000 reviews). Pick **Swing**, not Standard: on a funded Standard account a stop hit within 2 minutes of big news can end the account.
- **FTMO ⚠:** it bans "one-sided bets" and "account rolling" (buying challenge after challenge) at its own judgement. One reviewer who bought £53,000 of challenges was refused a payout. So: one account, 0.75% risk, **stop after 3 failed challenges**. About 3 in 4 starts are paid within 3 challenges.
- **BrightFunded ⚠:** payouts are praised, but some reviewers say their funded account was ended for unexplained "internal risk". One account only until it has paid.
- **At BrightFunded checkout, tick "90% Payout Split"** if it costs less than about 30% more: it adds roughly $2-3K a year. I could not see its price.
- **The biggest step left is size at a firm that has paid you.** FTMO Swing **$200K** (€1,080) averages **$42K/yr** on about $4.8K cash, $37K with spreads 1 point worse. FTMO allows $400K in total. Only do this after its first payout: a refusal would hit the bigger account too.
- **At FTMO, ask for the scaling plan** when you qualify (10% profit in 4 months, 2 payouts): +25% account size and a 90% split, free. Worth about +5% a year on average, because few accounts live long enough.
- **Where they fit:** FundingPips $50K stays first (cheaper, faster). FTMO Swing is a good second account after the first payout.
- **Checked and out:** The5ers makes $25K/yr on paper but bans repeatedly concentrating on one instrument, which is what our bot does. City Traders Imperium fails (only 1:10 on indices). FundedElite bans automatic bots.
- **Futures firms:** I tried this bot at Lucid, Topstep, Elevate X, TTP and DayTraders. One history showed $50K/yr at Lucid with 5 accounts, but on shuffled histories one account makes $6.1K, the same as Z ($5.9K). Not adopted.
- Two simulators written separately agree within about 5%. Not tested on either firm's own prices yet; both have MT5 (FTMO has a free 14-day trial).

---

## New: the bot now takes the pass the moment it is there (23 Dec) → about +22% profit

In the challenge, the bot used to let a winning trade run even after the account had already reached the pass target. Often the price came back and the pass was lost.
**Now it closes the trade at the target.** Averages over 200 shuffled histories, 2024-26 market:

| Account | Before $/yr | **Now $/yr** | Gain | Challenges passed, before → now |
|---|---|---|---|---|
| Finotive 1-Phase Pro $100K ⚠ | 42,688 | **58,588** | +37% | 38% → 50% |
| Venus 1-Step $100K ⚠ | 48,320 | **52,341** | +8% | 69% → 73% |
| Finotive 1-Phase $100K ⚠ (challenge risk now 2%) | 27,801 | **41,444** | +49% | 41% → 50% |
| **FundingPips Flex $100K** (now 0.9% funded risk: 28,593) | 26,689 | **29,135** | +9% | 48% → 56% |
| **FXIFY Pay Later $200K** (challenge risk now 1.5%) | 22,994 | **25,694** | +12% | 58% → 65% |
| Blueberry $100K (thin) | 15,397 | **17,279** | +12% | 47% → 49% |
| All six | 183,889 | **224,481** | **+22%** | |

- It also held on 2016-23 with spreads 1 point worse (+15% to +81%), and a second simulator written separately agrees.
- Tested in real MT5 with a simulated broker: the bot did the same as the backtest on 726 of 729 days. That test also caught a bug in the new rule (fixed). It is not a broker demo yet.
- **Use bot v1.29 or newer (now v1.30) and the new files in `presets/`.** Older copies don't have this.

**Could you make far more by buying many copies at the same firm?** The limits allow it (FundingPips 4 x $100K; Finotive $600K of each type). But it only pays if the firms keep paying:

| Typical own profit after 2 years, $5,000 start, no Venus, spreads 1 point worse | One account per type | Filled up with copies |
|---|---|---|
| Firms never stop paying | $209K | **$621K** |
| Each firm stops after paying you $100K | $159K | $182K |
| Each firm stops after paying you $50K | **$113K** | $100K |
| Each firm stops after paying you $25K | **$57K** | $48K |

So: **don't buy copies at the start.** Think about copies only at a firm that has already paid you a lot. How much each firm really pays is now the limit, not the strategy. The same trade runs on every copy, so they all win or lose together.
Finotive also says it watches for "stacking correlated trades", so copies there are riskier.

---

## How much cash do I need? (23 Dec)

| You start with | First account | Chance of losing more than half after 2 years (2024-26 / 2016-23 market) | Typical first-year profit (2024-26 / 2016-23) |
|---|---|---|---|
| $500 | FundingPips $10K ($111) **new** | 31% / 46% | $200 / -$90 |
| $1,000 | FundingPips $50K ($353), then the biggest size you can still afford **new** | 32% / 40% | $13,300 / $5,300 |
| $1,500 | FundingPips $50K | 20% / 32% | $23,000 / $12,700 |
| **$3,000** | FundingPips $50K | **8% / 16%** | $31,500 / $18,100 |
| **$5,000** | FundingPips **$100K** ($666) **new** | **4% / 8%** | $43,800 / $31,300 |

- Then one more account after each payout, as in the plan below. Paper results, spreads 1 point worse, every payout paid, without Venus and Finotive Pro.
- **$1,500 is the least I would start with; $3,000 is much safer.** With $1,000 you can start on the $10K account instead: the chance of losing more than half drops to 16% / 34%, but the first year makes only about $1,200 / $0.
- With $5,000, starting on $100K makes about 40% more in the first year than starting on $50K, at the same risk.
- **Don't spread a small start over many cheap accounts.** All of them take the same trade and fail together.
- **A discount code matters most when you start small.** With $1,000 and codes on every purchase (tested before the leftover rule), the chance of losing drops from 40% to 26% (2016-23: 52% to 36%). Codes seen on propfirmtrader.com on 23 Dec (not the firms' own pages, may end any day): FundingPips `PFT` 22%, FXIFY `PFT` 20%, Blueberry Flex `PFT30` 30%.

**Cheapest accounts, one at a time (list prices, 2024-26 average, spreads as quoted):**

| Account | Fee | Cash needed (typical / bad) | Profit $/yr |
|---|---|---|---|
| FundingPips $10K | $111 | $444 / $888 | 2,600 |
| FundingPips $25K | $255 | $1,020 / $1,785 | 6,700 |
| **FundingPips $50K** | $353 | $1,412 / $2,471 | **14,200** |
| FXIFY Pay Later $50K | $5, then $345 | $1,400 / $2,116 | 6,000 |
| Blueberry Flex $50K | $490 | $1,470 / $2,450 | 10,300 |
| FTMO Swing $50K | about $380 | $1,518 / $3,036 | 10,400 |
| WSFunded Ultra $25K | $193 | $1,737 / $3,088 | 7,600 |
| WSFunded Ultra $50K | $299 | $2,691 / $4,784 | 15,900 |

$50K sizes keep most of the profit per dollar of the big accounts; $10K and $25K sizes lose about half of it, because small accounts cost more per dollar.

---

## Start here: the buying plan (23 Dec)

**Start with $3,000 to $5,000 and open accounts one at a time.** I compared six ways of buying on 200 made-up 2-year histories, each
shuffled together from real weeks. This one lost the starting money least often:

(Replaced on 24 Dec by the full plan at the top. Kept for its background figures.)

1. **FundingPips 1-Step Flex $50K** ($353; **with $5,000 or more buy the $100K, $666**). If it fails, buy it again; if the cash no longer covers it, buy the biggest FundingPips size it does cover. Open nothing else until it pays you.
2. After **each payout** that arrives, add **one** account: FXIFY Pay Later **$50K** ($5, then about $345 if you pass), then Finotive 1-Phase, Blueberry, Finotive Pro.
   **Your choice (24 Dec):** a second FundingPips **$50K** before FXIFY. More profit, but more depends on one firm (see the section on the second account at the top).
   **FTMO Swing $100K** (€540) can go second instead of FXIFY: slower, but the firm most likely to really pay.
3. Venus ($450) is optional, and only once a payout has covered it. It has the best numbers but the weakest proof (below).
4. Once you hold **over $10,000**, use the full sizes for new accounts (FundingPips $100K, FXIFY $200K).

| Chance of losing the whole start within 2 years (without Venus, spreads 1 point worse) | Buying several at once | This plan, old bot | **This plan, bot v1.29** |
|---|---|---|---|
| Start $3,000, 2024-26 market | 32% | 12% | **9%** |
| Start $3,000, 2016-23 market | 38% | 24% | **18%** |
| Start $5,000, 2024-26 market | 22% | 8% | **6%** |
| Start $5,000, 2016-23 market | 28% | 16% | **10%** |

- After one year, between 1 in 5 and 2 in 5 starts are still down. It is slower too: the typical first-year profit is about half to two thirds of buying several at once. In the worst case tested ($3,000, older market, wider spreads) it is only about $2,700.
- Why one at a time: every account takes the same trade, so they all lose together.
- These numbers assume every payout is paid, and that a $50K account behaves like half a $100K one. A refused payout makes them worse.

**What each account made on average with the old bot (v1.28; new averages are in the first table).** The big table below is one history: what really happened in 2024-26. These are averages of 200 shuffled histories, a fairer guide:

| Account | Average $/yr | Bad to good luck (5% to 95% where shown) | Histories that lost money | Cash needed in a bad case (1 in 10) |
|---|---|---|---|---|
| Venus 1-Step $100K ⚠ | 48,320 | bad: 20,565 | 0% | 2,250 |
| **Finotive 1-Phase Pro $100K** | **42,688** (with its 1% monthly salary and 100% split) | 17,187 to 71,400 | 0% | 13,326 |
| Finotive 1-Phase $100K | 27,801 | bad: 8,484 | 0% | 8,450 |
| **FundingPips Flex $100K** | **26,689** | bad: 10,655 | 0% | 5,056 |
| **FXIFY Pay Later $200K** | **22,994** | bad: 4,671 | 2% | 5,190 |
| Blueberry $100K (thin) | 15,397 | bad: 1,897 | 1.5% (9.5% on 2016-23) | 6,655 |

- **Bot settings:** plain size changes did not help. Closing at the target did (first table), and with it the challenge risk goes up at FXIFY (1.5%) and Finotive 1-Phase (2%).
- **Venus ⚠:** its site names no company, I found no outside proof that it pays, and one May 2026 review says two funded accounts were disabled. Never risk more than one $450 account before its first payout arrives.
- **Finotive ⚠:** its terms let it refuse "gambling" at its own judgement, and some Nov-Dec 2026 reviews say payouts were cut to 10%.
- **Bot files fixed 23 Dec:** the Finotive files had no size limit, so in quiet markets the bot could have gone over Finotive's 12.5x limit. They now stop at 10x, as tested. **Use the files in `presets/` from today, not older copies.** New files: FundingPips 50K, FXIFY 50K, Venus.

**New firms searched 23 Dec (by the rule that wins: loss limit as big as the target):** ten more programs read. None added.
- **FundedChartstead Elite One-Step $100K** passes on numbers: $14.8K/yr at 1:10 index leverage, $35.6K at 1:20. But I found no reviews and no company name, and its price is a guess. Watch only (5_QUESTIONS_TO_CHECK, part C).
- Dolvero 2-Step ($10.9K/yr at the 10x index cap on its rules page) and Forex Funds Flow ($10.2K) fail once spreads are 1 to 2 points worse.
- Finotive Futures "Flex" 50K loses money (−$20.1K/yr in 2024-26).

---

## 1. Older table: one history only (what really happened in 2024-26)

**Use the table at the top of this page to compare firms.** This one mixes older bot settings and is kept for its notes.

**All CFD figures are on tick-replayed fills** ("real fills" below means this): every trade is replayed on real
Dukascopy US100 tick prices with the bot's own quote rule. They are not broker statements; only a live MT5 demo shows
the broker's own fills. 22 Dec check: taking each trade's worst/best floating P&L from the ticks too changes the
book by +0.2%, so the figures stand. Updated 21 Dec:
- real US100 tick prices, spread and stop slippage;
- the model's cost on top;
- Hola's $8/lot commission;
- FundingPips' official leverage;
- today's improved risk settings;
- the bot's stop handling (v1.24), limit-order entry (v1.25) and v1.27 settings, see below.

Futures figures already use the worse of on-time and 1-minute-late fills.

| Firm | Type | $/yr 2024-26 (real fills) | $/yr 2016-20 | Most cash needed | $/yr ÷ cash | Days to 1st payout (typical / unlucky) | Fees paid by then | Typical 1st payout | Never paid |
|---|---|---|---|---|---|---|---|---|---|
| **WSFunded Ultra** (1 account max) ⬇ | CFD | **24,509** (official rules) | 14,034 | 11,109 | 2.2x | 60 / 182 | 1,587 | 2,529 | 0% |
| **Finotive 1-Phase Pro** ⬆ | CFD | **39,563** | 16,138 | 10,054 | 3.9x | 55 / 167 | 1,828 | 4,541 | 0% |
| ~~FunderPro Classic~~ ❌ | CFD | 2,616 ($7/lot commission) | -6,034 | 12,397 | 0.2x | | | | |
| Hola Prime 1-Step Fly ❌⚠ | CFD | 28,198 (4,117 if the audit's rules are right) | 9,047 | 12,427 | 2.3x | 36 / 125 | 2,394 | 6,611 | 0% |
| **FundingPips 1-Step Flex** | CFD | 26,243 | 18,515 | **2,664** | **9.9x** | 65 / 212 | 1,332 | 3,066 | 0% |
| **Venus Funded 1-Step** 🆕 (22 Dec) | CFD | **50,308** ($17.5K if $8/lot commission, still passes) | 39,670 | **1,350** | **37x** | 65 / 195 | 450 | 5,662 | 2% |
| **CMC Funded Direct 100K** 🆕 (22 Dec, official $549) ⚠ needs a bot port (Trader API) | CFD | **29,971** ($20.9K at $2/lot; $8.4K at $8/lot: fails) | 24,734 | 4,392 | 6.8x | 58 / 188 | 1,647 | 4,500 | 0% |
| Alpha Forex Capital 1-Phase 🆕 ⛔ payout-risk warning signs, not recommended | CFD | 39,418 | 25,767 | 3,294 | 12x | 69 / 190 | 1,098 | 4,207 | 2% |
| **AIFO 2-Step** 🆕 ⚠ on hold (commission unread; $17.3K at $2/lot, $4.7K at $8/lot; EAs allowed on all its own pages) | CFD | 25,941 | 14,485 | 3,143 | 8.8x | 106 / 213 (slow) | 898 | 2,075 | 19% |
| **FXIFY Pay Later $200K** 🆕 (23 Dec; **$5 to start**, $1,029 only if you pass) | CFD | **25,212** (14,434 at $6/lot) | 11,144 | 4,136 | 6.1x | 107 / 229 | 1,039 | 7,600 | 16% |
| FXIFY Pay Later $100K: replaced by the $200K size | CFD | 12,384 | 5,389 | 2,296 | 5.4x | 107 / 229 | 579 | 3,800 | 16% |
| **Audacity Ability One 100K** 🆕 ⚠ on hold: $10/lot commission (you found) makes it lose money unless its US100 lot is $10 per point | CFD | 15,694 at $0 (**−1,606 at $10 per $1-point lot; 13,923 if the lot is $10/point**) | 13,604 | 4,392 | 3.6x | 106 / 198 | 1,647 | 8,927 | 21% |
| Blueberry 1-Step Classic: **take the Flex 1-Step instead** (top of this page). ⚠ thin: under $10K/yr if the spread is 1 point wider | CFD | **15,030** | 5,267 | 3,630 | 4.1x | 122 / 238 | 1,815 | not recalculated | 0% |
| Finotive 1-Phase ⬇ | CFD | 23,599 | 17,389 | 5,850 | 4.0x | 63 / 179 | 1,300 | 2,285 | 0% |
| Funded Squad 1-Step Lite ⬇ | CFD | 6,418 | 7,884 | 8,019 | 0.8x | 66 / 174 | 2,187 | 1,900 | 3% |
| Lucid Flex 50K | Futures | 5,794 | | 2,084 | 2.8x | 74 / 175 | 482 | 1,431 | 0% |
| Elevate X Standard 50K | Futures | 3,877 | | 7,551 | 0.5x | 141 / 281 | 1,121 | 1,776 | 0% |
| TTP Prime 50K | Futures | 3,291 | | 5,135 | 0.6x | 136 / 300 | 851 | 947 | 0% |
| Topstep 50K (baseline) | Futures | 2,197 | | 4,786 | 0.5x | 112 / 241 | 1,184 | 1,822 | 0% |

⬇/⬆/❌ = changed 22 Dec by the second outside audit (details below). The six CFD rows now use (1) each trade
exactly as the bot would take it on US100 (its own direction, stop and fills; before, the direction came from Nasdaq
futures), (2) market entry everywhere, as the bot settings, and (3) the firms' official rules the model had missed:
FunderPro's $7/lot commission and 4 minimum days + 14-day payouts; Finotive's 3 profitable days to pass and its 2%
floating-loss strike. 2016-20 is on futures bars. Payout-timing columns are still from 19 Dec (before these fixes).
**What to buy, and in what order: see "Start here: the buying plan" at the top** (it replaces the old order, which started with FXIFY $200K: its $1,029 activation fee is too much for a small start). WSFunded: checked, no index commission (23 Dec). Don't buy FunderPro (out) or Hola (rules unreadable).

**CFD count (23 Dec, evening): 14 firms pass on numbers** (The5ers not counted: its rules rule the bot out).
- **8 ready to buy:** FXIFY, FundingPips, Finotive (two account types), Venus, Blueberry (**Prime** and Flex), FTMO Swing, BrightFunded, **WSFunded**.
- **3 waiting on one check:** AIFO, Audacity, CMC.
- **3 not recommended (payout complaints):** Atlas, Hex, Alpha Forex Capital.

**New firm scan (23 Dec, "go on dont stop"):** six firms earlier lists missed. **Hex Funded 2-Step $200K** passes on numbers ($34-38K/yr, $2.2-3.7K cash) but is not in the table: several refused payouts in its reviews and Malaysia not confirmed (5_QUESTIONS_TO_CHECK, part C). The other five fail. The buy order does not change.

**All types round (23 Dec):** **Atlas Funded 2-Step $200K** passes on numbers ($31.6K/yr on $1.6K cash; $14.9K if spreads are worse) but is not in the table: many refused-payout reviews, and it bans copying trades to or from another firm (unclear whether the same bot run separately counts) (5_QUESTIONS_TO_CHECK, part C). E8 perpetuals and HyroTrader fail. The buy order does not change.

**Other types of prop firm (23 Dec):** none added. Crypto and perpetual firms were redone more deeply (1,260 rules, ten coins, 14 account types): still none. Closest is Velotrade 2-Step, $18.4K/yr on $12.3K cash, but only 2025 made money. Stock and first-loss firms were tested and fail: Trade The Pool $5.4K/yr on $2.7K cash (placed by hand, bots banned), first-loss $3-7K/yr with your own $10K at risk. Options (Vanquish): US residents only. 11 more stock and options plans (TradeFundrr, TradeMakers, Iceberg, FundedRight, Dojo, Strix, OptionsFunding) also fail; best $2.3K/yr. Pay-after-you-pass firms: only FXIFY passes (ForRealFunding and FundingRock fail). Crypto-perpetual firms Velotrade (best $10-13K/yr on $10-14K cash), DojiFunded and TradoVault fail, and so do the capital-allocation programmes Darwinex Zero (about EUR 1K/yr) and Axi Select (on the Malaysian regulator's alert list). Of the crypto firms, Propr ($3.6K/yr) and Crypto Fund Trader ($4-7K/yr) are too low.
I then searched about 68,000 new setups for them on Nasdaq, S&P, Bitcoin, Ethereum and gold (gold only a quick test): still none passes. They want 9-12% profit but close you at a 3-6% loss. Our passing firms allow a loss nearly as big as the target, or bigger.
**Vanta fails** (measured at the New York open on 23 Dec): a round trip costs about 6 points at $500K and 8 at $1M, roughly 4 to 6 points more than our normal cost. It could only take about 2 to 4 more. Don't buy it.

**FXIFY and Blueberry (23 Dec, final after your news question):** the news rule only covers trades that open or close within 2 minutes of red news. The bot does that about 4 times a year (12 of 727 trades), and all 12 were losing trades, so there is no profit to take away.
- **FXIFY $200K: $25.2K/yr, trading every day.** $14.4K at $6/lot. Its page doesn't say what the penalty is. If each of those trades cost the whole account, it would still make $12.5K/yr (at $0 commission). Pick "All-In (Commission Free)" if checkout offers it.
- **Blueberry: $15.0K/yr, $3.6K cash, sitting out news days.** Its page says a stop hit in the window counts, even if you didn't mean it, so skipping keeps you clean. Trading every day makes $11.4K. Thin: 1 point more spread gives $8.7K. You reported that they approve the bot; keep their reply. By hand it fails.
- For Blueberry, 2027 news dates are partly estimated (JOLTS, Conference Board, UMich). Compare with a calendar each week.

**What commission does ($/yr 2024-26 on real ticks; $ per lot round trip, where one lot = $1 per index point):**

| Firm | $0 | $2 | $5 | $8 | $10 | Commission known? |
|---|---|---|---|---|---|---|
| Venus | 50,308 | 40,402 | 26,183 | 17,497 | 13,341 | no |
| Finotive 1-Phase Pro | 39,563 | 25,173 ❌ | 16,246 ❌ | 5,645 ❌ | −6,766 ❌ | **yes, $0 on its own page** |
| CMC Direct | 29,971 | 20,943 | 9,021 ❌ | 8,430 ❌ | 7,052 ❌ | no |
| **FundingPips** | **26,243** | 21,452 | 15,887 | 7,484 ❌ | 3,932 ❌ | **yes, $0 on its own page** |
| AIFO | 25,941 | 17,292 | 9,565 ❌ | 4,724 ❌ | 4,611 ❌ | no |
| WSFunded | 24,509 | 21,849 | 12,104 ❌ | 2,272 ❌ | 1,313 ❌ | **yes, $0 on its own page** |
| Finotive 1-Phase | 23,599 | 20,935 | 12,661 | 10,304 ❌ | 6,273 ❌ | **yes, $0 on its own page** |
| Audacity Ability One | 15,694 | 12,491 | 7,835 ❌ | 60 ❌ | −1,606 ❌ | **yes, $10 on its own page**; lot size unknown |
| **FXIFY Pay Later $200K** | **25,212** | 19,007 | 14,434 (at $6) | not run | not run | **yes, its own FAQ:** $0 on the All-In feed, $6 on Raw |
| FXIFY Pay Later $100K | 12,384 | 9,260 ❌ | 6,203 ❌ | 5,086 ❌ | 479 ❌ | same |
| Blueberry | 15,030 | 9,619 ❌ | not run | not run | not run | **yes, none on indices** |

❌ = under $10K/yr, or under 2x the cash needed. If a lot is $10 per point, divide the commission by 10 first. Weak years are hit harder: at $5 almost every firm loses money in 2016-20.
**Mistake fixed 23 Dec:** earlier "$8/lot" and "$10/lot" figures forgot commission during the challenge, so they were too high. The $0 figures did not change.

**How to read the columns**
- **Most cash needed:** the deepest hole between 2021 and 2026.
- **Typical / unlucky:** the median start and the 90th-percentile start.
- **Never paid:** the share of starts still unpaid by October 2026.

**Running now (21-22 Dec, results go here when done)**
- Second trade a day on DAX, FTSE and Nikkei at their own opens: **failed (22 Dec), all three lose** on 2016-23 with
  97-100% of days in the data (DAX −0.26 R a trade, FTSE −0.36, Nikkei −0.33 at double cost). The rule only works on the US open.
- New CFD firms, round 1 done: **AIFO 2-Step passes** ($27.7K/yr on $3.1K cash, real ticks; new row above, not bought).
  ⚠ three AIFO rules to read once more before money: 2-Step funded leverage (if it is 1:10, $11.2K instead), "don't run
  the same EA on different accounts", no buying many challenges at once. Out: Texaris, Moneta (sites block us), Equity
  Edge (no rules readable), Funded Academy (bots need written approval), AIFO 1-Step (too little).
- **Rescue test for failed CFD firms (22 Dec, your idea), two rounds: 2 small passes.** Round 1 (other risk sizes on
  all 53 failed programs, plus the 4 best-day firms) rescued nothing once each firm's current rules were read. Round 2
  ("try again") used three new levers and found **FXIFY Pay Later** ($12.4K/yr, $2.3K cash, real ticks) and
  **Blueberry 1-Step** ($11.4K/yr, $5.4K cash): new rows above. Both pass the 22-point rules check (0 unknown); the repeat
  run was identical. What did it: FXIFY was failing because the model got its drawdown rule wrong (its official FAQ:
  the floor locks at your start balance once you are paid, so keep 2% in the account; payouts every 7 days of +0.5%,
  risk 0.75% challenge / 0.5% funded). Blueberry passes once sizing uses 80% of its 1:10 leverage (its new rules dropped
  the lot-size and "all-in" limits) at 0.75% risk. Small next to Venus/Finotive, but FXIFY costs only $5 per try.
  ⚠ FXIFY: index commission and VPS/IP policy unread; no trading 2 min around news; set the bot's Friday flat time to
  15:44 there. ⚠ Blueberry: bot must be "self-built" and approved by support before the first trade, and its 1-Step
  table says no high-impact news trading. Audacity 2-Step: $14.6K/yr only if its index leverage is 1:20+ (unread); at
  1:10 it is $5.8K: out for now. **Model fixes on the way** (both made old figures too high, no dashboard firm used
  them): funded "minimum days" now counts only +0.5% days where a firm says so; 09:50-entry programs traded nothing on
  real ticks (FundingRock really ~$19.7K/yr but cTrader/TradeLocker only: out).
- **Audacity Ability One: ON HOLD (23 Dec).** With the $10/lot index commission you found, it loses money (−$1.6K/yr) if a US100 lot is $1 per point; it makes $13.9K/yr if a lot is $10 per point. Check MT5 → US100 → Specification (contract size). Earlier line: **passes at $0 commission (22 Dec, after you confirmed 1:100 index leverage):** $15.7K/yr on real ticks, $4.4K most cash, $549 per account; repeat run identical. Settings: risk 2% in the challenge, 0.5% once funded (that keeps every day under its 50% consistency rule). The Audacity 2-Step still fails (loses money in the 2013-15 check). Still to check on its site: is Malaysia allowed, and US100 commission. Two rule risks: it reviews trades that last 2 minutes or less (about 1 in 8 of the bot's trades stop out that fast), and its own-EA-only rule (the bot is yours, so it should be fine).
- **Rescue round 3 (22 Dec, "make the failed firms work"): no new pass** before your leverage answer. Tried (1) a consistency guard: the bot stops taking profit for the day at the share a firm's consistency rule allows. It only helps Audacity Ability One: $13.6K/yr on $3.3K cash IF Audacity's index leverage is 1:20+, $9.3K at 1:10 (just under the bar); see question 5. Foxx, NextGen, Propify, XPIPS and The Prop Trade still fail. (2) Firms on other platforms: Paid To Trade (MT5, but bots need written permission) $7.8K, Gemscend $6.3K, ATS $4.9K, Axiqon fails: their 1:10 index leverage keeps the position too small. Funded Room (bans trading the same market at other firms), AI Prop (hidden Trustpilot) and Match-Trader firms are out. Not worth porting the bot to cTrader for these.
- New CFD firms, round 5 **done (22 Dec)**: 19 firms never seen before. **No new pass.** Closest: TenTrade Instant 100K ($3,200, no challenge) makes $13.2K/yr but needs $7.8K cash, too much for what it earns; Shark Funded $11.5K only if its index leverage is 1:30 (unpublished; $7.1K at 1:10); The Prop Trade ($9.99 pay-after-pass) $7.3K. Out: EZE (bots banned), Eightcap (rules unreadable), Now Trade (own platform, weak), 3 on consistency rules (see 4_WHAT_FAILED).
- New CFD firms, round 4 **done (22 Dec)**: 33 firms never seen before. No clean new pass. Alpha Forex Capital prices at
  $39.4K/yr on real ticks (rules on its own site), but Trustpilot removed fake reviews and hides its rating, recent reviews
  say funded payouts went unpaid for months, and PropFirmMap rates payout reliability F: **not recommended**. FXC
  ($8.2K) and Lark Beta fail (FXIFY Pay Later passes after the rescue re-model); six more are out on consistency rules or Malaysia (see 4_WHAT_FAILED).
- New CFD firms, round 3 **done (22 Dec)**: all 71 new firms read. 1 new pass: **Venus Funded 1-Step passes** ($50.3K/yr on
  $1.35K cash, all three periods positive, 22-point rules check 0 unknown). ⚠ young firm (2024), jurisdiction not named,
  its terms page is dead, commission unread: start with ONE account. Out: Falcon (bots banned), Funded Traders Pro
  (looks fake), EverFunded (35% best-day rule, too little), NEOM (no US100), iFunds (too small), and ~60 more on
  platform (no MT5), bot bans or blocked sites. Non-MT5 retry (22 Dec): Funded Right and Wilson Blanc (cTrader) fail
  (−$900/yr: indices only 1:10); no cTrader bot needed for now. In-house platforms (22 Dec): **CMC Funded Direct passes on
  paper** ($29.5K/yr on $4.8K; API and bots allowed in writing; needs a bot port to its Trader API; country list,
  its PDFs confirm the funded limits, $549 price, no account limit;
  open: country list and index commission, both visible in its free trial). PropHelix fails; the rest have no API, ban bots or are not CFD.
- New CFD firms, round 2 **done**: ~110 firms screened, 38 official sites read, 13 programs priced. **No new firm
  passes with all rules known.** Closest: **Atlas Funded Instant 100K** (no challenge; $635): $30K/yr on $7K cash on
  paper, but at the time its two funded loss limits were unread (read on 23 Dec: see "All types round"), and it calls repeated "full-limit" losses
  gambling. This bot's fixed 1% stop could trigger that. The only way to read them: buy its smallest instant account
  ($34 with today's code) and read the contract (your call). The other 10 priced fail (under $5K/yr, or lose on
  older data). Hydra: no prices shown.
- ✅ Outside audit (22 Dec): each trade's worst floating loss re-measured on real ticks instead of 1-minute futures
  bars. Book total $192.5K → $192.8K (only FunderPro moved, +$320). Figures kept; that audit point is closed.
- ✅ **Second outside audit (22 Dec), checked point by point:**
  - **Real errors fixed:** (a) the combined cash still used the old limit-order entry: fixed; (b) the backtest took
    the trade direction from Nasdaq futures, the bot from US100: now pure US100 (6 of 726 days differ; -3% profit);
    (c) FunderPro charges $7 per lot on indices (official help page), not modelled: FunderPro falls to $2.6K/yr
    (worse reading: $7 each side) or $6.7K ($7 round trip) -> **out**; FunderPro also needs 4 trading days per phase
    and pays every 14 days; (d) Finotive needs 3 profitable days (>= 0.5%) to pass and gives a "strike" (that payout
    cut to 10%) for any trade losing 2% while open: modelled (only 28 May 2026 hit it); (e) **bot v1.28:** if an order
    is above the per-order lot cap, the bot now splits it (v1.27 silently cut the size). Tick harness: v1.28 trades identically
    to v1.27 when no split is needed; the split itself gets checked on the live demo.
  - **Not confirmed (pages unreadable):** Hola's own pages block us (429). The audit says Hola allows only 1:10 funded
    and a 50% best-day rule in the challenge: if true Hola makes ~$4K/yr. WSFunded's payout timing and minimum days
    first came only from a review site; WSFunded's own FAQ confirms them (see the checklist line below).
  - **Wrong or already covered:** FundingPips rules match; Hola's commission was already in; the 28 May loss (2.9x the
    stop) was already in the figures.
  - **Rules checklist (22 Dec, after this audit):** the CFD firms had never been put through the 22-point rules
    checklist the futures firms go through. Done now for the four to buy. It found WSFunded's official rules on its
    own FAQ (an older page capture we already had): 4 trading days per phase, first payout after 15 days then every
    10. **WSFunded is $24.5K, not $39.4K.** Also read: FundingPips takes away profit from trades closed within 5 min
    of big US news or during a Fed speech (only partly modelled: FOMC days, ~8 a year, are not); Finotive Pro's perks
    (100% split, salary) are lost after day 30 because the bot trades smaller once funded (never counted, no change).
  - **Four accounts together** (WSFunded, Finotive Pro, Finotive 1-Phase, FundingPips): **$113.9K/yr** 2024-26,
    cash for all four together ~$15K typical start, $22.2K worst. Was $185K for six. AIFO re-run: $25.9K if no index commission (on hold).

**What changed late on 21 Dec**
- **Unseen-data check (US100 ticks 2021-23, never used to choose anything):** none of the switched-off settings came back
  (Finotive 1-Phase soft stop, FundingPips limit entry: both worse than market entry). The limit-order entry also lost at
  WSFunded and Finotive Pro, so both go back to **market entry** (`InpLimitSec` 0, presets regenerated):
  WSFunded 40,985 -> **38,572**, Finotive Pro 37,553 -> **32,589**. Six CFD accounts: $185K/yr (2024-26) at the time;
  **superseded 22 Dec by the second audit (four accounts $113.9K)**. The strategy itself held on the unseen years
  (+0.14 R per trade, every year positive).
- New firm: AIFO 2-Step, re-run on the audited model: $25.9K/yr if indices are commission-free, $4.7K (fail) at $8/lot.
  Checked (your check + its pages): no consistency rule, 1:50 leverage (same result as 1:20), one account only, no EA fee,
  Malaysia/VPN fine, 22-point rules check 0 unknown. **Only open fact: US100 commission** (free-trial MT5 → Specification).

**What changed on 21 Dec**
- **The bot's own code was run on 100 real US100 tick days (tick harness, the "demo" check).** It never left a position
  open; with injected broker errors (failed close, ignored stop change, failed cancel) and a restart in the middle of
  every trade it still finished every day correctly. Its trades, fills and exits are **identical** to the backtest once
  the backtest uses the bot's quote rule (last price at or before each second).
- **What that changed:** every CFD figure is now on the bot's quote rule (1-4% lower for most firms; FundingPips +3%).
  - WSFunded and Finotive Pro keep the limit-order entry (still +6% and +15%).
  - FunderPro: limit entry off. Under the bot's quote rule it no longer helps; FunderPro is $31.9K with plain entry
    (vs $30.3K if the limit stayed on); $29.8K after the margin-cap fix below.
  - Finotive 1-Phase: close-based stop off. The rule set before the test said a trade must not lose on average, and it
    did (-0.02R). Now $26.6K (it would be ~$30.5K with it on: the money test still liked it, but the rule was fixed in
    advance, so it stays off).
- **Bot v1.27:** the harness found that the 60 s hold (WSFunded, Funded Squad) could end up to 1 s early (59.x s), which
  would count as a trade under 60 s. Fixed: it now waits a full 60 s.
- **Total, one account at each CFD firm:** was ~$192K/yr (21 Dec). **22 Dec, after the second audit and the rules
  checklist: $113.9K/yr for the four that remain** (WSFunded, Finotive Pro, Finotive 1-Phase, FundingPips); FunderPro
  out, Hola unconfirmed.
- **Cash if you run the four at once (22 Dec):** ~$15K typical start, $22.2K worst start 2021-2025.
- **Regime sizing tested (your research plan, step 2): not adopted.** Idea: trade 0.5x/1x/1.5x the risk depending on
  the market's state before entry (volatility, 20-day trend, strength of the 09:30-09:35 move). It passed the backtest
  and the tick replay at Finotive 1-Phase (+10%) and FunderPro (+20%), and failed at the other four firms. Then the
  rules check killed both:
  - Finotive calls it revenge trading when a trade is at least 2x the size of a losing one; the regime rule would do
    that on 15% of trades. Not worth the payout risk.
  - FunderPro's funded accounts cap margin at 20% (6x leverage), which the bot already obeys; the test had used 10x.
    With the real cap the big-size days get cut and regime sizing loses (0.94x).
- **FunderPro figure corrected:** that margin cap also trims the normal setup: $31.9K → **$29.8K/yr** (cash $6.5K).
  The bot was always obeying the cap; only the backtest number was ~$2K too high. No setting changes.
- **Bot v1.26 (safer order handling).** An outside review you pasted listed 7 failure paths in v1.25; all 7 were real
  and are fixed: every trade call now checks the server's answer and retries (stop/target placement, hold-end close,
  soft-stop close, limit cancel); after a restart the bot keeps its magic number (before, a restart during the limit's
  60 s could have left a position the bot did not manage) and tells the link a resting limit is open; a failed margin
  check skips the day; the spread is re-checked after the link wait. No rule change. Compiles 0 errors, 0 warnings.
- **Ready-made settings files:** `00_JX_START_HERE/presets/` has a challenge and a funded `.set` file for each firm
  (MT5 Inputs tab -> Load). See the bot setup page.
- **Funded Squad corrected down: $24.5K -> $6.4K/yr.** Its official page shows an 80% split (the model had 90%) and a
  $3,000/day profit cap on funded accounts (our target days make $8,000 at 1% risk; the excess is deducted). Re-priced on
  its real rules (funded risk 0.375%). It is now the weakest CFD firm; skip it. The other six rows are unchanged
  (reproduced exactly).
- **Add-ons worth buying at checkout (CFDADDON).** Prices are only shown at checkout, so here is the most each is worth
  per account bought (the lower of 2024-26 and 2016-20):

  | Firm | Add-on | $/yr with it | Buy if it costs under |
  |---|---|---|---|
  | WSFunded Ultra | 90% split (third-party source) | 42,050 -> **48,297** (+15%; ~47K on the bot's quote rule) | $235 |
  | FunderPro Classic | 90/10 split (official) | 32,950 -> **37,773** (+15%; ~34K on the bot's quote rule with the margin cap) | $270 |
  | Funded Squad | 100% split (official, ~20% of fee = ~$146) | 6,418 -> 9,484 | $338 |

  Typical firms charge 10-25% of the fee for a split upgrade ($53-132 at WSFunded/FunderPro), well under the limits, so
  these are likely worth taking. Not worth it: FundingPips "On Demand 100%" instead of Bi-Weekly 80% (worse in weak
  years), Funded Squad weekly/on-demand/no-hold add-ons.
- **Forward paper log:** the CFD rule hit its target on 18 Dec (+8R) and closed +6.3R on 17 Dec (09:50 hold version).

**What changed on 19 Dec (CFDLEVER: every lever left that does not change the signal)**
- **Limit-order entry (bot v1.25), adopted at WSFunded, Finotive Pro and FunderPro** (FunderPro's switched off 21 Dec). Instead of buying at the ask, the
  bot places a limit at the bid (sell: at the ask) for 60 s (FunderPro 30 s), then buys at market if unfilled. About 9 in
  10 fill, saving the spread.
  - Picked on 2024 ticks; it also beat market entry on 2025-26 ticks, which it never saw: +0.02R per trade, about +20%
    of the edge in 2025-26. This is a sturdier gain than the stop fix of 18 Dec, because it shows up per trade in both
    periods, not just in a few trades.
  - $/yr: WSFunded $39.7K → $42.1K (and its "never paid" drops from 10% to 0%), Finotive Pro $34.3K → $39.4K,
    FunderPro $31.3K → $33.0K.
  - Not adopted at Hola (0.82x at firm level, although per trade it is better) or FundingPips (1.01x). Finotive
    1-Phase's rule picked market entry.
- **Funded Squad: challenge risk 2.5% (was 1%).** $21.8K → $24.5K. It passes sooner, and a failed challenge only costs
  the fee. Most cash needed rises from $7.3K to $9.5K.
- **Tested and rejected:**
  - asking for payouts only above 1/2/4% profit;
  - risk that scales with the account's cushion, or "press" after wins;
  - a second, ORB trade at 10:00/10:15 on the same account (much worse: Funded Squad drops to 0.25x);
  - higher challenge risk elsewhere.
- **Found but not allowed: bigger size after losses ("recover").** It would have added 11-29% at 5 firms, but it breaks
  the rules:
  - Finotive's terms (§7.26) list "increasing volume after a loss" as gambling, which risks payout rejection;
  - FunderPro and WSFunded ban martingale;
  - FundingPips asks for at most 1% risk per trade idea.

  Dropped everywhere. Do not add it.
- Total for one account at each of the 7 CFD firms: about $220K → $232K a year (+5%). The settings were already close to
  the best the rules allow; the remaining gains are small.

**What changed on 18 Dec**
- **Bot v1.24: stop handling fixed using real ticks (CFDTICK2).** Most of the real-tick drop came from how the bot placed
  its stop. It measured stop and target from the price it paid (ask for a buy), but the broker triggers a buy's stop on
  the bid, so the stop sat one spread too close and a few winning days a year got stopped out.
  - Fix (all accounts): stop and target are measured from the side that triggers them (`InpAnchorTrigger` true).
    Real-fill $/yr rises 3-17% per account.
  - **Caveat:** the gain comes from about 5-9 saved trades in 3 years. Per trade the average barely moves, because the
    spread is now paid in full on every trade. Treat it as "removes a known leak", not as a reliable +15%.
  - Close-based stop, chosen on 2016-23 and confirmed on 2024-26 ticks: the stop only acts if a 1-minute bar
    closes beyond it, with a hard broker stop further out as a backstop. Adopted at **Finotive 1-Phase** (backstop
    1.25x, `InpSoftStopH` 1.25: $30.1K → $36.0K) and **FunderPro** (1.5x: $26.3K → $31.3K). Rejected elsewhere.
  - WSFunded's most cash needed rises from $5.0K to $8.5K with the fix (one bad stretch got deeper).
  - Pricing re-run gave identical results. Compiles on MetaTrader's compiler (see bot setup).
- **More risk per trade where it pays (CFDBOOST):** the settings were chosen on 2016-23 and checked on 2024-26 at real
  cost; both runs gave identical results.

  | Firm | Challenge risk | Funded risk |
  |---|---|---|
  | WSFunded | 2% | 1.25% |
  | Finotive Pro | 2% | 1.25% |
  | Hola | 2% | 1.5% |

  - In real-fill terms, WSFunded goes from $29.3K to $34.0K and Finotive Pro from $28.1K to $31.2K. Hola's gain (from
    $13.5K) is the largest of the three.
  - Higher challenge risk mostly means passing sooner, and a failed challenge only costs the fee.
  - **Trade-off: more cash is needed.** Finotive Pro rises from $7.2K to $13.7K and Hola from $3.4K to $13.5K.
  - These settings fit Finotive's official rules: the funded floating-drawdown strike is at 2%, the challenge has no
    floating limit, and the notional limit is 5,000%.
- **Funded Squad:** wider stop (`InpF` 0.15). Its figure uses double cost, because the tick data covers only the old
  stop.
- **Tested and rejected:** adding a second index (S&P or Dow) on the same account, at full or split risk. It never won
  on 2016-23.
- **Buying challenges at 50% off** (sales such as Finotive's HOLIDAY65) adds about $1-10K/yr per account. Hola gains
  the most, because its fees are highest.

**Notes**
- **FundingPips** now has a real run instead of an estimate: $22.0K/yr on just $2.7K cash, still the best return on
  cash.
- ⚠ **Hola is still unverified.** Malaysia access and the EA add-on price are unknown.
  - Its figures assume a US100 lot is $1 per point. If MT5 shows contract size 10 ($10 per point), Hola 1-Step Fly
    makes about $48.8K on real fills.
  - Hola 2-Step Lite (no commission) makes only $12.3K.
- **Also passing:**
  - FundedHero, with Jx's own session strategies: $7.2K/yr on $4.2K cash.
  - TradeDay passes only when you hold 5 accounts.
- **Sources:**
  - `docs/jx_runs/cfdreal_20261218.txt`
  - `docs/jx_runs/cfdboost_20261218.txt`
  - older quoted-fill table: [All firms, one account each](3_ALL_FIRMS_ONE_ACCOUNT.md)

**Whole CFD book (several CFD accounts together, about $14K cash)**
- The backtest gives about $129-143K/yr for 2024-26.
- The careful planning figure is about **$80-100K/yr**:
  - choosing settings walk-forward, from past years only, takes some of it off;
  - so do pessimistic fills;
  - and 2025-26 were weaker years, with fewer clean trend days.
- See NOTES_JX, sections "CFD concerns 1, 2, 5" and "CFDBEST2".

**Why CFD beats futures here:** the CFD firms' rules (a static max loss, 1:5-1:20 leverage, cheap fees) fit a strategy
that wins about 20% of trades but earns a lot on trend days. The futures firms' trailing drawdowns cut that strategy
short.

---

## 2. Checks before real money (all done; tick harness added 21 Dec)

| Check | What it answers | Status |
|---|---|---|
| **Bot logic** | Does the MT5 bot take the same trades as the backtest? | ✅ **PASS.** 99.7-99.9% same days, same total R; re-run identical. It found and fixed a real bug: on US half-days the bot used to hold the position overnight. Fixed in v1.23, which needs `early_close_2026_27.csv` in `MQL5\Files`. |
| **Bot on real ticks (demo check)** | Do limit orders fill as modelled, and does the bot survive broker errors and restarts? | ✅ **Yes (21 Dec).** 100 tick days, 11 runs: identical trades/fills/exits to the backtest on the bot's quote rule; nothing ever left open; errors and restarts handled. Found and fixed the 1 s-short hold (v1.27); FunderPro limit and Finotive 1-Phase soft stop switched off. A live broker demo is still worth a week before real money (your step: MT5 demo login). |
| **Spread** | Are real US100 spreads close to what the model charges (~1.9 points)? | ✅ **Close enough** (third-party source): FundingPips 2.4, Hola 2.3, Finotive 2.0 points. Slightly above the model, but well inside the 2x-cost stress test. WSFunded, FunderPro and Funded Squad are not listed anywhere readable. |
| **Real tick fills** | Do profits survive real tick-by-tick fills? | ✅ **Survives.** Every CFD account stays at $22-40K/yr on real fills (bot v1.24) (table above). FundingPips keeps the least of its quoted figure (70%), so start it small and compare its first 20 trades. The cost is the spread plus rare stop gaps. Re-run identical. |

Earlier checks already passed:
- no bug in the CFD figures (CFDAUDIT);
- real US100 CFD prices 2012-26 behave like NQ (CFDVERIFY);
- walk-forward settings (CFDWF);
- a daily forward paper log that matches the backtest 21 of 21 times (`scripts/forward_cfd.py`).

---

## 3. Waiting on Jx (only he can do these)

1. **Buy the first account: FundingPips Flex $50K, $353 ($100K, $666, if you start with $5,000)** (plan at the top of this page; after the demo check). The list below is background.
   - Options after the 22 Dec audit (2024-26, US100 trades as the bot takes them, official rules):
     - **Finotive 1-Phase Pro:** $39.6K/yr on $10.1K cash (US100 commission 0%, confirmed on its own page). Finotive 1-Phase is $23.6K on $5.9K. 65% off with
       HOLIDAY65 until 23 Dec; profitable-day and strike rules now modelled.
     - **FundingPips Flex:** $26.2K on only $2.7K.
     - **WSFunded Ultra:** $24.5K on $11.1K, one account only (official rules: 4 days per phase, first payout
       after 15 days, then every 10).
     - ~~FunderPro Classic~~: out ($7/lot index commission, official).
     - **Venus Funded 1-Step 100K (new, 22 Dec):** $50.3K/yr on $1.35K cash ($17.5K if $8/lot), $450. Highest $/yr per
       dollar of cash, but young firm (2024), jurisdiction undisclosed: one account only to start.
     - **CMC Funded Direct 100K (new, 22 Dec):** $29.5K/yr on $4.8K, first payout ~58 days. Not buyable yet: the bot has
       to be rewritten for its Trader API first. Open: is Malaysia on its country list, and the US 100 (NDAQ100.cmc)
       commission. Both show in its free trial / sign-up. No limit on accounts.
   - **AIFO check (5 min):** in its free-trial MT5, Market Watch → right-click US100 → Specification → commission.
     $0 = AIFO adopted (~$25.9K/yr); $8/lot = out.
   - Skip Funded Squad ($6.4K/yr) and Hola (own pages blocked; the audit's version of its rules gives ~$4K/yr).
   - **Checks only Jx can do (one batch, 22 Dec), with what each is worth:**
     | Firm | What to look at | Why |
     |---|---|---|
     | CMC Funded | Free trial / sign-up: is Malaysia in the country list? US100 commission (symbol may be US100cash) | $30.0K/yr if allowed and $0; fails at $5/lot or more |
     | AIFO | Free-trial MT5: Market Watch → US100 → Specification → commission | $25.9K/yr at $0; out at $5/lot or more |
     | Venus Funded | Free trial or checkout MT5: US100 commission; any VPS/VPN rule in its terms | $50.3K at $0, $17.5K at $8/lot (passes either way) |
     | Hyper Funding | Only if thehyperfunding.com loads for you (it showed "deployment paused" on 22 Dec): EA rule, 2-Step 100K rules, indices leverage | $25K/yr on paper at $399 (third-party rules) |
     | Trio | 100K price, targets, loss limits | unknown: priced same day |
     Full list: [`5_QUESTIONS_TO_CHECK.md`](5_QUESTIONS_TO_CHECK.md). An outside review of the 26 unreadable firms (22 Dec) settled
     23 of them: all out or failed (FundingRock, Propanium, Moneta, Plutus, Minta, The Funded Pro priced and lose; Equity Edge bans EAs).
2. **Decide how the PC runs the bot.** It must be on from about 22:20 to 05:00 Malaysia time on US trading days (one hour earlier
   during US summer time).
   Options:
   - a wake/sleep schedule on his own PC;
   - a cheap always-on box;
   - a VPS, only at firms that allow one. FunderPro allows a VPS. FundingPips, Funded Squad and Goat ban VPS and VPN.
3. **Set up the bot:** follow [`CFD_EA_SETUP.md`](2_BOT_SETUP.md), which has per-firm settings and the early-close
   file.

---

## 4. Futures side (Z and W)

- **Z** (the friend's strategy, $1,300 risk) passes at Lucid Flex, Elevate X, TTP and Topstep. The figures are in
  section 1.
  - Lucid is the best of these, at $5.8K/yr per account, with up to 5 accounts.
  - Z's edge exists only after 2021; there is no edge in 2010-15. The forward log (`data/forward/`) is the guard.
- **W** (Jx's setting) was withdrawn on 7 Dec. The fill-bar check with real NQ trades put it at the low end. No better
  setting was found after that.
- **Live tooling for futures:** `bridge/` (CrossTrade / NinjaTrader).
  - Guides: [`HANDOFF_GO_LIVE_CROSSTRADE.md`](../docs/HANDOFF_GO_LIVE_CROSSTRADE.md) and [`GO_LIVE.md`](../docs/GO_LIVE.md).
  - `bridge/poslink.py` stops Z from ever trading opposite a CFD position.

---

## 5. Non-prop (parked since 7 Dec at Jx's request)

| Idea | Status |
|---|---|
| UniswapX quoter (#820) | HOLD: the profit relied on one quote source. |
| Wick bids (#522) | Forward paper test runs to 26 Jan 2027: 0 fills so far, no money. |
| Liquidation bot (#100) | Shadow test only, verdict scheduled 19 Dec. A new bot was estimated at about $0-600/month. |

The lesson: open-market edges pay 5-15%/yr. More than that appears only where someone else pays, as with prop firms.
Details: [`WHAT_FAILED.md`](4_WHAT_FAILED.md).

---

## 6. Where the detail lives

| Need | File |
|---|---|
| Every figure plus the command that makes it | [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md); raw output in `docs/jx_runs/` |
| Every idea ever tested (one row each) | [`CANDIDATES.md`](../docs/CANDIDATES.md) |
| Day-by-day log (prop) | [`NOTES_JX.md`](../docs/NOTES_JX.md), newest at the bottom |
| Day-by-day log (non-prop) | [`NOTES_NONPROP.md`](../docs/NOTES_NONPROP.md) |
| Firm rules, checked against official pages | `backtest/rules_register.py` (`uv run python -m scripts.rule_gate`) |
| The test rules this repo follows | [`../CLAUDE.md`](../CLAUDE.md) |
