# DASHBOARD: start here (updated 26 December 2026)

**Status:** nothing trades real money yet. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, bought again if it fails

| | Now | Before the clean-morning rule | Old settings, same rules |
|---|---|---|---|
| Profit a year | **$5,340 / $5,780** | $4,080 / $4,600 | $3,570 / $3,600 |
| Days from the first purchase to money in hand, typical | **57 / 51** | 63 / 58 | 85 / 91 |
| Slow case (1 in 10 take longer) | **144 / 109** | 157 / 147 | 238 / 242 |
| First payout, typical | **$440 / $500** | $260 / $250 | $440 / $420 |
| First year, typical | **$4,010 / $4,530** | $2,540 / $3,030 | $2,410 / $2,250 |
| Own cash, typical | **$145** | $154 | $154 |
| Own cash, bad case (1 in 20) | **$579 / $434** | $616 / $462 | $647 / $602 |
| Down after year 1 | **1.8% / 0.6%** | 7.0% / 4.1% | 9.7% / 10.2% |

If FundingPips is quick (account opens in 2 working days, payouts in 2), it is about 44 to 49 days and about $6,000 to $6,200 a year. One first payout in ten is under about $150. It covers all fees paid until then in 8 to 9 of 10 cases.

### New option (26 Dec): a spare challenge for the evenings the main account sits out
Your funded account makes no trade on about half of all evenings: a payout is being processed, the profit is already secured, or the morning is messy. A second $10K challenge can trade on those evenings. **Still never more than one trade an evening, and the spare is paid only from payouts.**

| FundingPips $10K, new random histories | Main account only | With the spare |
|---|---|---|
| Profit a year | $5,330 / $5,750 | **$6,860 / $7,060** (+29% / +23%) |
| With $10 + 2% off every payout | $5,090 / $5,570 | **$6,570 / $6,910** |
| Payouts a year | 8 / 9 | **11 / 12 to 13** |
| Waits of over 60 days between payouts | 21% / 17% | **12% / 9%** |
| First year, typical | $4,020 / $4,610 | **$4,590 / $5,190** |
| First payout, own cash (typical and bad case), losing first years | | the same |
| Fees a year, paid from payouts | $860 / $670 | $1,350 / $1,160 |

- **When:** after your first payout, once payouts are $308 ahead of all fees *after* buying the spare. Until then nothing changes.
- **Passed:** slow and quick payouts, both periods, weaker and stronger edge; repeated identically. With quick payouts the gain is +23% / +19%.
- **Allowed:** FundingPips lets you hold several accounts ($400K in total) and trade the same strategy on them.
- **The catch:** you hold two accounts and buy about five more a year (13 / 12 instead of 8 / 7). FundingPips bans "churning and burning accounts" without giving a number, so this comes a bit closer to that line.
- **Not in the bot yet.** The two bots must tell each other who trades. It is your choice, and there is time until the first payout.

**Your other $10K accounts: add a $77 FundingPips spare (26 Dec).** Same idea, but the spare is at FundingPips instead of the same firm. Still one trade an evening, and the spare is paid from payouts. Figures are 2016-23 / 2024-26:

| Main $10K account | Profit alone | Profit with the spare | First payout, day (same) | Typical own cash before | After | First year with the spare | Result |
|---|---|---|---|---|---|---|---|
| AIFO 2-Step | $4,577 / $5,190 | **$5,650 / $6,469** | 70 / 65 | $158 / $158 | $158 / $158 | $3,768 / $4,496 | Passed |
| Finotive 1-Phase | $3,948 / $4,519 | **$5,451 / $6,169** | 45 / 44 | $330 / $247 | $330 / $220 | $3,925 / $4,683 | Passed |
| Audacity Ability One | $4,157 / $4,896 | **$5,328 / $6,282** | 133 / 120 | $395 / $237 | $316 / $237 | $2,922 / $4,177 | Passed |
| CMC Direct | $2,522 / $2,932 | **$4,611 / $5,113** | 39 / 39 | $596 / $447 | $447 / $447 | $2,892 / $3,523 | Passed |
| Blueberry Prime | $3,589 / $3,563 | **$4,404 / $4,434** | 87 / 92 | $336 / $336 | $336 / $336 | $2,934 / $3,098 | Passed |
| WSFunded Ultra | $2,614 / $2,751 | **$4,132 / $4,376** | 92 / 93 | $237 / $171 | $237 / $158 | $2,625 / $3,067 | Passed |
| BrightFunded | $1,979 / $2,012 | **$3,554 / $3,896** | 98 / 98 | $472 / $384 | $384 / $325 | $1,989 / $2,309 | Passed |
| FTMO Swing | $2,119 / $2,545 | **$3,450 / $3,973** | 113 / 116 | $196 / $196 | $196 / $196 | $1,839 / $2,540 | Passed |
| FXIFY Pay Later | $1,601 / $1,857 | **$3,014 / $3,688** | 133 / 119 | $94 / $89 | $99 / $89 | $1,178 / $1,785 | Just missed: own cash up $5 |
| Blueberry Flex | $903 / $1,458 | **$2,278 / $3,271** | 191 / 161 | $465 / $310 | $465 / $310 | $376 / $1,222 | Passed |

- **Nothing got worse at the nine that passed** (first payout day, slow cases, own cash, first year, losing first years), with slow and quick payouts and a weaker or stronger edge.
- **Part of the gain is simply that FundingPips is the strongest account.** FundingPips with a FundingPips spare still earns the most: $6,860 / $7,060.
- **AIFO works too,** because it is only one account at AIFO. Its commission is still to be checked.
- **FundingPips with an AIFO spare:** +11% / +14%, but the first year is 5% lower in 2016-23, so it failed.
- **A spare at the same firm** works only at FundingPips. WSFunded passed the numbers (+11% to +16%), but bans accounts that "coordinate their trading activity".
- **AIFO, buy with crypto:** bank payouts need 2 to 3 more business days, and AIFO pays back the way you bought. Crypto brings the first payout 2 to 4 days sooner with the same profit, minus network and exchange costs.

### Before that: three waiting days cut out, for free
On the same random histories: **+3% / +7% profit, 1 to 4 days faster, typical own cash $154 to $145.**
- **The evening your funded account opens (and after every payout, when trading is switched on again):** let the bot run that same evening. If it opens too late for the bot, make one 0.01-lot US100 trade by hand and close it after 5 minutes, not near big news. The 14 days start at the first trade.
- **Payout day:** ask for the payout even if the bot didn't trade that morning, as soon as at least $100 is there.
- **After a failure:** use the reset button within 7 days. It is 12% cheaper after a failed challenge, 7% after a failed funded account.

About 24 days go into passing, then 18 to 20 days are fixed by FundingPips' own rules, so little waiting is left to cut.

**Own cash here is close to the lowest possible:** $145 is two challenge fees ($77 + $68). In 33% / 41% of histories the first $77 is enough, in 55% / 70% two fees are. More than 100 other settings, including safer challenges after failed tries, found nothing cheaper without losing days or profit.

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
| FundingPips 1-Step Flex $10K | Ready | $77 | **$5,338 / $5,783** | 57 / 51 | 144 / 109 | $443 / $501 | $145 / $145 | $579 / $434 | $4,005 / $4,530 | 1.8 / 0.6 | $859 / $677 | 621 / 854 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$3,658 / $3,498** | 91 / 92 | 190 / 206 | $427 / $380 | $336 / $336 | $1,232 / $1,008 | $2,862 / $2,686 | 9.6 / 6.0 | $906 / $639 | 404 / 547 |
| WSFunded Ultra $10K | Ready | $79 | **$2,629 / $2,686** | 93 / 94 | 235 / 221 | $440 / $385 | $237 / $237 | $948 / $632 | $2,154 / $2,184 | 9.5 / 8.6 | $567 / $416 | 464 / 646 |
| FTMO 2-Step Swing $10K | Ready | $98 | **$2,138 / $2,486** | 113 / 116 | 290 / 263 | $230 / $242 | $196 / $196 | $882 / $533 | $1,549 / $1,861 | 14.0 / 9.6 | $459 / $324 | 466 / 767 |
| BrightFunded Bright $10K | Ready | $96 | **$2,001 / $1,978** | 98 / 94 | 254 / 240 | $354 / $356 | $384 / $384 | $1,728 / $1,344 | $1,492 / $1,495 | 22.9 / 18.5 | $963 / $774 | 208 / 256 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$1,622 / $1,838** | 130 / 120 | 312 / 246 | $514 / $420 | $94 / $89 | $376 / $258 | $1,081 / $1,307 | 18.0 / 10.8 | $310 / $278 | 523 / 661 |
| Blueberry Flex 1-Step $10K | Ready | $155 | **$926 / $1,465** | 190 / 168 | 478 / 429 | $285 / $248 | $465 / $310 | $1,323 / $957 | $336 / $838 | 40.6 / 29.6 | $590 / $498 | 157 / 294 |
| AIFO 2-Step $10K | ⚠ check the commission first: up to $5 a lot is fine | $79 | **$4,515 / $5,152** | 67 / 65 | 171 / 141 | $371 / $339 | $166 / $158 | $711 / $474 | $3,481 / $3,918 | 6.0 / 2.1 | $976 / $794 | 463 / 649 |
| Finotive 1-Phase $10K | ⚠ payout cuts reported, buy later | $110 | **$3,943 / $4,543** | 43 / 43 | 113 / 98 | $359 / $333 | $330 / $220 | $1,292 / $852 | $3,599 / $3,948 | 6.8 / 1.9 | $1,738 / $1,431 | 227 / 317 |
| Audacity Ability One $10K | Waiting: lot size | $79 | **$4,233 / $4,892** | 134 / 121 | 350 / 282 | $1,533 / $1,484 | $395 / $237 | $1,580 / $948 | $3,065 / $3,514 | 15.5 / 8.6 | $1,186 / $1,043 | 357 / 469 |
| CMC Direct $10K | Waiting: bot rebuild, Malaysia not confirmed | $149 | **$2,487 / $2,918** | 37 / 42 | 108 / 105 | $260 / $172 | $596 / $447 | $2,437 / $1,578 | $2,250 / $2,589 | 15.4 / 10.6 | $2,601 / $2,031 | 96 / 144 |
<!-- end table 10K -->

- **FundingPips is still the best first account:** most profit for very little own cash. Only Finotive and CMC pay faster, and both need more cash. Only FXIFY needs less cash, and it earns about a third as much.
- **Payout transfers cost about 2% to 4% of the yearly profit** at every firm (FundingPips $5,338 / $5,783 becomes $5,175 / $5,610). Details at the bottom of [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md).
- Venus and Finotive Pro: no $10K price found. $100K table and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md). **Topstep** no longer sells its 50K account to new traders in Malaysia (since 15 Dec). **Lucid** pays Malaysia by bank transfer through WorkMarket, no longer in crypto.
- Since 25 Dec every firm here is tuned with the same size rule and the same depth, FundingPips included.
- **Checked 25-26 Dec, your three questions:** Finotive, CMC and WSFunded, see [the check below](#finotive-cmc-and-wsfunded-checked-26-dec).
- **Audacity $10K is now $4,233 / $4,892** (was $3,585 / $4,192): I had missed a rule on its own page. You keep 85%, not 75%, when the profit you ask for is at least 10% of the account. Its commission is $10 a lot; if one lot is $10 or $20 a point it still makes about $3,900 to $4,600. At $1 a point it is not worth buying.
- **AIFO $10K is now $4,515 / $5,152** (was $4,178 / $4,875), same own cash and same first payout: once you are ahead, buy the next account with two paid upgrades. See [paid upgrades](#paid-upgrades-26-dec).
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

## Waiting on you
1. **FundingPips free trial on your PC** from Monday 28 December. Send a screenshot of US100 > Specification (contract size 20, volume step 0.01), and the bot's journal after 5 to 10 trades. Run `auto_pc/2_TEST_WAKE.bat` once.
2. **Then one $10K 1-Step Flex, 2% daily limit, $77, Bi-Weekly 80%.** Payout by card or crypto (from $100; bank and Rise need $500). Keep about **$620** ready in total.
3. **CMC (optional):** nothing to do now. The commission is found. The bot would first have to be rebuilt for its platform.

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
- **That the edge continues.** Real 2024-26 prices give +0.16 of the risk per trade, which is good but not statistically certain. In 2010-15 it made almost nothing.
- The profit isn't a calculation bug: two separate programs agree on the trades (100% of 2,804 days) and on the account money (to the cent).

## Later, once payouts come in
- **$308 ahead:** file 4 (1.4% risk). **$616 ahead:** re-buy the 3% daily-limit version ($111) if an account fails. Both are in the figures above.
- **More accounts:** each time you are $693 ahead you can buy one more $10K, up to four. It gave about three times the profit under the old rules; not re-run yet, so expect somewhat less.

## Details
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Tests: [`PREREG_CFDRULES2`](../docs/PREREG_CFDRULES2_20261225.md), [`PREREG_CFDRULES3`](../docs/PREREG_CFDRULES3_20261225.md), [`PREREG_CFDAGREE`](../docs/PREREG_CFDAGREE_20261225.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md).
