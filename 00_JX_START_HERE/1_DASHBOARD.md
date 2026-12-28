# DASHBOARD: start here (updated 27 December 2026)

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
| Payouts are $308 more than all fees | Back to 1.4% risk | PC |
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

<!-- table 10K -->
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
<!-- end table 10K -->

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
| CMC | 90% split (+20%), no minimum days (+15%) | Not worth it: more cash, no real gain |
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
- **$308 ahead:** file 4 (1.4% risk). **$616 ahead:** re-buy the 3% daily-limit version ($111) if an account fails. Both are in the figures above.
- **More accounts:** each time you are $693 ahead you can buy one more $10K, up to four. It gave about three times the profit under the old rules; not re-run yet, so expect somewhat less.

## Details
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Tests: [`PREREG_CFDRULES2`](../docs/PREREG_CFDRULES2_20261225.md), [`PREREG_CFDRULES3`](../docs/PREREG_CFDRULES3_20261225.md), [`PREREG_CFDAGREE`](../docs/PREREG_CFDAGREE_20261225.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md).
