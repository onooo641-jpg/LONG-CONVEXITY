# Daily log: what we did each day

Newest day first. Days are UTC, so late work can be the next morning in Malaysia.
Every figure is from a backtest. **Don't add the days together:** each day used the settings and checks of that day, and some older figures were corrected later. The current numbers are on the [dashboard](1_DASHBOARD.md).

## 2 Jan

- **Your question: is there a way to be paid sooner, or to need less than $154?** Eight new tests on your plan, none passed, no setting changed ([what failed](4_WHAT_FAILED.md)).
- **One came very close:** take the first payout early, then trade bigger. Half of all accounts would be paid 4 to 7 days sooner, 1 to 3 more in 100 would be paid at all, and the first year would earn 0.4% to 3.3% more. It missed two of the limits I had set beforehand, so it isn't in use ([figures](1_DASHBOARD.md#new-on-2-january-paid-sooner-or-with-less-than-154)).
- **Where the days go:** about half are FundingPips' own waiting times (ID check, 14 days until the first request, payment). The challenge itself typically takes 23 to 25 days.
- **Own cash:** still $154 at most. With a 20% code about $63 on the day you buy, and about $69 more only if the first try fails (53 / 34 of 100 cases).
- **Weekly check of the firms' pages (26 Dec to 1 Jan):** nothing that changes your plan or a figure. FundingPips isn't part of this automatic check, so send me a screenshot of its checkout page before you pay.
- **Your question: should you audit the whole strategy?** I rebuilt the trades from raw prices with new code, and all 2,988 shared days match. Another audit can find mistakes, but it can't prove the future. Only real trades and a real payout can.
- **Your question: is there a mistake in the maths?** I recalculated the first year with a separate program. It agrees with the main one within about 1% ([dashboard](1_DASHBOARD.md)).
- **Outside audit, all 12 points checked** ([answers](../docs/AUDIT_OUTSIDE_20270102.md)): two real errors, both in my small check program, not in the bot or the dashboard figures. Long bad stretches make 2016-23 up to 9% lower. Second round: luck from trying thousands of settings tested, 0 of 4,000 random markets since 2016 gave a result as good. The strategy is now frozen. Third round: two weak spots in my tests, both fixed, no figure of yours changed. After round four the audit is finished.
- **Checklist for Monday's trial trade written down in advance** ([list](../docs/TRIAL_RECORD.md)): it judges how the trade was placed, not whether it wins. **Your decision today:** buy on Tuesday if everything on it is right, win or lose. This replaces waiting for the first win (30 December). The limits stay fixed.
- **Maybe it doesn't work? Checked again:** other people's tests say the public idea earns about nothing after costs, and ours says the same for every morning together (+0.04 stops). Only clean mornings earned (+0.26), in 10 of 11 years.
- **Your decision if both tries fail:** one third try, only if it was bad luck and [four conditions](1_DASHBOARD.md#if-both-tries-fail) are met. No fourth.
- **Does the ROI make sense?** Calculated with a weaker trade: with half its past advantage the first year is $2,038 / $2,440 on average, with none about $1,350 / $1,130 and half of the cases lose money ([dashboard](1_DASHBOARD.md)).
- **TradingView script in your chart's colours:** light blue for a win and the target, grey for a loss and the stop, dark blue for the boxes. Nothing else changed.
- **Your question: on how many of the 365 days does it trade?** Typically 116 / 102 in your first year. The bot's rule gives a trade on about 257 days a year, and 128 of those are clean mornings ([dashboard](1_DASHBOARD.md)).
- **A mistake of mine found and repaired:** my test of 30 December for "move the stop into profit until the first payout" had three errors in the program. Run again at all eleven $10K accounts, it still fails; for your plan by less than I had written.

## 1 Jan

- **More profit for your plan: one change passed.** Once payouts are $308 more than all fees, the bot risks 1.55% a trade instead of 1.4%. Average first year $2,779 / $3,732 -> **$2,868 / $3,934**; the chance and day of the first payout, your own cash and the years below zero stay the same. The ten other $10K accounts gain 1% to 4%, because their second try is FundingPips. It's in the new ZIP ([figures](1_DASHBOARD.md#new-on-1-january-slightly-bigger-trades-once-youre-308-ahead)).
- **Tested for the same three goals, all failed:** an even bigger size, the $111 account earlier, bigger trades at the ten others after the first payout, and a second, calmer trade (overnight, gold, skipped mornings, one index against another). Nothing new for a faster first payout or less own cash ([details](4_WHAT_FAILED.md)).
- **MT5's file is in: trade 4 was a loss (-$1,460), not a win.** At 10:59:35pm FundingPips' price touched the stop by 0.15 points; the charts and the futures prices stayed just below it and ended 2.8 to 2.9 stops ahead. Trade 3: -$1,545, filled 2 seconds late and about 4 points worse. All four trades have the right side, size, stop and target. Balance $94,123. Next trade Monday 4 January at 10:36pm.
- **TradingView script:** it now says "came close to the stop: check MT5" after a close call like trade 4 ([paste it again](2_BOT_SETUP.md#see-the-trade-on-tradingview-optional-29-dec)).
- **How often do a few points decide?** With the stop 5% nearer, 10 of 315 past winners would have been lost; 5% further, 7 losers saved. The average trade stays the same either way.
- **Your question about another target:** counted on all clean trades since 2016. Nearer earns less in both kinds of market, further earns more in one and less in the other. 8 times the stop stays ([details](4_WHAT_FAILED.md)).
- **New search for more profit, a faster payout and less cash (your plan and the ten other $10K accounts):** 13 rules for the open trade: a stop that tightens with time, a stop at the morning's low or high, closing when the other indices turn. None passed; the best one earned more in 2016-23 and less in 2024-26. No setting changed ([details](4_WHAT_FAILED.md)).
- **Regular check:** no rule change at the firms we use (FundingPips' and CMC's pages can't be scanned automatically). Paper log of the bot's trade since 10 December: 15 trades, 6 wins, +16.8 times the risk before costs, most of it from a few big wins.

## 31 Dec

- **TradingView script fixed.** The old one drew the stop too far away; the new one runs on your phone and shows the 30 Dec trade as stopped at 60 points.
- **Another search for your plan and the ten others:** stops close to today's, and size by how clean the morning is. None of 30 versions passed, so the settings stay ([details](4_WHAT_FAILED.md)).
- **Outside the box: payouts that take the same trade in your own small account.** More money on average (13% to 21%), but the typical year got slightly worse in a market like 2016-23, and real broker costs eat most of it. Not adopted ([details](4_WHAT_FAILED.md)).
- **Every other firm again, as a $10K account:** all 321 firms on a comparison site, 624 accounts that $154 can buy. One, FXC Funded for $42, beats your plan on paper on all three goals, but one of its rules can hit the bot and there are reports of refused payouts. So nothing changes ([details](4_WHAT_FAILED.md)).
- **Trial trade 3 (Wednesday, 10:36pm):** a sell, stopped out at 10:47pm, about -$1,400 of trial money. Exact figure once I have MT5's.
- **Trial trade 4 (Thursday, 10:36pm):** a sell on a morning that was only just clean (0.53 on futures prices, the line is 0.5). Stopped out at 10:59pm by 0.15 points, then the price fell up to 367 points the right way (MT5's figures, 1 Jan).
- **Small saving when you pay:** I count 2.5% extra for paying in dollars by card. A card with a lower dollar fee saves $1 to $2 on each $77 ([steps](2_BOT_SETUP.md#get-paid-prepare-this-before-the-first-payout-30-dec)).
- **Outside the box on everything: one find, for after your first payout.** If an account fails then and $500 of your payouts is left, FundingPips' $25K can replace it. Average first year +25% to +35%, first payout and own cash the same. Your choice later, nothing to do now ([figures](1_DASHBOARD.md#new-on-31-december-a-choice-once-youve-been-paid)). No bigger first account for $154, no news trade and no refund offer that works ([what failed](4_WHAT_FAILED.md)).
- **The same search, second part:** a $5 challenge at FXIFY kept as a voucher, PumpkinVine's $50 account, firms that pay when you pass, a cheap third try. None passed ([what failed](4_WHAT_FAILED.md)).
- **What you control is worth more than most ideas: the PC running every evening.** 1 missed evening in 10 costs 10% to 11% of the first year's money and about 4 days until the first payout. So the new ZIP sends "Ready. Trade at 10:36pm" to your phone at about 10:15pm. If nothing comes, START can still save the evening until 10:33pm ([how](2_BOT_SETUP.md)).
- **Backup for an evening without the PC:** the TradingView script now shows the lots too, so you can place the trade on your phone ([5 steps](2_BOT_SETUP.md#pc-cant-run-tonight-place-the-trade-on-your-phone-optional-31-dec)). The bot stays out if you placed a trade by hand, so there are never two at once.
- **A gap in the PC pack closed:** if you had logged in to the bought $10K account shortly before 10:36pm, the bot could have traded it once with the trial's $100K size, and START didn't work at that time. Now the bot refuses an account that doesn't fit its settings (v1.39), and START sets up a new login at any time.
- **FundingPips' code changed:** `XMAS22` is gone. With a 20% code the plan needs about $129 instead of $128, without one $145.
- **PC message changed:** if an account fails while $500 of your payouts is left, it now says not to press Reset and to ask me first. You get it with the ZIP on the day you buy.
- **How long until RM10,000 a month?** Not in the first year. Growing at Audacity after that, the middle case is about 22 to 27 months ([table](1_DASHBOARD.md#how-long-until-rm10000-a-month-31-dec)).

## 30 Dec

- **Fourth search: the first year again, all three goals.** Result: one sure gain, a cheaper way to get paid. No trading idea passed, so the bot's settings stay as they are.
  - **Payout in USDT through Hata to your bank: confirmed.** Your plan +$40 to +$116 in the first year, and no more waiting for $500 (8 to 13 days). The ten others +1.0% to +4.4% where the firm pays in a coin Hata takes. Own money stays the same ([steps](2_BOT_SETUP.md#get-paid-prepare-this-before-the-first-payout-30-dec)).
  - **Does this much return make sense?** Yes: the dollars are those of a $10,000 account, but you put in only $154. With random trades the plan would make $749 / $526 instead of $2,780 / $3,822 ([table](1_DASHBOARD.md#why-is-the-return-so-high-30-dec)).
  - **If both FundingPips tries fail** (29% / 12% of the cases): a third $77 try there is worth it, average first year +15% / +6%, 85% / 96% paid within a year instead of 71% / 88%. It needs up to $232 of your money, so your plan stays at $154 and you decide only then ([table](1_DASHBOARD.md#if-both-tries-fail)).
  - **Splitting the trade into three parts** makes more accounts reach a payout (76 instead of 71 in 100) but costs 7% of the money and 11 days. Used only in the challenge, it gains too little ([details](4_WHAT_FAILED.md)).
  - **A second market for the messy evenings** (oil, currencies): costs would be about 3 to 6 times higher than on the US100. Not worth buying prices for.
- **Third search: again only the first year, and the mirror you asked about.** Result:
  - **The mirror fails.** Taking the other side of every trade wins 81% of the evenings but loses money, and passes 0% to 1% of the challenges. FundingPips first and another firm second is worse too, at all ten.
  - **Trade sizes at the ten others:** one small gain at Audacity (+0.8% in the first year), a choice at CMC (4% more money, first payout 2 to 3 days later in 2016-23) and at AIFO (3 in 100 more accounts paid), seven unchanged.
  - **How the payout reaches you is worth 1% to 5% of the first year** ([table](1_DASHBOARD.md#new-on-30-december-your-first-year)). About half of the first payouts are under $500 and need crypto or a card. If neither works for you, waiting for $500 costs no money on average, but 8 to 13 days.
  - **Mistake of mine, corrected:** in the first-year table your plan's line was before card and payout fees, the ten others after them. Now $2,815 / $3,736 instead of $2,829 / $3,907. FundingPips stays the best start, but AIFO first comes closer than I had said. The plan's table now also shows the first year after those fees: $2,804 / $3,742.
- **Second search: only the first year (your plan and the ten other $10K accounts).** Result:
  - **Your plan: no change, it still earns the most in the first year.** Five ideas for it failed ([what failed](4_WHAT_FAILED.md)).
  - **The ten others: more money in the first year at all of them** if the second account is FundingPips instead of the same firm. For example WSFunded with money for two tries: paid within a year 45% / 54% before, **62% / 76%** now, average $1,216 / $1,542 before, **$2,045 / $2,759** now ([table](1_DASHBOARD.md#new-on-30-december-your-first-year)). At CMC and Finotive the first payout comes later.
  - **Clicking on time matters:** asking for each payout one day late costs about 2% of the first year, a week late 9% to 13%.
- **Found while checking: the PC would have reminded you too late.** It only spoke up from $300 of profit, not on the first allowed day from $100. (That alone costs almost nothing on average; forgetting the day costs 2% to 13%.) It also called an order refused during a payout a problem, though that is normal. And these pages didn't mention the **Set Reward Cycle** click, without which a funded account can't trade. All fixed and tested on a Windows server with a real MT5.
- **Search for more profit, a faster payout and less own cash (your plan and the ten other $10K accounts).** Result:
  - **More profit from the second year on: passed.** After one year a failed account is replaced by a bigger one at Audacity instead of FundingPips, paid from payouts only. Your plan by 1 January 2030, average: $22,356 / $28,849 before, **$56,354 / $86,792** now. Year 1, first payout and own cash are exactly the same. Also passed for the accounts at Audacity, AIFO, CMC, Blueberry Prime and BrightFunded ([dashboard](1_DASHBOARD.md)).
  - **Blueberry Flex: passed.** No fixed target in the challenge any more: $1,327 / $1,980 a year became $1,484 / $2,077, first money about 20 days sooner, own cash the same. New challenge file.
  - **Your first year: nothing new found.** Six ideas failed ([what failed](4_WHAT_FAILED.md)).
- **Two mistakes of mine found by my own checks before anything was used:** the ten other accounts had money for only one try instead of two (the card fee was missing from the budget), and the money ahead was counted without the card fee. Both fixed, everything run again.
- **You decided to wait for the first win in the trial before buying, for peace of mind.** For the money it makes no difference: since 2016 the next clean trade won 22% of the time after a win and 23% after two or three losing nights. It lets me check how a winner is closed, which no trade has shown yet. In 1 of 3 to 1 of 4 cases the trial account reaches its 10% loss limit before the first win (since 2016: 33%, since 2024: 26%). That costs nothing; then we go by the trades we have.
- **An entry time that adapts (your idea): 19 versions tested, none is clearly better.** Good news from it: on clean mornings, entering a third each at 10:35, 10:36 and 10:37pm made the same as 10:36pm alone (+263 against +262 stops in 2016-23), so the exact minute matters less than I feared.
- **Why 10:36pm, and one trade a day:** of 16 entry times, 10:36pm made the most since 2016 (+260 stops after costs). 10:35pm made +215, 10:50pm +219, but 10:37pm only +23, so part of its lead is luck. From 1am on, every time lost. One more trade after a win: possible on 8 days in 100, and +27 stops in 11 years, with nothing left in 2024-26. Not worth adding.
- **2026 by start month, status on 28 December:** January 100% paid out ($6,060 average), February 25% ($1,241), March 40% ($2,356), April and May 0% (-$149), June 100% ($1,693), July 100% ($1,594), August 100% ($1,622), September 75% ($1,162), October 50% ($201). November and December starts had no payout yet: too early, the first one usually takes about 63 days.
- **Trial trades 1 and 2 checked from your `FOR_CLAUDE.txt`: both correct.** Direction, size, stop, target, time and money all match the rule to the cent. No commission was taken. 2 of 3 clean trades done.
  - 28 Dec: sold 1.17 lots at 27,745.32, stopped at 27,807.68, -$1,459.22.
  - 29 Dec: bought 1.20 lots at 27,901.13, stopped at 27,842.29 at 1:01am, -$1,412.16. Balance $97,128.62.
  - Trading costs were 2.6 and 0.9 points. My backtest counts 3.1, so real trading has been a little cheaper so far.
- **Correction: 29 Dec was a clean morning, not a messy one.** I had used the index price on TradingView (score 0.48). FundingPips' price moves like the futures, and there the score was about 0.67. So the paid challenge would very likely have taken this trade too, and lost.
- **TradingView script changed for the same reason:** use it on **OANDA:NAS100USD**, not on NDQ. That price moves like FundingPips'.

- **Do clean mornings win more often every year?** In 9 of 11 years, yes. All years: clean 23% wins (314 of 1,380), messy 17% (232 of 1,400). Clean mornings made 427 stops after costs, messy ones lost 181. The exceptions were 2017 and 2023.

## 29 Dec

- **TradingView script:** draws the bot's trade by itself every evening ([`TRADINGVIEW_SCRIPT.txt`](TRADINGVIEW_SCRIPT.txt)). Same entry, direction and kind of ending as the backtest on 224 of 224 days; its stop can be off (30 Dec: 87 points instead of about 58 to 60; new version on 31 Dec), so trust MT5. Rewritten once so a phone can paste it. It runs on your phone.
- **Trial trade 2 (by the market):** buy at 27,901, stopped at 27,842 at 1:01am, one normal loss. The same trade the backtest rule gives. Confirmed on 30 Dec. No change to profit.

**All $10K accounts searched again (you asked for more profit, faster and with less money, nothing worse):**
- **CMC: $2,924 / $3,132 -> $5,637 / $6,009 a year.** 2.4% a trade after the first payout, and later accounts are the cheaper Classic ($99). First money and first payout stay the same. The CMC bot can do it already.
- **Audacity: $3,656 / $4,157 -> $5,167 / $6,088 a year, first money 8 weeks sooner, about a third less own cash.** Its 2-Step programme instead of Ability One, same $79.
- **AIFO, FTMO, WSFunded, Blueberry, BrightFunded: +0% to +16%,** mostly because the firms' free account growth is now counted.
- **Your FundingPips plan:** its other programmes, other sizes and a special two-try rule were all worse. Its chance of a payout with $154 is now 71% / 88% (was 71% / 86%): I had not allowed news trades in the challenge, FundingPips does.
- Both new plans also made more than the old ones on Nasdaq 2013-15, which nobody tuned on.

**Second search the same day (you asked again):** a stronger or dearer version of each account, bought only from payouts already received. Own cash and first payout stay the same. Four passed, repeated with identical results:
- **FTMO: $2,305 / $2,873 -> $3,891 / $4,150 a year.** From $882 ahead, the next account is type Standard instead of Swing.
- **CMC: $5,637 / $6,009 -> $6,278 / $6,761.** From $1,203 ahead, Classic with both paid extras. I had wrongly assumed the extras are lost; CMC gives them back when you pass.
- **Finotive: $3,852 / $4,500 -> $4,274 / $5,169.** From $1,870 ahead, bigger positions (20x).
- **Blueberry Flex: $807 / $1,423 -> $1,327 / $1,980.** From $1,904 ahead, Prime instead.
- All of them also made more on Nasdaq 2013-15, which nobody tuned on (Blueberry Flex couldn't be checked there).
- **Your plan:** nothing passed fully. One choice for later: the next account at CMC once $668 ahead, +9% to +21% a year on average, but a 4% weaker typical first year in one of four checks.
- **Didn't work:** information the bot never used (24 rules), other stock indexes on messy mornings, a tiny trade on the first funded day at the other firms, free competitions, switching a running account. See [what failed](4_WHAT_FAILED.md).
- New bot files for FTMO Standard and Finotive 20x trade exactly like the backtest. The CMC bot knows the extras: 1,954 trades on 2,848 weekdays, one difference (the market halt of 16 March 2020).
- FTMO $100K corrected for its real opening time (up to 4 working days): $14,189 / $16,909 a year (was $14,297 / $17,137).

**Third search the same day (you asked about payout time and own cash):**
- **FTMO: $3,891 / $4,150 -> $5,361 / $5,611 a year, first money about 8 days sooner.** Its £10,000 account costs the same €89 as $10,000, and the bot now closes at +3% until the first payout. Repeated on new histories, and with a pound 10% weaker: still about 20% more.
- **Eight other accounts could get the first money 5 to 18 days sooner** with the same early close, but each has a small cost, so nothing is switched on. The table is on the [dashboard](1_DASHBOARD.md).
- **Your plan: no change.** Everything that makes it faster also makes the first year weaker.
- Filling missing trading days at weekends helps too little to count.

**Is FundingPips still the best for $154? Yes.** All 11 accounts with the same money: FundingPips has a 71% / 88% chance of a payout and $2,829 / $3,907 after a year on average. Next is AIFO with 56% / 65% and $2,602 / $3,673, if it charges no commission. All 11 are on the [dashboard](1_DASHBOARD.md).

**Four mistakes in the bot files found and fixed:** at WSFunded and Audacity the funded bot could have waited forever for a payout, at Finotive the same setting cost up to 5%, and BrightFunded had no $10K files. All ten accounts now trade exactly like the backtest (0 differences in 1,000 histories). FundingPips' files were right.

**Can you see a bad year coming?** No. After a weak stretch (under 18% winners in the last 60 trades), the next 60 won 20.5%; after a normal stretch, 19.3%. The yearly swings from 16% to 22% are no bigger than plain luck around 19.6%. So a bad stretch is no reason to stop, and a good one no reason to risk more.

**Projection from 1 January 2027** ($154 at most, after fees): on average $6,619 / $9,072 by 1 January 2029 with the $10K only, $10,098 / $13,279 with the bigger account after one year. 31% / 12% of the runs lose both tries (about $148). Table on the [dashboard](1_DASHBOARD.md).

**Your plan year by year ($154 at most, started in every week of that year, real weeks in their real order):**

| Year | Clean mornings won | Win rate | Result, in stops | Chance of a payout | Typical day | First payout | Money after 12 months, average |
|---|---|---|---|---|---|---|---|
| 2016 | 34 / 135 | 25% | +68.1 | 73% | 66 | $313 | $1,543 |
| 2017 | 21 / 129 | 16% | -27.4 | 27% | 54 | $671 | $1,211 |
| 2018 | 24 / 126 | 19% | +34.5 | 66% | 66 | $322 | $2,417 |
| 2019 | 34 / 133 | 26% | +77.0 | 100% | 60 | $483 | $6,494 |
| 2020 | 28 / 128 | 22% | +25.3 | 75% | 58 | $379 | $2,839 |
| 2021 | 33 / 131 | 25% | +65.4 | 81% | 48 | $579 | $4,675 |
| 2022 | 30 / 130 | 23% | +29.0 | 79% | 67 | $442 | $2,464 |
| 2023 | 21 / 125 | 17% | -1.4 | 52% | 85 | $361 | $992 |
| 2024 | 32 / 121 | 26% | +57.2 | 89% | 65 | $417 | $3,414 |
| 2025 | 31 / 124 | 25% | +55.5 | 98% | 62 | $563 | $5,027 |
| 2026 | 33 / 123 | 27% | +62.5 | 46% so far | 51 | $414 | $1,857 so far |

2026 counts starts from January to June, up to 28 December. All starts 2016 to 2025: 74% got a payout, first money on day 63, first payout $444, $3,073 after 12 months.

**Why 2026 looks weak:** its 12 months aren't over. Cut off at 28 December in the same way, 2016 to 2025 make $2,404 on average and 2026 makes $1,857. The rest is March and April: only 3 of 24 clean mornings won, and all April and May starts lost both tries. The minute data I bought ends on 28 October; the days after that now come from FundingPips' own past prices and free minute data.

**Win rate per year, trading every morning (one stop = one normal loss):**

| Year | Wins / trades | Win rate | After costs, in stops | Longest losing run |
|---|---|---|---|---|
| 2016 | 49 / 254 | 19% | +12.2 | 18 |
| 2017 | 50 / 256 | 20% | +12.9 | 25 |
| 2018 | 41 / 256 | 16% | -9.7 | 31 |
| 2019 | 52 / 256 | 20% | +41.2 | 14 |
| 2020 | 46 / 259 | 18% | -14.8 | 16 |
| 2021 | 56 / 257 | 22% | +56.3 | 15 |
| 2022 | 55 / 258 | 21% | +42.9 | 14 |
| 2023 | 46 / 257 | 18% | +2.7 | 32 |
| 2024 | 56 / 257 | 22% | +78.6 | 18 |
| 2025 | 54 / 257 | 21% | +25.9 | 13 |
| 2026 | 54 / 255 | 21% | +32.7 | 19 |

Together 559 of 2822, 20%. 2018 and 2020 lost money.

**Why 2018 and 2020 lost:** a few bad months (March and December 2018; January, July and November 2020) and messy mornings. Clean mornings made money in both years (+34.5 and +25.3 stops), messy ones lost (-44.2 and -40.1). By chance alone about 3 in 10 years would lose, so two in eleven is normal.

**Win rate of all of 2026 (to 28 December):** 54 of 255 trades won, 21%. By month: 29, 30, 9, 10, 29, 14, 13, 24, 23, 14, 24, 42%. Longest losing run: 19 trades. January to 28 October alone was about break-even after costs; the gain came in November and December.

**Win rate of the last 8 months (May to 28 December 2026):** 38 of 171 trades won, 22%. By month: 29, 14, 13, 24, 23, 14, 24, 42%. Three months lost money (June, July, October), five made money. Longest losing run: 13 trades. To 28 October from our data before costs, after that from FundingPips' own prices.

**START after a shutdown during an open trade:** it said "nothing to do" without starting the bot again, so the 4:56am close would have been missed (the stop and target still work without the PC). Fixed in the new ZIP.

**What if fewer than 2 in 10 trades win?** Your plan, $154 at most (2016-23 / 2024-26):

| Trades that win | Payout chance | Average after a year |
|---|---|---|
| About 2 in 10 (backtest) | 74% / 88% | $3,041 / $3,835 |
| 17% | 61% / 68% | $1,853 / $1,692 |
| 16% | 56% / 66% | $1,367 / $1,685 |
| 15% | 45% / 44% | $917 / $590 |
| 12.5% (1 in 8) | 34% / 26% | $273 / $83 |
| 1 in 10 | 21% / 18% | -$38 / -$61 |
| 1 in 15 | 4% / 5% | -$141 / -$139 |

In 2,780 trades since 2016, every year had 16% to 22% winners. The worst 60 trades in a row had 8%, the worst 125 had 14%.

**Can the payout chance reach 93%?** 60 versions tested on your plan (chance in 2016-23 / 2024-26):

| | Chance | First payout | Typical day |
|---|---|---|---|
| Your plan, two tries ($154) | 73% / 87% | about $440 | 65 / 63 |
| Your plan, a third try allowed ($222) | 82% / **93.5%** | about $440 | 72 / 65 |
| Smaller funded trades (0.6%) until the first payout, two tries | 82% / **93%** | about $200 | 73 / 68 |
| Very small trades everywhere, two tries | 95% / **99%** | about $200 | 242 / 259 |

Nothing changes: the smaller trades raise the chance mostly by making the payout smaller.

**The same idea at the other $10K firms** (clean mornings only in the challenge until the first payout). It passes at two: **Finotive** 53% / 57% -> 60% / 68% chance with two tries, 9-12 days slower; **Audacity** 28% / 35% -> 35% / 45%, 8-12 days slower. First-year money goes up 11-25%, long-run profit down 1-2%. At WSFunded, FTMO and BrightFunded the chance also rises, but the first payout comes 16-31 days later. No real gain at AIFO and CMC; FXIFY could not be measured this way. Nothing to do: these files get made if you buy there.

## 28 Dec

**First trial trade:** sold NDX100 at 10:36pm Malaysia, 1.17 lots at 27,745.32, stop about 27,805. Market prices from two sources (Nasdaq index and futures) agree: right direction, fill 3 points from the index at that minute, and the stop was reached at about 11:10pm. So about -1.4% (about $1,400 of trial money). Best point before that: 95 points in profit. Not final until the bot's own file is read.

**Raising the chance of a payout.** 98 other stops, targets and sizes for the challenge: trades can win up to 51% of the time instead of 19%, but the first payout then takes 5 to 8 months instead of 50 days and earns about half. One trade-off is worth a choice: in the challenge, trade only on clean mornings. Payout chance with two tries 63% / 74% -> 71% / 87% (2016-23 / 2024-26), about 15 days slower, money after a year 5% less / 8% more. Kept forever, it earns less in the long run (-18% / -7%). **Better: clean mornings only until the first payout, then every morning again.** Same better chance (61% / 73% -> 71% / 86%), about 15 days slower, 11-12% more money after the first year on the $154 plan, and only 1-2% less a year in the long run. **You chose this one (29 Dec).** The bot's ZIP now does it: the trial trades every morning, a bought challenge only clean mornings, and after your first payout it goes back to every morning by itself. Tested on Windows with a real MT5: all checks passed. Also fixed: on a messy morning the bot would not have reported a reached target.

**The past-prices check passed: 3 clean trial trades instead of 5 to 10.** The bot was replayed on FundingPips' own prices for 45 mornings (23 Oct to 24 Dec). Usual spread 1.0 points (4 or less needed), average jump past the stop 1.3 points (2 or less needed), same direction as our data on 39 of 39 shared days. On those 39 days FundingPips' prices gave +34 times the risk, our data +28 before costs. That period was good; it doesn't show what comes next.

**What the lower cost is worth:** about 1 point a trade, or $130 to $175 a year on the $10K account (2-3%). Not added to the figures until real orders confirm it.

**Regular check.** No rule change found on the pages we scan (FundingPips' and CMC's pages can't be scanned automatically). The daily paper log missed US half-days, although the bot trades them; fixed. 24 Dec added: a buy, +0.21 times the risk. Total since 10 Dec: 11 trades, 5 wins, +16.9 times the risk before costs. Too few to prove anything.

## 27 Dec

**Found: grow after one year.** One account, same own cash, same first payout, same year 1. From year 2 a failed account is replaced by a bigger one, paid only from payouts. FundingPips goes from about $5,200 / $5,700 to $10,500 / $10,800 a year on average. Passed at seven of eleven firms, also with a weaker edge and with bigger payouts cut by 30%. It was my third try at this idea; the first two grew too early and made year 1 lower.

**The bot runs on your PC.** START installed MT5, logged in to the real FundingPips trial and started the bot. The last spread before the weekend was 2.6 points (4 or less is needed; the open on Monday is the real check).

**The four accounts with a warning, checked again.** Venus is no longer counted (no company number, almost no reviews). Finotive and WSFunded are real firms that pay many people, but payout cuts and refusals are real too, so the risk stays written next to them. Jx decided to count both as passed: nine accounts, $241,654 a year if every payout is paid in full ($129,713 without them). One risk in our own WSFunded files found and fixed.

**AIFO and CMC checked.** CMC: Malaysia is only a small risk now (refund rules cover it). Jx decided to count CMC as passed: ten accounts instead of nine. AIFO: its commission is on none of its pages; a two-minute trade on its free trial from the phone would show it.

**The CMC bot is built.** Same trade on CMC's own platform. Replayed on all 762 weekdays of 2024-26 with 0 differences from the backtest, plus 27 tests of things going wrong and a trade on a real Windows PC. One check on a real CMC login is left. CMC's figures also went up, because its fee comes back when you pass: $10K $2,924 / $3,132 a year instead of $2,486 / $2,784, and less own cash. Ten accounts: $277,213 a year.

**A shorter free trial.** New check: CHECK reads FundingPips' own past prices (about 45 mornings) and replays the bot on them. If spread, price jumps and direction pass, 3 clean live trades are enough instead of 5 to 10. Tested on a real MT5 with invented prices; the real result needs your PC.

**FundingPips' Christmas gifts:** all six checked. 22% off and 90% on the first payout help your own plan ($17 cheaper, about $40-50 more). LABS 003 pays sooner but only 42% of the time instead of 68%, so it failed.

**Less money needed: $128 instead of $145** for the same two tries (discount on the first, reset within 7 days for the second). WSFunded at half price was cheaper but gave a lower chance and about 45% less profit.

**The bot looks after itself (v1.38).** Payouts, resets and new accounts are noticed every evening and the settings change without you. It also tells you what to do next, on the desktop and on your phone if you switch that on.

**Checked: 2013-15.** The present plan made about $2,950 a year on Nasdaq prices of 2013-15, against $5,050 / $5,740 later. My old note "almost nothing" was out of date and is corrected.

**FundingPips' two-phase accounts:** tested as a cheaper replacement with a 95% split. 10% to 38% less profit, dropped.

**Best possible rules after the first payout:** 3% more profit at best, too little to change the bot.

**The same calculation at the ten other $10K accounts:** none beats today's settings on every check. Closest: Blueberry Flex and BrightFunded (much less cash, but later or less profit in some cases). My first run left out the $15 transfer cost, part of Audacity's 50% rule and the three profitable days at two firms; I fixed that and ran nine accounts again.

**Mistake found and fixed:** three of my "best possible" calculations (faster payout, fewer fees, the $111 account) let some simulated accounts stop trading by a rounding fault, and forgot that the bot closes a challenge at the pass level. All were run again. Every one still fails; some figures on the failed page changed. The bot, its files and the plan's figures were not affected.

## What is in your $10K plan now

| Improvement | Found | Effect in the backtest | Status |
|---|---|---|---|
| Bot closes the challenge the moment it hits the target | 23 Dec | +9% to +49% per account | In the bot |
| Bot stops trading when a payout is secured, until it is paid | 24 Dec | Safer first year in 2024-26, no gain in 2016-23 | In the bot and files |
| Buying the $10K version with the 2% limit ($77) | 24 Dec | Cheaper retries | Check at checkout |
| Bigger funded size after the first payout (file 3) | 24 Dec | +18% / +35% a year | Ready |
| 1.4% risk once $308 ahead (file 4) | 25 Dec | +68% / +67% a year | Ready (strike rule is On Demand only) |
| Payouts buy up to three more $10K, each time you are $693 ahead | 25 Dec | +211% / +217% a year | Optional: this is more accounts |
| A second $10K account, bought from payouts, in the best order | 26 Dec | FundingPips +52% / +56% a year against one account, same own cash and first payout. FundingPips first at seven other firms: more profit, sooner and cheaper | Optional: two accounts; in bot v1.37 |
| Re-buy the 3% daily-limit $10K ($111) once $616 ahead | 25 Dec | +27% / +22% a year, one account | Ready, two new files |
| Reset button after a failure: 12% or 7% cheaper | 25 Dec | Bad-case own cash about $40 to $85 lower | Use it |
| Missing firm rules added, bot waits out news minutes, challenge 1.7%, pause at 3% | 25 Dec | First payout 25 to 31 days sooner, +1% / +12% a year | In the bot and files |
| Bigger sizes on the 3% version, used once $616 ahead | 25 Dec | +14% a year, same own cash and days | In the files |
| Skip messy mornings on the funded account, a bit more size on clean ones | 25 Dec | +27% / +18% a year, 5 to 8 days faster, bad-case cash not higher | In bot v1.32 and the files |
| The same rule at Finotive, Blueberry Prime, CMC, Audacity, FXIFY $10K and FundingPips $100K, only after the first payout | 25 Dec | +8% to +66% a year, first payout on the same day | In bot v1.33 and the files |
| FundingPips: first trade on the day the account opens, payout request on days without a trade, reset price counted | 25 Dec | +3% / +7% a year, 1 to 4 days faster, typical own cash $154 to $145 | Do it by hand, see bot setup v1.34 |
| FTMO, AIFO, CMC $10K: challenge size by balance and clean mornings | 25 Dec | Average own cash 13% to 25% lower, +8% to +16% a year, 2 to 15 days faster | FTMO in bot v1.35 and the files |
| Finotive, FTMO, FXIFY $10K: same trade-size rule and tuning depth as FundingPips | 25 Dec | Finotive +13% to +19%, FTMO +14% to +25%, FXIFY +49% to +70% a year; own cash the same or lower | In the files |
| Audacity $10K: bigger size cap, second try | 25 Dec | +54% to +82% a year, 24 to 55 days faster, own cash not higher | In the files (26 Dec) |
| Audacity and Blueberry Prime $10K: full re-tune like FundingPips | 25 Dec | Audacity +15% to +25% a year with 21% to 39% less average own cash; Blueberry Prime +0.4% to +3% with 4% to 12% less | In the files |
| Blueberry Prime: pay the phase 2 reset | 25 Dec | +1% to +4% a year, 2 to 5 days faster, less own cash | Use it if phase 2 fails |
| PC wakes itself, trades and goes back to sleep | 24 Dec | You don't have to be awake | Test it on your PC |

Two figures mean 2016-23 / 2024-26. All gains except the eight rows above the last one were measured before the missing rules were added.

---

## 26 December

**Verified at the firms:** Audacity's lot size is $10 a point and its real spread is 2.2 points at the bot's entry (38 days), so the backtest's costs hold there. With its commission it makes $3,656 / $4,157 a year at $10K; bot files are ready. FundingPips' measured spread was 1.6 to 3.05 points, FTMO's 1.55. FundingPips' free trial lasts 14 days and offers 2 Step Standard, not the 1 Step plan.

**Faster first payout:** the trial stays at 5 to 10 trades (Jx: no early buying), so only the time from buying to payout counts. Tested and dropped: letting the winning challenge trade run on to the pass level, replacing a losing challenge early, accounts with no challenge at Finotive and Blueberry, and the calculated best trade size and target for every balance (8 to 9 days sooner, but a $94 first payout and 3% to 5% less profit). The $111 account with a 3% daily limit can pay a first $68 about 10 to 13 days sooner, but covers its fees later: kept as a choice, not adopted.

**Less capital:** a calculated challenge rule with fewer failures saves cash but pays later, so it was dropped. Added a table with the chance of a payout for each budget, and the first-purchase discount codes.

**Budget set at $154:** new settings file with 1.4% challenge trades. The chance of a payout before the money is gone rises from 50% / 61% to 59% / 73%.

**Is that the best use of $154?** 15 other size pairs at FundingPips and the 10 other CFD firms: none better on both chance and money.

**Why $154 shows less profit:** it is the stop after two tries, not the 1.4% file. Table on the dashboard.

**A deeper search for a better trade:** a second trade at any hour (9,192 versions), holding challenge winners overnight, and a morning score learned from four markets. All failed, so nothing in the bot changed.

**One-click setup, no menu:** START installs MT5 and the bot, works out the settings by itself, wakes the PC, restarts the bot if it is gone and makes the report. Its Windows test found that a comma in some settings names broke the bot's log; fixed in all files.

**How to tell a good start from a bad one:** measured from 3,200 simulated histories, by how many FundingPips accounts fail before the first payout. Table on the dashboard.

**What if the edge is gone?** FundingPips $10K still made $2,829 / $1,897 a year with no edge and $1,716 / $981 with a losing one, against $5,221 / $5,778 as planned. New suggested stop rule: no payout after $539 of fees means stop. 

**Do outside tests agree?** Yes. A public test of a similar strategy found +0.131 before costs and +0.002 after; our code gives +0.142 and +0.001. Our bot stays positive at those costs since 2021, but not in 2015-20.
- **One account, FundingPips first and AIFO later:** when the account fails and payouts are far enough ahead of fees, buy a bigger AIFO account instead of another $10K. Average a year $5,101 / $5,861 becomes $23,163 / $25,849, same first payout day. Missed my strict rule in one of four checks, and AIFO's commission is still unknown.
- **Adding to a winning trade:** tested for one account at all 11 firms. Failed: more own cash or no gain.
- **One account that grows from its own payouts:** when the $10K fails and payouts have built up, buy the $25K, $50K or $100K instead. FundingPips: average $5,236 / $5,658 a year becomes $10,483 / $10,162, same first payout and own cash. The first year is 6% to 12% lower, so it fails my strict rule and is optional. Only FTMO passed.
- **Buy FundingPips first, whichever other firm you want.** Seven of the ten other $10K accounts get more profit, a payout 15 to 138 days sooner and less own cash. Finotive and CMC pay out 7 to 16 days sooner on their own, FXIFY needs less cash, so those stay first.
- **Both funded accounts may trade on the same evening:** +24% to +32% at FundingPips, +19% to +21% at Finotive, also good at Blueberry Prime, WSFunded and FTMO. It failed at AIFO, Audacity, BrightFunded and Blueberry Flex.
- **Who goes first when both could trade** (higher or lower balance, nearest payout date, challenge first): no clear gain.
- **Bot v1.37** can do all of this: 796 past days in MT5 in both modes, 0 mistakes.
- **Bot v1.36: two accounts can share the evenings.** Needed for the spare, the one improvement that passed at all 11 $10K accounts. 796 past days in MT5 with a simulated second account: 0 mistakes.
- **A better trade?** 14 changes to the stop, exit and entry: none good enough. A second trade a day looked good in 2016-23 (+0.19 to +0.21 stops) but earned +0.05 in the other years, about zero after a small delay. Failed.
- **Slightly smaller trades at all 11 $10K accounts** (6% or 12% smaller): no account gets better. At Audacity it only helps if stops fill badly, and the first payout comes later. Sizes stay.
- **Hidden-cost check at every firm:** two gaps found and fixed. A trade's own cost now counts toward the loss limit (0% to 6% less profit). Accounts without a trade for 30 days are closed (it hit the spare: 1 to 3 accounts a year). With card, tax and transfer costs every $10K account still makes money.
- **Total of the 10 ready $100K accounts:** $299,444 a year after all costs found (was $354,300 on 24 Dec at the full edge).
- **Third check, all trade sizes against all written limits:** 1% limits at Blueberry Flex (5% to 15% less) and FXIFY (under 1% less at $10K) were missing and are now in. All others are inside their limits. $100K accounts corrected: 0% to 2% less.
- **Second cost check:** lot rounding (0% to 5% less), missed evenings (about 10% less per 1 in 10 missed), bad stop fills (5% to 42% less in a very harsh test, Audacity worst). All together 19% to 32% less, still profitable everywhere. Prices used are normal prices, not sales.
- **A FundingPips spare beside every $10K account, retested with both fixes:** all 11 pass when an account that is quiet for 14 days goes first. My earlier results for the spare don't count any more. AIFO paid in crypto: first payout 2 to 4 days sooner.
- **The spare at the other $10K accounts, second try:** nine settings each at nine firms. WSFunded passed the numbers (+11% to +16%), but its rules on coordinated accounts stand in the way. Finotive missed by $8 of own cash. The rest failed.
- **New option found:** a spare FundingPips challenge, paid from payouts, that trades only when the main account sits out. +19% to +29% profit, about 3 more payouts a year, same own cash and first payout day. Tested at 10 firms; FundingPips passed.
- **Transfer costs priced at all 11 $10K accounts:** $10 + 2% per payout lowers the yearly profit by about 2% to 4%. The order of the firms stays the same.
- **New weekly warning:** a check of country lists and payout methods. On the December pages it would have caught both the Topstep and the Lucid change.
- **Weekly rule check:** Topstep closed its 50K account to new traders in Malaysia on 15 December, confirmed on its live page. Lucid no longer pays in crypto; it pays Malaysian bank accounts through WorkMarket for RM24.25 plus 2% to 3%. Nothing else found that changes a figure.
- **Paid upgrades, every firm that publishes a price:** AIFO's 90% split and daily payouts pass if bought only once $632 ahead (+4% to +9%, no extra cash, same first payout). BrightFunded earns more with extras but needs more cash; CMC and Blueberry don't gain.
- **Two of my rules were out of date:** Audacity pays 85% from 10% profit ($4,233 / $4,892 at $10K, was $3,585 / $4,192), and Blueberry payouts now take up to 14 working days (about 2% less, 10 to 15 days later).
- **Finotive with its real size limit:** 15% to 20% more, slightly more cash. Not used because of the payout cuts.

## 25 December
**Mistake found, the biggest so far:** the simulator left out rules on the firms' own pages: days waiting for the funded account, no trading while a payout is processed, and most news deductions. The FundingPips $10K makes about $3,600 a year on the old settings, not $4,850, and the first money takes about 85 to 91 days, not 66 to 79. The account maths itself was right to the cent.

**Worked**
- **New FundingPips $10K settings under all rules:** first money in about 60 days (1 in 10 takes over about 150, was 240), $3,600 / $4,040 a year, same typical own cash.
- **FundingPips $10K, bigger sizes once $616 ahead:** another +14% ($4,080 / $4,600 a year after the correction below), same own cash and days. The first year hardly changes.
- **Same check at the other firms:** new settings at CMC, AIFO, WSFunded and BrightFunded, 9 to 31 days faster and +5% to +33%.
- **Bot v1.31** waits out news minutes. **Dashboard rewritten** as one short page; the old one is [older results](7_OLDER_RESULTS.md).

- **Best find of the day: skip messy mornings on the funded account (bot v1.32).** FundingPips $10K goes from $4,080 / $4,600 to $5,140 / $5,420 a year, first money in 59 / 52 days instead of 63 / 58, same own cash. Found on 2016-23, then confirmed on 2024-26 and on 2010-15, which I had not looked at. It also passed at Venus, WSFunded, BrightFunded, FTMO and AIFO.
- **The same rule at seven more accounts, switched on only after the first payout (bot v1.33):** Finotive 1-Phase and Pro, Blueberry Prime, CMC, Audacity, FXIFY $10K and FundingPips $100K.

- **Less waiting (bot v1.34):** three small things at FundingPips, and Blueberry's phase 2 reset. Tried and not used: trading at the Tokyo, Frankfurt, London and 8:30 openings (all lose), Blueberry's phase 1 reset, AIFO with bigger challenge trades.
- **Small correction:** Venus and BrightFunded restart the payout clock at the first trade after each payout. It changes profit by 2% at most.

- **Less own cash (bot v1.35):** the challenge size depends on the balance and on whether the morning is clean. Tried at all eleven $10K accounts; it works at FTMO, AIFO and CMC. At the other eight, less cash cost days or profit. MetaTrader check: 625 trades, 0 mistakes. A second idea, smaller funded trades below the start until the first payout, failed. A third, safer FundingPips challenges after failed tries, cuts the bad case from $579 to $477 but costs profit and days, so not used. A fourth, bigger funded trades once payouts are far ahead of fees, failed at CMC and FTMO; AIFO missed by $4 of own cash (+18% to +23%) and is used by Jx's decision. AIFO $10K also passes with a commission up to $5 a lot; its files are ready.

- **Same search depth everywhere, last round:** Audacity $10K passes on its second try ($3,585 / $4,192 a year, first money in 134 / 121 days instead of 177 / 155). FundingPips was searched just as deeply and gains only 2.7%, so it stays. Leaving a cushion in the account fails everywhere. BrightFunded and CMC: nothing used.

- **Finotive, CMC and WSFunded checked on their own pages (finished 26 Dec):** CMC's commission found ($25 per $1 million each way): its $10K goes from $2,856 / $3,248 to $2,487 / $2,918. WSFunded's "4 days" are trading days; its opening days (Wednesday, Sunday) are now in the figures, 1% to 2% lower. Finotive's payout cuts to 10% are real and written in its terms, so it isn't the place to start. I had also read Finotive's size limit for $100K as if it were for $10K (12.5 instead of 30 times); the bot stayed under both.

**Third mistake found and fixed the same day:** FundingPips starts the 14 days at the first trade, but my simulator started them even when the bot skipped the first morning. That made the clean-morning figures one day too fast. The bot now makes one 0.01-lot trade on a messy first morning, which brings the figures back. Audacity and Finotive Pro had passed only because of this mistake, so they now use the rule only after the first payout.

**Second, smaller mistake found and fixed:** the profit after a news wait was counted from a slightly too good price. It cost 2% to 4% at FundingPips and WSFunded and 3% to 5% at BrightFunded. It now matches the bot's replay on real prices. All settings were checked again on new random histories and stay.

**Failed:** other ways to pick mornings (S&P, Dow or Russell agree, overnight and pre-market direction, volume), and waiting for a messy morning to turn clean; closing the trade once a small payout is secured (440 versions: 6 to 10 days faster with slow payouts, but about 2% less profit with quick payouts in 2024-26); dropping a badly losing account for a fresh one (-16% to -45% on funded accounts), challenge risk above 1.7%, stepping up sooner (more own cash), On Demand 100% payouts (needs 7 winning days and gives strikes); faster settings at Venus, FTMO, Blueberry Flex and Audacity (each missed one check); nothing better at Finotive, Blueberry Prime and FXIFY.

**Earlier the same day** (figures before the missing rules were added)

- **One $10K, no extra accounts: re-buy the 3% daily-limit version once $616 ahead:** +27% / +22% on top of file 4, same own cash and same days.
- **Strike question answered** from FundingPips' own page.
- **One FundingPips $10K, then up to three more bought by payouts:** +211% / +217% a year, same own cash and same days. Works with the files you have now.
- **FundingPips $10K, 1.4% risk once $308 ahead:** +68% / +67%, same cash and same days. The strike rule turned out to be for On Demand only, so it is allowed.
- **Eight FundingPips $10K instead of one $100K:** +43% / +58% for $616 instead of $666.
- **CMC Direct $100K, bigger challenges once it has paid you:** +81% / +99%, same cash. Not usable until Malaysia, commission and a bot rebuild are settled.

**Checked**
- **Simulator mistake found and fixed:** payouts below FundingPips' $100 minimum were allowed. Profit is unchanged, but the first payout takes about 72 days, not 66. The $10K results were run again and still pass.
- Rebuilt the bot's profit from raw prices with new code: no calculation bug.
- Found one mistake in some 24 December checks (entry one minute early). The share of the edge that survives went from 66% to **57%**, and the pages were corrected.

**Failed or just missed:** the same "trade bigger once ahead" idea at Finotive, FTMO, BrightFunded, Blueberry, WSFunded, AIFO and Audacity; a separate size for phase 2; bigger FundingPips challenges once ahead (-25%).

**Option for later:** once about $3,800 ahead, up to eight FundingPips $10K plus one each at three other firms: +88% / +91%, but the typical first year is $107 to $188 lower.

## 24 December
**Worked**
- **Bigger funded size after the first payout** at FundingPips: $10K +18% / +35%, $25K +13% / +26% (figures after the 25 December correction).
- **Faster first payout:** FTMO $10K about 188 to 130 days, FundingPips $10K about 76 to 53 days (at the full edge).
- **Starting with less:** plans from $350 to $750 where the next account follows your cash. Keep adding FundingPips accounts at a $750 start.
- **Four more firms once you hold $20,000:** about 1.4 to 1.6 times the two-year profit.
- Bot v1.30, and the PC auto-wake.

**Checked:** how much could be luck, how much of the edge survives, and what worse fills would cost.

**Failed:** FundingPips 1 Step Lite, different stops for challenge and funded, trading from a phone, stopping after the first payout only, 502 more plans at new firms.

## 23 December
**Worked**
- **Bot closes the challenge at the target (v1.29):** +22% on average over six accounts.
- **New firms that pass:** FTMO Swing, BrightFunded, Blueberry Prime, Blueberry Flex, FXIFY Pay Later.
- BrightFunded risk raised: +22% there.
- First account now chosen by how much cash you start with.

**Failed:** copies of one account at the same firm, a second trade in gold or crypto, 10:30 entry, 3-day holds, and all other firm types tried (stock, options, crypto and first-loss firms).

## 22 December
**Worked**
- **Venus** and **CMC Direct** pass on paper. Venus still has no proof that it pays.

**Fixed after the second outside audit (bot v1.28):** FunderPro dropped out because of its commission. Hola and WSFunded were put on hold until their rules were clear. The total went down that day, but became more honest.

**Failed:** trading the German, UK and Japanese indices, and most of the 100 or so new firms checked.

## 21 December
**Fixed after the first outside audit (bots v1.26 and v1.27):** seven safety problems, and the 60-second hold was one second short.

**Worked:** AIFO passes on paper, on hold for its commission.

**Corrected down:** Funded Squad fell from $24,500 to $6,400 a year once its official rules went in.

**Failed:** partial profit-taking, a last-half-hour trade, and changing size by market mood.

## 20 December
No new profit test on record.

## 19 December
**Worked:** entering with a limit order raised WSFunded, Finotive Pro and FunderPro. Checks on unseen 2021-23 data on 21 December rejected it, so it was switched off.

**Failed:** sizing by account balance, a second trade a day. Adding size after losses looked good but firms ban it, so it's out.

## 18 December
**Worked**
- Different risk for challenge and funded accounts at Finotive Pro, WSFunded and Hola.
- $50K accounts as the lower-cash option.
- Bot v1.23 and v1.24: half-day holiday bug fixed, stops placed on the right side of the spread.

**Checked:** real US100 prices from 2012 to 2026 behave like the futures data. On real ticks, most accounts keep 71% to 87% of their profit. The daily paper log started.

**Failed:** adding S&P or Dow trades. Hola was demoted because of its $8 commission.

## 17 December
**Worked**
- **The CFD strategy we use now was found:** follow the first minutes after the New York open, one trade a day.
- FundingPips, Finotive and WSFunded came through the first rule checks.
- More risk in the challenge than on the funded account at FundingPips.

**Checked:** about two thirds of the money came from the account rules, one third from the direction of the trade.

**Failed:** one shared setting for every firm, and dozens of other CFD programs.

## 16 December
**Failed, but useful:** Z, W and three new strategies on CFD firms. The futures firm search was finished: of about 300 firms, almost none looked like Lucid. That's why we moved to a new strategy for CFDs.

---

**More detail:** [what failed](4_WHAT_FAILED.md) and the [full technical log](../docs/NOTES_JX.md).
