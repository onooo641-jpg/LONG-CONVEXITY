# What failed, and why (updated 2027-01-02)

This page is a short summary. Each idea has its own row in [`CANDIDATES.md`](../docs/CANDIDATES.md), which you can search by
number or name. What works is on [`DASHBOARD.md`](1_DASHBOARD.md).

**Search of 2 January: a faster first payout or less own cash for your plan, without less profit.** None passed, nothing changed. "First year" is money, against today:
- **Second try while the first one still runs:** first payout up to 13 days sooner, but 1 to 13 fewer accounts in 100 get paid, because both accounts lose on the same mornings.
- **Close winners early until the first payout (at +1% to +5%):** up to 10 more accounts in 100 paid and up to 6 days sooner, but 2% to 11% less in the first year. The few big winners pay for everything, and this cuts them off.
- **The same, only in the last week before the payout date:** 1% to 5% less.
- **Close at +3%, then bigger trades after the payout:** 3 to 4 days sooner and 2 to 5 more in 100 paid, but 1% to 2% less in a market like 2024-26.
- **Move the stop into profit until the first payout:** 1 to 4 days sooner and 1 to 4 more in 100 paid, but 1% to 3% less. The ten other $10K accounts: no gain at seven; Audacity, AIFO and WSFunded are paid up to 6 days sooner, but earn 0% to 2% less in a market like 2024-26.
- **192 combinations of these with trade size and waiting:** one came very close ([figures](1_DASHBOARD.md#new-on-2-january-paid-sooner-or-with-less-than-154)). It missed two of my limits by a little, so it isn't used.
- **Enter again after a stop, when the price comes back:** it does come back after 71% of the stops, but the second trade loses 0.07 stops on average.
- **The same trade at the Tokyo open, as a second trade a day:** clean mornings made 0.02 stops a trade. It needs 0.15 to be worth it.

**Second search of 1 January: your first year, all three goals, your plan and the ten others.** One thing passed: [1.55% a trade once you're $308 ahead](1_DASHBOARD.md#new-on-1-january-slightly-bigger-trades-once-youre-308-ahead). The rest failed:
- **A bigger size right after the first payout (1.65%):** 3% to 8% more on average, but 1 to 2 more years in 100 end below zero. Starting at $231 ahead: still slightly too many.
- **The $111 account from $308 ahead instead of $616:** about 2% more, but more years below zero in a market like 2016-23.
- **Bigger trades after the first payout at the ten others:** five already trade as big as their limits allow. Finotive, WSFunded and BrightFunded gain nothing, AIFO gets more years below zero. FTMO with 1.8% came closest (3% to 7% more), but the typical year was a little lower in one of four checks.
- **A second, calmer trade next to the bot:** the Nasdaq overnight after a weak close, gold overnight, 3,168 trades for the mornings the bot skips (four US indices), 6,352 trades of one index against another. None was convincing in 2010-19. Of the 20 best for skipped mornings, 14 lost money afterwards and 6 made nothing.
- **The same risk spread over Nasdaq, S&P, Dow and Russell:** each trade earns less, in every period.

**Search of 1 January: what the bot does while the trade is open.** 13 rules, each used at three points, on your plan and the ten other $10K accounts. None passed, nothing changed:
- **Tighten the stop after 30 minutes:** the best one. On your plan +2 to +3% first-year money in a market like 2016-23, but 6 to 8% less in one like 2024-26, a payout 2 days later and fewer accounts paid. The ten others: 12 versions looked good at first, all failed the second test.
- **Put the stop at the morning's own low or high:** 3% to 42% less money on your plan.
- **Close when the S&P, Dow and Russell all turn against the trade:** 2% to 12% less money on your plan.
- **Start with a wider stop and tighten it after 10 minutes:** 7% to 34% less.

**Fourth search of 31 December: outside the box on everything.** One thing worked, for the time after your first payout: [the $25K step](1_DASHBOARD.md#new-on-31-december-a-choice-once-youve-been-paid). The rest failed:
- **A bigger account than $10K for the same $154:** I read 3,154 accounts at 269 firms, 321 of them cost $154 or less. 11 looked better than your plan at first, but none is with its real rules: own platform with no way in for the bot (Swiss Firmup, PumpkinVine, Flagship), no bots (FuturesElite, Maven), not for Malaysia (Legends), or too hard to get paid (DayTraders $25K: 16% to 22% paid within a year, your plan 72%).
- **WSFunded's PRIME $50K and $100K ($75 and $110):** $689 and $1,128 in the first year, your plan $3,141 on the same histories. The loss limit follows the balance, so a small dip after a win ends the account.
- **Blue Guardian's Nano ($67 and $127) as the next account after a payout:** looked like +164% on average. But its own pages name a best-day limit of 50% and an 80% share, a review site a payout cap of 2%, and several payouts were refused.
- **A $50K instead of the $25K after a payout:** more money in the first year, nothing extra after three years, and a bad typical year if the bot's wins are 10% smaller.
- **A trade at 8:36 New York time after big news at 8:30:** none of 192 versions works. After such news the price swings through both stops.
- **Money back or insurance for a failed challenge, or a firm with a free second try at $10K:** I found nothing usable.
- **A $5 challenge at FXIFY, passed on the side and kept until you need it.** You pay for the funded account only then.
  - As your next account after a payout: the $100K earns +90% / +83% on average, but the typical first year is -27% / +16%. None of 60 versions keeps the typical year of a market like 2016-23, because every payout there needs seven days of at least 0.5% profit.
  - Instead of your second try: 6.5 / 3.9 more accounts in 100 get paid, on average 32 / 17 days sooner. But 3% to 4% less money and $10 more of your own.
- **PumpkinVine's "Micro $50K" for $50:** its own help page counts profit without the leverage. A 10% gain pays about $5.
- **Firms that give the fee back or pay when you pass:** I read 190 firm pages. None is usable: too dear, not for Malaysia, or a rule the bot breaks.
- **Joining the trade late when the PC was late:** on clean mornings a trade joined 15 minutes late keeps 65% / 17% of the result (market like 2016-23 / like 2024-26), half an hour late 48% / 3%. So the bot must be awake at 10:36pm; after 10:39pm it skips the evening.
- **A third try with the last $21 of your $154:** only $2K to $5K accounts cost that little, and most don't allow bots or MT5. It would add less than 1% to the average first year.

**Third search of 31 December: every other firm again, this time as a $10K account.** In December I had judged most firms as $100K accounts. So I read all 321 firms on a comparison site again and ran the 624 different $10K accounts that $154 can buy through your bot. None is usable instead of your plan, or as a better second try for the ten others.
- **FXC Funded, One Phase, $42, beats your plan on paper on all three goals:** first year +18% / +10%, first payout 39 / 29 days sooner, $34 / $35 less own cash.
- **Why I don't use it:** it allows at most 40% of the account in one trade, and the bot's trades are big. If it counts index trades at 1:20 instead of 1:100, it earns 10% / 23% less than your plan. One trader reports a refused payout under exactly this rule, two more report refusals without a reason, and I found no independent proof that it pays.
- **The other 71 that looked good at first** fail on their real rules: bots banned, no MT5, a limit on your best day, a loss limit that follows the balance, or refused payouts.
- **Cashback sites:** at most about $3 a try.

**Outside-the-box search of 31 December: let the payouts earn too.** Payout money above all fees plus $154 would take the same trade in a small account of your own. No extra money from you, first payout on the same day.
- **Plan C, 1.1% risk:** the average first year rises 13% to 21%. But in a market like 2016-23 the typical year gets $12 to $150 worse, and slightly more years end below zero. So it failed my rule. The ten other accounts: the same.
- **With Interactive Brokers' listed costs** only -1% to +5% is left, because the account is too small for its $1 minimum per order.
- **No broker is confirmed** that offers this trade legally to Malaysians at low cost. Without an edge the idea loses money, and it's your real money then, not the firm's.

**Search of 31 December (first year, all three goals, your plan and the ten others):** 30 versions at each of the 11 accounts, none passed.
- **A slightly wider stop** (last night's 60 points as 67, 72 or 77): your plan earns 16% to 32% less in the first year if used everywhere, 4% to 7% less if used only in the challenge.
- **Another target for the same trades** (counted 1 Jan; today 8 times the stop; market like 2016-23 / like 2024-26): at 6 times the average trade earns 28% / 31% less, at 10 times 11% more / 26% less, without a target 9% more / 22% less. None is better in both.
- **A tighter stop only in the challenge** (43 points instead of 60): 5% to 6% more money and about two weeks sooner in a market like 2016-23, but 5% to 7% less in one like 2024-26, and 79 instead of 89 in 100 accounts paid. FXIFY and CMC: the same picture.
- **Bigger trades on the cleanest mornings, or on days with a wide stop:** 1% to 14% less money.

**Fourth search of 30 December (first year, all three goals, your plan and the ten others):**
- **The trade in three parts (10:35, 10:36 and 10:37pm):** same profit per trade with 20% smaller swings. In your plan 76 instead of 71 in 100 accounts got paid, but the first year brought 7% less money and the first payout came 11 days later. A funded account needs the big swings: its losses are capped, and you keep 80% of the gains.
- **Three parts only in the challenge:** about 2.5% more money and one day sooner, but just 1 to 2 in 100 more accounts paid, and slightly more own cash. Too little for three orders a day.
- **Oil or currencies on the messy evenings:** not worth testing. With our small stop, costs would take about 0.15 to 0.3 stops of every trade (oil's spread is my estimate), against 0.05 on the US100. The nine other markets I tested before never earned enough to pay that.

**Third search of 30 December (only the first year, your plan and the ten other $10K accounts):**
- **The mirror (the other side of every trade):** wins 81% of the evenings and still loses, because each loss is 8 times a win. One try passes 0% to 1% of the challenges, and only 6% to 9% if the bot's edge were completely gone. Your bot passes 63% / 77%. Only on messy mornings, where the bot doesn't trade: 9% / 13% pass, but only 1% to 2% get paid within a year. Eight other versions with other stops and targets lost money in 2016-23 too. Having one account take the opposite side of another is banned.
- **FundingPips first, another firm second:** less money and more own cash than FundingPips twice at all ten ($2,071 to $2,676 / $3,057 to $3,595 against $2,877 / $3,748 in the first year).
- **New trade sizes for the first account at the ten others:** no gain worth having at Finotive, FTMO, FXIFY, WSFunded, BrightFunded and both Blueberrys. FXIFY could earn 11% more with bigger funded trades, but 6 in 100 fewer accounts would get paid. CMC and AIFO each trade one goal against another ([dashboard](1_DASHBOARD.md#new-on-30-december-your-first-year)).
- **Holding the challenge trade overnight, and gold, Bitcoin or Ether as a second trade:** looked up again, both already failed earlier in December.
- **Unused extras in the firms' own pages** (points, cashback, free retries): nothing that isn't counted already.

**Second search of 30 December (only the first year, your plan and the ten other $10K accounts):**
- **Second try of your plan at another firm:** no. After the first $77 no other account fits into the rest of your $154. And one try at FundingPips has the best chance of all eleven anyway (48% against 19% to 40%), and the second one costs only $68.
- **Starting with a $5K account at FundingPips,** four versions inside the $154: 14% to 39% less money in the first year. Three $5K tries do raise the chance of a payout, so that is a choice on the [dashboard](1_DASHBOARD.md).
- **Any other pair of firms** (110 pairs): only Blueberry Prime and then Audacity came close, 37% or more extra in the first year, but the first payout can come a week later.
- **Next account at FundingPips with no limit on tries,** when you start at Finotive, FXIFY, AIFO, CMC, Audacity or Blueberry Prime: less money, more own cash or a later payout. With money for just two tries it earns more there too.
- **BrightFunded's free $1K challenge** next to your plan: $13 to $20 in an average first year. Not worth a second MT5 window.
- **Payout sent to a Tradin account for +30% credit:** the credit only comes free at $1 to $3 per traded lot, while a lot costs about $7 in commission, and the money is locked for a week (from broker review sites, not Tradin itself).
- **FundingPips' free accounts** (Instant Account Giveaway): only in rounds, and I found no open one.

**Search of 30 December (your plan and the ten other $10K accounts):**
- **Closing at 4:00pm New York instead of 3:55pm:** no gain. 398 trades since 2010 were still open then; five more minutes gave +0.01 stops each, and less than nothing in 2024-26.
- **Letting a winning challenge trade run past 8 stops:** passed at Blueberry Flex only. At your plan the chance of a payout within a year fell from 88% to 84% in 2024-26. Blueberry Prime, WSFunded, BrightFunded and FTMO changed by 2% or less. At the other five the challenge ends before 8 stops anyway.
- **Moving the stop into profit until the first payout is safe:** the figures I gave here were wrong (errors in my program, found on 2 January). Run again at all eleven accounts, it still fails: see the search of 2 January at the top. In the challenge: worse too.
- **Trading messy mornings when the challenge is nearly passed:** no gain at any account.
- **Growing to a bigger account at Audacity without waiting a year:** 60% more in an average first year, but the typical first year falls from $2,702 to $2,084. So the year's wait stays.
- **Growing at Audacity when you start at Finotive, FTMO, WSFunded, FXIFY or Blueberry Flex:** the average after three years is 4 to 13 times higher, but the typical second or third year was lower in at least one check. A choice there, not a pass.
- **Bigger FundingPips accounts with bigger trades after one year:** 30% to 36% more than before, but worse than before if FundingPips paid only 70% of big payouts. Audacity earns far more anyway.
- **Not tested:** the option dealers' position as a morning filter. I couldn't get the data.

**Third search of 29 December (faster first payout, less own cash, all $10K accounts):**
- **Filling missing trading days at weekends** (a tiny crypto trade counts as a trading day at FTMO, probably also at WSFunded, AIFO, Audacity and CMC): on average 0 to 3.5 days sooner and 1% to 4% more profit, but not better in every check. Nothing against doing it if you're at the PC; it isn't counted.
- **Closing the funded trade early until the first payout:** passed at FTMO only. Elsewhere sooner, but with a smaller first payout and mostly a weaker first year ([table](1_DASHBOARD.md)). CMC and Blueberry Prime missed by very little.
- **Accounts in another currency:** only FTMO charges the same for £10,000. Finotive asks £110 for it, the others sell dollar accounts.

**Second search of 29 December (your plan and the ten other $10K accounts):**
- **Next account at CMC instead of the same firm,** once payouts are $668 ahead. Your plan would make 9% to 21% more a year with the same own cash, but in one of four checks the typical first year was 4% lower. So it's your choice, not a pass. At $401 ahead it also had more losing first years. It passed at WSFunded and FTMO only; the seven others needed a little more own cash or had a weaker first year.
- **Knowing more before the trade:** options prices, last night's high and low, gaps, the calendar and other information the bot never used, 24 rules. None held up.
- **Trading the S&P, Dow or Russell when the Nasdaq morning is messy:** too weak (Dow and S&P lose a little, the Russell gain could be luck).
- **A tiny trade by hand on the day the funded account opens** (it starts the payout clock): at seven other accounts the first money came 1 to 3 days sooner, but the profit was up to 3% lower. It stays in use at FundingPips, where it passed.
- **Free trading competitions:** the best way to play one had a 5% chance of a top-10 place, worth at most $145 a month on paper. Several ban bots.
- **Switching a running account to the stronger version after a payout** (FTMO allows it): FTMO +6% a year but a typical first year 6% lower; Finotive nothing. Buying the next account stronger works, see the [dashboard](1_DASHBOARD.md).
- **WSFunded 8% + 5% and FXIFY 1-Phase Static as later accounts:** no gain without a disadvantage.
- **FTMO's Prime status** (90% share and a free challenge after four good payouts on one account): only 12% to 23% of funded accounts get there, worth $29 to $50 a year. Nice if it comes, not counted.

**Other $10K programmes of the same firms (29 Dec):** 15 programmes, 48 random settings each, then finer steps. Two passed (Audacity 2-Step, CMC Classic after the first payout, see the [dashboard](1_DASHBOARD.md)). Failed:
- FundingPips 2 Step Standard, both versions: worse than your plan on chance and on money.
- AIFO 1-Step, WSFunded 1-Step, WSFunded 6% + 6%, Blueberry 1-Step, Finotive 2-Step, FXIFY 1-Phase and 2-Step Trailing: less money (4% to 75% less).
- FTMO 1-Step (30% more a year), WSFunded 8% + 5% (22% more) and FXIFY 1-Phase Static (27% more): all need more own cash, FTMO's is also slower.
- FTMO's Standard type and Finotive with 20x trades **right after the first payout**: more profit, but up to 6% to 8% more own cash. Bought later, from payouts far enough ahead, both passed the same day (see the [dashboard](1_DASHBOARD.md)).

**Bigger or smaller trades to reach the firms' free growth sooner (29 Dec):** no gain at any of the seven firms. The free growth itself is now counted, with the sizes we already had.

**A special rule for exactly two tries (29 Dec):** the best possible size for every balance was calculated at ten accounts. On fresh histories nothing was better without a cost elsewhere. BrightFunded gained 15% in the first year but lost a little later on.

**FundingPips' two-phase $10K accounts as the replacement once you are ahead (27 Dec):** 2 Step Flex with the 95% or 80% split, 2 Step Standard and 2 Step Pro, 40 settings each. 10% to 38% less profit than the $111 account: the second challenge phase costs too many days.

**Growing after one year at the same firm (27 Dec):** passed at seven firms, but not at FTMO, Audacity's old programme, FXIFY and Blueberry Flex: there only a few lucky histories earn more, the typical one doesn't. With Audacity's 2-Step it passed on 30 Dec, and is now the best place to grow (see the [dashboard](1_DASHBOARD.md)).

**The best possible rules at the ten other $10K accounts (27 Dec):** size, target and skipping calculated for every balance, six versions per account. Eight never beat today's settings without more own cash, more days or less profit. Blueberry Flex and BrightFunded reached the final test and failed it: Blueberry Flex pays 12 days later in 2024-26; BrightFunded loses up to 6% profit when the firm pays quickly. Table on the [dashboard](1_DASHBOARD.md).

**FundingPips $10K, the best possible rules after the first payout (27 Dec):** size, target and skipping calculated for every balance, clean and messy mornings, and days to the next payout. Profit +3% at best with the rule "never bigger after a loss than 1.4%", +5% with no limits. Under the 5% I require, so not used.

**A deeper search for a better trade (26 Dec, evening):**
- A second trade a day, at any hour, day or night: 9,192 versions over 16 years. None was good enough.
- Keeping a winning challenge trade open overnight: it gives back 0.1 to 0.3 of a stop on average, before overnight fees.
- A model that learned good and bad mornings from four index markets: no better than the bot's present "clean morning" rule.
- FundingPips' LABS 003 account ($25K, $78-99): first payout sooner, but a 42% chance of one instead of 68% (27 Dec). LABS 005, Zero and the free Pro account don't fit either ([why](7_OLDER_RESULTS.md#christmas-gifts-27-dec)).
- FundingPips' 1 Step Lite account: no longer sold, and worth far less per dollar of fee than the $77 account.

**FundingPips $10K, letting a challenge winner run on (26 Dec):** after a losing trade, one full win stops just short of the 12% target, so the trade was left open until the pass level. Best version: 2 days sooner and 0.3% more profit, but more losing first years. Challenge risk of 1.75% or 1.8%: 1 to 7 days sooner, but more cash needed and less profit.

**FundingPips $10K, replacing a losing challenge early (26 Dec):** 12 versions. Up to 10 days sooner, but it needs $80 or more extra own cash whenever it saves more than a few days, and profit falls 1% to 4%.

**FundingPips $10K, the best possible size and target for every balance and day (26 Dec):** 15 calculated rules. At best the first payout comes 12 days sooner (typical), but it is about $94 instead of $434, profit falls 3% to 4%, and more own cash is needed. This is the limit for the bot's trade on this account. (Corrected 27 Dec: a rounding fault made some simulated accounts stop trading; it said 8 to 9 days before. Still a fail.)

**The $111 FundingPips $10K (3% daily limit) for a faster first payout (26 Dec):** 32 fixed versions: none sooner, but 4% to 7% more profit with about $60 more own cash. 12 calculated versions (corrected 27 Dec) and one simple one: the fast ones pay 11 to 18 days sooner, but a first payout of $68 to $99, more own cash, and fees covered later.

**Accounts with no challenge (26 Dec):** Finotive Instant and Blueberry Instant Elite, 180 settings. The fast ones pay around day 22 to 36 but lose money; the best earns $983 / $1,791 a year and typically needs $2,000 to $2,836 of own cash. The other firms' instant accounts ban bots or limit one day to 15-20% of the profit.

**Better uses of a $154 budget (26 Dec):** 15 other FundingPips size pairs and the 10 other CFD firms' $10K accounts. None beats the 1.4% file on both the chance of a payout and the money after a year.

**FundingPips $10K, fewer failed challenges for less own cash (26 Dec):** 12 calculated versions with a fixed trade size and the best target for every balance. The versions with 1.4% or 1.55% trades use 17% to 24% less own cash on average, but the first payout comes 11 to 18 days later and profit falls 1% to 3%. At today's 1.7% nothing improves.

**Picking the mornings (25 Dec):** 14 rules were tried. Trading only when the S&P, Dow or Russell agree, when the overnight or pre-market move agrees, or when volume is high makes the account slower and mostly poorer. Waiting until a messy morning turns clean earns about nothing. Only "skip messy mornings on the funded account" worked, and that is now in the bot. At firms where it made the first payout slower, the bot starts it only after the first payout.

**After the clean-morning rule (25 Dec, second round):** a different trade on messy mornings (break of the first 6 or 36 minutes, noon, 15:00, or the S&P instead) earns about nothing. Entering again after a stop-out: nothing. Another stop or target: no better. Bigger trades on very clean mornings: +2%, not worth it. Smaller trades on messy mornings in the challenge: 7 to 13 days slower. 192 combinations of pause, payout size and risk for the FundingPips $10K: at most +2.5%, so the plan is close to its best. Even bigger funded trades at Venus, FTMO and AIFO: more cash needed or no real gain. The rule isn't used at Blueberry Flex (poorer in 2024-26) and FXIFY $200K (more losing first years).

**Ways to be paid sooner (25 Dec):** the same opening trade at 20:00, 02:00, 03:00 and 08:30 New York time loses 0.3 to 1.0 stops a trade. Paying Blueberry's phase 1 reset is worse, because it uses up the only reset. Bigger or smaller phase 2 trades at Blueberry and WSFunded: no version without a downside. AIFO $10K with 1.7% / 1.6% challenge risk: 6 to 14 days faster and +11% to +14%, but it failed the own-cash check in two separate tests. BrightFunded's account with daily payouts loses money because its 6% limit follows the best open profit.

**Ways to need less own cash (25 Dec):** challenge size by balance and clean mornings at FundingPips, Blueberry Prime and Flex, WSFunded, Finotive and FXIFY: skipping messy mornings cuts yearly fees by up to 36%, but then the first payout comes later (up to 41 days) and profit falls. BrightFunded (own cash 18% to 28% lower) and Audacity (12% to 18% lower) failed on new histories: slower in one market.

**Smaller funded trades below the start until the first payout (25 Dec):** tried at all eleven $10K accounts. It saves at most 7% of the own cash, and profit falls. Together with fewer messy challenge mornings Audacity needs 18% to 25% less cash, but pays 15 to 21 days later in 2024-26.

**FundingPips $10K, safer challenges only after failed tries (25 Dec):** from the third try on, the bad-case cash falls from $579 to $477, but profit is 1.5% lower and the slowest histories take 44 days longer.

**Tuning the other $10K firms as widely as FundingPips (25 Dec, about 200 settings each):** Finotive +2% to +3% at best and some versions slower; CMC, FTMO, AIFO, WSFunded, BrightFunded and FXIFY nothing that held up on new histories; Blueberry Flex +22% in 2016-23 but -9% in 2024-26. Audacity and Blueberry Prime passed.

**The same test with the trade-size limit raised (25 Dec):** WSFunded twice (+20% to +30%, but about 1 more losing first year in 100), Audacity (+45% to +65%, but up to 8% more own cash), CMC (+11% to +16%, but more losing first years or a weaker first year), BrightFunded (+18%, but more losing first years), Blueberry Flex (worse in 2024-26), Blueberry Prime and AIFO (little or no gain). Finotive, FTMO and FXIFY passed, and Audacity passed on its second and last try. That replaces the line above for those four.

**Leaving part of the profit in the funded account as a cushion (25 Dec):** 1%, 2%, 3% or 5%, from the first payout or once 4 or 8 fees ahead, at all eleven $10K accounts. FundingPips earns 3% to 16% less. AIFO and CMC looked up to 3% better at first; AIFO was level on new histories, and CMC's first year was worse. Money left in the account is lost when the account fails.

**A deeper search at FundingPips $10K (25 Dec):** 436 settings. The best (1.65% instead of 1.4% once ahead, later requests from 2%) adds 2.2% to 3.3%, under my 3% average bar. Some better-looking ones used the full margin, which FundingPips forbids.

**Second and last try at BrightFunded and CMC (25 Dec):** BrightFunded with smaller trades on messy challenge mornings needs 7% to 13% less own cash and is up to 12 days sooner, but earns 2% less with quick payouts in 2016-23. CMC: nothing better.

**Bigger funded trades only once payouts are far ahead of fees (25 Dec):** FTMO (+5% in 2016-23, -1% in 2024-26) and CMC (+19%, then only +1% to +3%) fail. FundingPips gains 3% to 4%, under the 5% I require. **AIFO** gains 18% to 23% but missed my rule by $4 of own cash in one test; Jx accepted it, so it is used.

**FundingPips $10K, faster first payout (25 Dec):** closing the trade as soon as a small payout (1.3% to 4%) is secured, at 0.8% to 1.7% risk. With slow payouts the first money comes 6 to 10 days sooner with 1% to 3% more profit. With quick payouts in 2024-26 it loses about 2% if the edge is fully intact, or needs more bad-case cash at the bigger sizes. Doing the same for later payouts lowers profit.

**FundingPips $10K (25 Dec):** dropping a badly losing funded account and buying a new one costs 16% to 45% of the profit. Challenge risk above 1.7% is up to 9 days faster but needs $77 to $231 more of your own cash. Later payouts from 3% or an earlier step-up earn more, but own cash goes up a little. On Demand (100% split) needs 7 winning days per payout, no day above 35% of the profit, and gives strikes for losses over 1%.

**Latest (25 Dec), faster first payout under all rules:** Venus and FTMO were 14 to 33 days faster and made more, but typical or bad-case own cash was one fee higher in one market. Audacity was faster but made 1% less in 2024-26. Blueberry Flex was faster with no more profit. Nothing better was found at Finotive (both), Blueberry Prime and FXIFY.

## Strategies

| What | Result | Why |
|---|---|---|
| **W** (Jx's setting of the friend's strategy) | Withdrawn 7 Dec | 40% of W's trades open and close inside one 1-minute bar. Real NQ trades showed the target usually printed before the fill, so W's profit was overstated (FILLBAR). |
| Searches for a better Z or W setting (#865-#875, ZIDEAS, ZIDEAS2) | Fail | About 3,000 settings were tried. The winners collapsed under a 1-minute-late entry or harsher fills. |
| Z before 2021 (#869) | No edge in 2010-15 | Z's edge exists only from 2021 on. The forward log is the guard. |
| Jx's own session ORB streams | Pass only at FundedHero | Fail elsewhere because of consistency, activity or stacking rules (#822-#847). |
| CFD bot extras: trend-day filters (CFDTREND), break-even/trailing exits and other markets (CFDMORE) | Fail | Trend days can't be picked in advance. Cutting trend days short loses the big winners. S&P/Dow were worse than Nasdaq. |
| Safer ways to pick the CFD bot's setting, 24 Dec (CFDSTEADYPICK) | Fail | They keep more of their edge (up to 77% instead of 53%) but earn less per trade than the present setting. |
| The CFD bot's trade placed by hand from a phone, 24 Dec (CFDPHONE) | Fail | 2 minutes late keeps only 46% of the profit in 2016-23. |
| CFD levers, 19 Dec (CFDLEVER): withholding payouts until bigger, risk that follows the account's cushion, more risk after wins, an ORB second trade on the same account, higher challenge risk (except Funded Squad) | Fail | Each either lowered profit on real fills or needed much more cash. The ORB second trade doubled losing days. |
| FundingPips "On Demand 100%" reward cycle instead of Bi-Weekly 80% (CFDADDON, 21 Dec) | Fail | Same profit in 2024-26 (1.01x) but much worse in 2016-20 ($13.6K vs $18.5K) and slower first payouts: its 35% consistency rule blocks payouts after a big target day. Weekly 60% is worse still. |
| **Funded Squad at $24.5K/yr** (CFDADDON Addendum A, 21 Dec) | Corrected to $6.4K | Its official page (read 21 Dec) shows an 80% split (the model had 90%) and a $3,000/day profit cap on funded accounts: our target days make $8,000 at 1% risk, the rest is deducted. Re-priced on its real rules with funded risk 0.375%: $6.4K/yr ($9.5K with the 100% split add-on). Now the weakest CFD firm. |
| Funded Squad add-ons other than the 100% split (weekly rewards, rewards on demand, no-hold alone) | Not worth buying | Weekly/on-demand add almost nothing under the $3K cap; removing the hold helps 2024-26 but loses money in 2016-20. |
| More size after losses ("recover") | **Banned, not used** | It would add 11-29%, but Finotive's terms (§7.26) call "increasing volume after a loss" gambling, FunderPro and WSFunded ban martingale, and FundingPips asks for at most 1% risk per trade idea. |
| Changing size with the account's balance, worked out exactly (23 Dec) | Dead | The best possible rule adds only 2-8% (Venus aside), so there is nothing left to find in sizing. |
| Taking small wins to collect "profitable days" faster at FXIFY and Blueberry (23 Dec) | Fail | It cuts the big winners that make the money. |
| Filling firms up with copies of the same account (23 Dec) | Not used | Triples profit only if firms never stop paying; earns less if each firm stops at $25-50K. |
| FundingPips 1-Step Labs (CFDLABS) | Fail | A 1% daily loss limit that counts open losses doesn't fit a strategy that loses about 80% of its trades. |
| **A spare at the same firm as the main account**, other firms, two tries (26 Dec; tested before I had the 30-day no-trade rule) | Only FundingPips usable | WSFunded passed the numbers but its coordination rule is in the way. Finotive missed by $8 of own cash. The others: weaker first year, more losing first years or no gain. Letting the spare skip messy mornings or trade them smaller did not help: it earned less |
| **An AIFO spare instead of a FundingPips spare** (26 Dec) | Weaker | Earns less than a FundingPips spare at every firm. Beside a FundingPips main account it adds 11% to 14%, but the first year is 5% lower in 2016-23 |
| **A better trade: faster-adapting stop, exit at the day's average price, a different entry, a model that picks days** (26 Dec, 14 versions) | Fail | None is clearly better than the bot's own trade. The two closest skipped the weakest days, but the gain could still be luck |
| **A second trade later in the day** when the morning was messy or the first trade was stopped (26 Dec) | Fail | +0.19 to +0.21 stops a trade in 2016-23, but only +0.05 in 2010-15 and 2024-26, and nothing one minute later. It was luck |
| **One more trade after a win** (30 Dec) | Not worth it | The target is hit early on 8 days in 100. Another trade the same way: +28 stops in 2016-23, -1.5 in 2024-26 |
| **An entry time that adapts** (30 Dec, 19 versions: follow what worked lately, sooner when it's obvious, later when it's quiet, spread out, wait for a better price) | Fail | None is clearly better than 10:36pm on clean mornings (+262 stops in 2016-23). The best made +337, but was worse in 2020-23. Waiting for a better price lost 219 to 368 stops |
| **Two accounts: challenge first, or the account with the higher or lower balance or the nearest payout date first** (26 Dec) | No gain | The present order (funded first, then the older one) is as good. The two accounts trading without looking at each other earn 50% to 70% more, but cost a bit more own cash or lose more first years nearly everywhere; only FXIFY passed |
| **Trades 6% or 12% smaller at the $10K accounts** (26 Dec) | No gain | Less profit, a slower payout, a weaker first year or almost no gain, depending on the firm. At Audacity it adds 14% to 18% only if stops fill badly |
| **Adding to a trade that is already winning** (26 Dec, 10 versions, challenge and funded separately, all $10K accounts) | Fail | Price comes back to the entry too often (44% to 79% of the time), so it costs more tries. Audacity and Blueberry Flex got faster but needed more own cash |
| **Paid upgrades from the first day** (26 Dec) | Need more cash | BrightFunded +17% to +31%, AIFO +5% to +12%, but every failed try costs 30% to 55% more. Blueberry Prime gains nothing. *CMC corrected 29 Dec: it refunds extras when you pass, so they are worth it once $1,203 ahead* |

## Prop firms that are out

| Firm | Why |
|---|---|
| Topstep 50K, for new traders in Malaysia | Since 15 Dec 2026 they can only buy Challenges (Topstep's own eligibility page). Traders already active before that keep full access. |
| TFW Rapid PRO | The EA needs approval, and identical trades across accounts count as copy trading. |
| The Trading Pit (TTP) | Site is blocked in Malaysia. Z there was also over the cash bar. |
| DayTraders | Minimum-activity rule (#847). Z's profit there comes from Z, not the firm's rules (#857). |
| TradeDay | Loses with one account; passes only with 5 accounts. |
| Goat | The weakest CFD firm (about $4.7K/yr per account). Kept only as a filler in the book. |
| FuturesElite, Blue Guardian, Alpha Futures, MyFundedFutures, Tradeify, FundedNext Futures | Don't accept Malaysia. |
| Breakout, Trade The Pool, BrightFunded, E8, Legends, BluSky, Purdia, Phidias, NexGen | No API, ban bots, or Malaysia problems. |
| FFN, Bulenox, Traders Launch, Blueberry, Topstep Static and $3K Challenge, LucidDirect/LucidDaily as a second set | Lose, near zero, or blocked by stacking or account caps. |
| OctoFunded 2-Step (CFD bot) | About $3.9K/yr and loses at double costs; bots may also need its own platform. |
| Funded Trader Markets, Investabl, WeGetFunded, Amadeux, Eightcap, QT Funded, FundedVerse (CFD bot, Dec 2026) | Under $5K/yr, or losing on older data. Investabl Pro: $21K/yr until its 40% best-day challenge rule was modelled, then $1.4K. |
| AIFO 1-Step (CFD bot) | Too little ($1.6K/yr). |
| 26 CFD firms read in round 2 (Dec 2026) | Bots banned or need approval (NYS, FTUK, Clickfunded, Alpine, Bullwaves, PineX, Funded Academy); no MT5 (SFX, FundYourFX, Space, Next Level, Vest, Capital Mint, Forexive, Firewood, Day One, Elevate, Papaya); site unreadable (Top Trader Prime, OspreyFX, Pip Traders, Prop Number One, Trio, RZR, Plutus); too small (Pipstone, WeMasterTrade, FunderBlu). |
| FTMO and other CFD firms **with Z** (#862) | Z doesn't fit CFD rules. *(Different from the CFD opening-drive bot, which passes: see the dashboard.)* |

## Non-prop (about 800 ideas)

The lesson from all of them: open-market edges get competed down to 5-15%/yr. Returns above 100%/yr on small capital
show up only where someone else pays, and those spots are gated (approval, KYC, Malaysia access) or fading.

| Area | Examples | Why it failed |
|---|---|---|
| DeFi yields | Stablecoin rotations, lending loops, Pendle PTs, Merkl, small pools, HLP/Gains vaults | Too low after risk, or doesn't last |
| Hedged crypto carry | Funding gaps across venues, basis, hedged staking | Execution costs eat it |
| Wick and new-listing trades | #389, #529 (look-ahead bug found), #397, #522 | Fading since 2025, with crash losses |
| Event trades | Index additions, Coinbase listings, buybacks, unlocks, SPACs, take-privates, reverse splits | Gone after realistic timing, or too few events |
| TradFi factors | Trend, carry, VIX roll, FX carry, option selling, risk parity | 5-15%/yr |
| Market making / quoting | NF40 Lighter, #820 UniswapX | Lost in live sessions; UniswapX profit relied on one quote source |
| Memecoins | #859 Pump.fun | No edge after fees; faster bots win |
| Subsidised schemes | Trading competitions, launchpads, broker bonuses, CEX launchpools | Tiny prize per person, short refund windows, or not allowed in Malaysia |
| Excluded by rule | Prediction markets (gambling law), rule evasion, geoblock bypass | Not pursued |

More detail on the non-prop ideas:
- [`HANDOFF_NONPROP.md`](../docs/HANDOFF_NONPROP.md)
- [`RADAR_RESULTS_SUMMARY.md`](../docs/RADAR_RESULTS_SUMMARY.md)
- [`NOTES_NONPROP.md`](../docs/NOTES_NONPROP.md)

| Partial profit-taking and an extra last-half-hour trade (21 Dec, from your pasted list) | Both lose at every CFD firm: taking part of the profit early cuts the big trend days the bot lives on; the afternoon trade adds losses and needs more cash. Every version below today's settings in 2024-26. |
| Bigger/smaller size by market mood (21 Dec, your research plan) | Trading 0.5x-1.5x size by volatility, trend or the morning move helped at 2 of 6 firms in the tests, but Finotive treats a trade 2x the size of a losing one as revenge trading (would happen on 15% of trades), and FunderPro's 20% margin cap cuts the big days so it loses there. |
| FunderPro Classic 100K (CFD) | 22 Dec 2026 | Second outside audit: its official help page charges $7 per lot on indices on funded accounts. With that, 4 minimum days per phase and 14-day payouts: $2.6K/yr (worse reading, $7 each side) or $6.7K ($7 round trip), under the $10K bar. Would only come back if its US100 lot is $10/point or more. |
| Hola Prime 1-Step Fly (CFD) | 22 Dec 2026 | Not dropped on proof but not to buy: its own pages block our reader (429). The audit says 1:10 funded leverage, a 50% best-day rule in the challenge and 5 lots per order; with the first two it makes ~$4K/yr. |
| Second daily trade on DAX / FTSE / Nikkei opens (CFD) | 22 Dec 2026 | Same opening-drive rule at each index's own open, 2016-23 (97-100% data coverage): every index loses (−0.26 / −0.36 / −0.33 R a trade at double cost, most years negative). The edge is specific to the US open. |
| Round 3 CFD firms (70 of 71) | 22 Dec 2026 | Read all 71 new firms: no MT5 or site blocked (~45), bots banned or limited (Falcon, Fondeo, Funded Cobra, OneTraders, Legion, FundedTick, ForexFundsFlow), trust (Funded Traders Pro looks fake, Zeno rated F), no US100 (NEOM), too small (iFunds), EverFunded priced and failed (35% best-day payout rule). Only Venus Funded passed. |
| Non-MT5 CFD firms + blocked-site retry | 22 Dec 2026 | Funded Right and Wilson Blanc (cTrader) priced: lose ~$900/yr (indices only 1:10 leverage, floor jumps to start at first payout). Kudo, Volt (best-day rules), Pivex, Core (Match-Trader), Nova, Flagship, Vanquish, Stealth out on rules. 13 sites still blocked/empty. Propanium not yet priced (prices hidden in a configurator). |

## CFD firms we could not read (their sites block automated readers or show nothing)
Not failed on rules: unknown. If Jx pastes a rules page or screenshot, any of these can be priced the same day.
- Round 1: Texaris, Moneta, Equity Edge.
- Round 2: Top Trader Prime, OspreyFX, Pip Traders, Prop Number One, Trio, RZR, Plutus.
- Round 3 (tried twice): Living Off 4x, Traderscale, WeFund Traders, Hyper Funding, Minta Capital, Prestige Funded,
  TrueFund, Funded Guru, Rhodium FX, The Funded Pro, Warbux, Primetime Funding, OnePass Trader, Funding Rock (2nd try).
- Partly read: Hola Prime (own pages return "too many requests"; priced from the outside audit's rules, ~$4K/yr),
  Propanium (100K price and limits only inside its configurator).
| In-house / non-MT5 platform CFD firms | 22 Dec 2026 | PropHelix Odyssey priced: loses. CMC Funded Classic: $8.7K/yr (under the bar). Out unpriced: Zonex (crypto), The Trade Market (futures), PropExOne (prediction markets), Falcon, Funded Mission, Monetro, Forge (bots banned), Core and Pivex (Match-Trader, no API stated), TradeApp, JoinX, LivX, Athena, Siegpath, Nedoxe, Planet4Fun (own platform, no API), Yodoya (brand new, $0 ever paid, 0.09% fee), FundMyTrading and Daycano (40% best-day rule), MyPropCapital (no API stated). |
| Outside AI review of the 26 unreadable firms (Jx, 22 Dec) | 22 Dec 2026 | Priced on its (third-party) rules: Plutus Two-Step ($1K/yr), Plutus Freedom (loses in older years), Minta 2-Step and The Funded Pro (lose in 2024-26). Out on its findings: Traderscale, TrueFund, Rhodium (bots banned), RZR (Malaysia restricted), Funded Guru (indices 1:5), Prestige (no indices), Top Trader Prime (25% best day), Prop Number One (50% best day, payout cap), OspreyFX (closing), WeFund ($700, 6% trailing). |
| Official-page check after the outside review | 22 Dec 2026 | Texaris own rules: indices 1:5, 40% best day: out. Plutus official T&C: EAs allowed, but Two-Step has a best-day rule and Freedom still loses in older years: out. |
| Second outside review (22 Dec) | 22 Dec 2026 | Propanium Two-Step Prime (official rules) loses money at any fee: −$2.8K to −$6K/yr. Moneta 2-Step $3.6K/yr. Equity Edge bans EAs. |
| Third outside review (22 Dec) | 22 Dec 2026 | FundingRock 2-Step: *corrected later the same day: the "−$600, never pays" was a test bug; really ~$19.7K/yr on ticks, but it runs on cTrader/TradeLocker, not MT5: out until a bot port.* Hyper Funding: $24.4K/yr on paper, but its website is paused (HTTP 402) and its rules are unreadable: on hold, not failed. |
| CFD firms round 4 (Jx: "find more", 22 Dec) | 22 Dec 2026 | 33 firms never seen before. Out on their own pages: Cyber Funded (Malaysia banned), Foxx (25% consistency), The Proven Trader (sales closed, 50% consistency), XPIPS (20% consistency), NextGen (30% best day, indices 1:10), Propify (35% consistency); about 25 more are brokers, futures, crypto or non-MT5. Priced and failed: FXC Funded ($8.2K/yr), Lark Beta ($11.9K, too much cash per $), FXIFY Pay Later (only works with a different bot setting; $1.2K/yr with ours). Alpha Forex Capital prices at $39K/yr but has payout-scam warning signs (not recommended). |
| Rescue test: other risk sizes and best-day firms (Jx, 22 Dec) | 22 Dec 2026 | Best-day/consistency firms Foxx, NextGen, Propify, XPIPS all lose or make ~$2K/yr. Risk sizes: 48 of 53 failed programs stay failed at any risk from 0.5% to 2%. Lark Beta passes only at 2%, which its own 1% max-risk rule forbids. Blueberry, Audacity, FundedElite and Hola Prime looked rescued on old rules but fail on their current official rules ($0.8K and $3.4K/yr) or are no longer sold/readable. |
| Rescue round 2 ("try again"): Audacity 2-Step, leverage headroom, FXIFY re-model | 22 Dec 2026 | Two small passes (FXIFY Pay Later $12.4K, Blueberry 1-Step $11.4K: see dashboard). Audacity 2-Step out for now: $5.8K/yr if its index leverage is 1:10 ($14.6K only at 1:20+, unread). |
| Rescue round 3: consistency guard + other-platform firms | 22 Dec 2026 | Guard (stop taking profit at the consistency share) leaves Foxx, NextGen, Propify, XPIPS, The Prop Trade failing; Audacity One only passes if its leverage is 1:20+ (it is 1:100: Audacity One now passes, $15.7K/yr). Paid To Trade $7.8K (bots need written OK), Gemscend $6.3K, ATS $4.9K, Axiqon fail (1:10 leverage). Funded Room, AI Prop, Match-Trader firms out on rules or trust. |
| CFD firms round 5 (19 new firms) | 22 Dec 2026 | No pass. TenTrade Instant $13.2K/yr but needs $7.8K cash; Shark $7.1K at 1:10 leverage; The Prop Trade $7.3K; Now Trade weak and own platform only. Out on rules: EZE and Alpha Trader Firm (bots banned), TenTrade challenge (no EAs in evaluation), Blaze/Clarity/Direct Funded (consistency), Eightcap (rules PDFs unreadable). |
| Blueberry traded by hand | 23 Dec 2026 | Entering 2 minutes after the signal: $3.5K/yr held to the close, $7.0K/yr closed at 12:00 New York (1-minute bars). Entry at +1 and +3 minutes swings between $6.7K and $17.4K, so the good cells are noise. |
| Other types of prop firm: first-loss, stocks, options, crypto (your list) | 23 Dec 2026 | First-loss: your own deposit takes the losses, which removes our advantage. Trade The Pool (stocks): bots banned, tested by hand in the row below. Vanquish (options): only funds people living in the US. HyroTrader: runs on Bybit. Breakout: no bot connection. Velotrade: fees too high. **Propr Max: $3.6K/yr. Crypto Fund Trader: $4-7K/yr.** Both under the $10K bar. Vanta: borderline, see the dashboard |
| Vanta (crypto firm, Nasdaq on Hyperliquid prices) | 23 Dec 2026 | Trading cost measured at the New York open: about 6 points a round trip at $500K, 8 at $1M. The plan only works up to about 4 and 6. One day measured, just before Christmas, but it was already borderline. |
| Stock and first-loss firms, tested properly (you asked) | 23 Dec 2026 | 1,260 setups. **Trade The Pool $100K:** our trade placed by hand makes $5.4K/yr on $2.7K cash; the best other setup $6.4K, but it loses money if costs double. **First-loss with your own $10K:** $3.1K to $6.8K/yr with a 50-80% share, and a bad run can empty the deposit. Neither passes |
| More stock and options firms (second, fuller try) | 23 Dec 2026 | 11 more plans at their own rules, 1,620 setups: Iceberg, FundedRight, Dojo, TradeFundrr, The TradeMakers, Strix Options, OptionsFunding. **None passes.** Best: TradeFundrr stocks, $2.3K/yr on $4.2K cash. All the options plans lose. Option prices were modelled, not real quotes. T3 Global/Integra (deposit-based) wants $50,000 from non-US traders |
| Pay-after-you-pass firms (like FXIFY) | 23 Dec 2026 | **ForRealFunding $200K** ($9.99 to start) showed $29-52K/yr, but its FAQ says the funded loss limit trails at 3% (its blog says a fixed 6%): then $3.9K or a loss. With payouts capped at $10K: $6-7K. **FundingRock $200K:** $13K/yr from a single payout, $0.7K if capped, no MT5. Not priced: Alpha Funded, For Traders and Instant Funding (bots banned), AquaFunded (Malaysia), NEOM ($10K max), TrueFund |
| New strategies built for the crypto firms (you asked me to try harder) | 23 Dec 2026 | About 68,000 setups on Nasdaq, S&P, Bitcoin, Ethereum and a gold test, including holding for days. **None passes** at Propr, Crypto Fund Trader or Vanta. Best: Ethereum at Propr, $48K/yr, but it needs $37K cash and about 88 accounts a year. The same search does find Finotive and Venus, so it works. The reason is the rules: these firms want 9-12% profit but close you at a 3-6% loss |
| Enter at 10:30 instead of 9:35, or hold up to 3 days, at our passing CFD firms | 23 Dec 2026 | 10:30 earned more in 2024-26 at 4 of 5 firms, but less in both earlier periods at all 5. Holding for days was mostly worse. The bot stays as it is |
| Six firms earlier lists had missed ("go on dont stop") | 23 Dec 2026 | **UZO** (payouts capped at $1.5-4K: under $2K/yr), **Carrot** ($2.3K/yr), **Eleonex** ($9-14K/yr, loses in old years with slightly higher costs, bot needs approval), **Institutional Funding** ($8K/yr, or $18-23K only with 1:30 index leverage; fails with slightly higher costs), **First Fund Club** ($6-13K/yr). The sixth, **Hex Funded**, passes on numbers but has refused-payout reviews: see 5_QUESTIONS_TO_CHECK, part C |
| Other firm types, third try: crypto-perpetual firms and "we allocate capital to you" programmes | 23 Dec 2026 | **Velotrade** (Ethereum strategy): $10-13K/yr but needs $10-14K cash, and random trades do nearly as well. **DojiFunded, TradoVault:** no setup passes on Nasdaq, S&P, Bitcoin or Ethereum. **Darwinex Zero:** about EUR 1K/yr. **Axi Select:** Axi is on the Malaysian regulator's alert list |
| "Keep on finding all types" round | 23 Dec 2026 | **E8 crypto/perpetual accounts:** looked good ($14-20K/yr) until its exact payout rules went in; then none of 20 setups passes. **HyroTrader:** $3K/yr at best. **MyFundedCapital:** a bot can't connect. **Thaurus Guru, Maven, Sure Leverage Pay Later, FTUK Flex:** bots banned. **PropW:** low leverage and a report of a frozen Malaysian account. **BrightFunded free $1K:** too small. **Synthetic-index firms (Deriv):** the prices are random numbers, so no strategy can have an edge |
| Crypto and perpetual firms, second deeper try | 23 Dec 2026 | You were right that the first try skipped steps the CFD tests had. Redone with 1,260 trading rules on ten coins plus Nasdaq, re-chosen every year, with daily profit caps and separate risk before and after passing, on 14 account types (E8, Velotrade, Propr, Crypto Fund Trader, HyroTrader, DojiFunded). None passes. **Closest: Velotrade 2-Step $100K, $18.4K/yr but on $12.3K cash, and all the profit came from 2025; 2024 and 2026 lose** |
| Finotive Futures "Flex" 50K | 23 Dec 2026 | Loses $20.1K/yr in 2024-26 with 5 accounts at the $240 price; at the $72 holiday price $4.2K/yr, but its commission alone decides it |
| Fixed small sizes at Finotive Pro, to keep its salary | 23 Dec 2026 | About 19% less than the current setting on 200 histories. The current setting already keeps most of the salary |
| New risk sizes at the six ready CFD firms | 23 Dec 2026 | None clearly better on 200 shuffled histories. Doubling Venus's size would earn more but needs more cash, so not changed |
| Firms with a loss limit as big as the target | 23 Dec 2026 | Dolvero and Forex Funds Flow fail when spreads widen. Bots banned, or only allowed before you are funded: Alpha Trader Firm, Orion Nova, Top One Trader, Funding Your Trades. AquaFunded: Malaysians get instant accounts only. FunderBlu: cuts your share after a 1% floating loss. TradePath: 6% limit |
| A second trade in the same direction after the first is stopped out | 23 Dec 2026 | Makes nothing in 2016-23 (between −0.06 and +0.03 R a trade after costs). It only looked good in 2024-26 |
| The CFD opening bot at futures firms (Lucid, Topstep, Elevate X, TTP, DayTraders) | 23 Dec 2026 | On shuffled histories no better than Z at Lucid ($6.1K vs $5.9K/yr, one account). Topstep comes closest ($4-6K on real ticks) but needs $4-5K cash. The first run's $50K/yr at Lucid was luck |
| The5ers High Stakes $100K | 23 Dec 2026 | $25K/yr on paper, but its rules ban "repeated concentration of risk in one instrument". Our bot trades US100 every day |
| City Traders Imperium 2-Step $100K | 23 Dec 2026 | $11K/yr, $9K with spreads 1 point worse: only 1:10 on indices and one payout a month |
| FundedElite, Amadeux | 23 Dec 2026 | FundedElite: automatic bots not allowed. Amadeux: rules not readable, thin reviews |
| A second daily trade on gold, Bitcoin or Ethereum | 23 Dec 2026 | Gold loses in all 144 versions (token prices as a stand-in). Bitcoin and Ethereum only looked good before 2024 |
| Closing futures trades early in the challenge (Z and W) | 23 Dec 2026 | No help at Lucid, Topstep or DayTraders. At Elevate X and TTP it adds about $1K a year with Z at exactly $1,200, but falls apart at $1,000, so not trusted |
| Bigger size at FTMO (1% instead of 0.75%) | 23 Dec 2026 | Only +8%, and more failed challenges, which is what FTMO watches for |
| My Flash Funding / SwayFunded | 23 Dec 2026 | Passes on numbers ($25K/yr), but the firm was bought by SwayFunded: loss limits that trail, crypto-only payouts, mixed reviews |
| PropLynq | 23 Dec 2026 | Good rules on paper (bots allowed, 10% fixed loss limit) but only one or two reviews. Look again in 6 months |
| OANDA Prop Trader, Lux Trading Firm, Nordic Funder | 23 Dec 2026 | OANDA's closed in March 2026. The other two allow only a 6% loss and their bot rules are unclear |
| Different stop and target only during the challenge | 23 Dec 2026 | Better in 2016-23 (+5%), worse in 2024-26 (-3%), so it is noise |
| FTMO Instant $100K (no challenge, EUR 2,999) | 23 Dec 2026 | $6.5K/yr on $13.4K cash, loses in the older market |
| FTMO 1-Step $100K | 23 Dec 2026 | Passes ($17.1K/yr) but needs twice the cash of FTMO Swing for less profit |
| Eightcap Challenges Two Phase $100K ($599) | 23 Dec 2026 | Bots allowed, regulated broker, but one day may be at most half of the target and of each payout: $0.8-2.7K/yr |
| NYS Markets, OneFunded, FundedX, FunderBlu, Upscale, Hash Hedge, Propanium Boost, The Funded Room (92-firm list) | 23 Dec 2026 | NYS: payout complaints. OneFunded and FunderBlu: no automatic bots. Upscale, Hash Hedge: crypto. Propanium: 3% daily profit cap. Funded Room: no MT5. FundedX: 1% risk cap, loss limit type not published |
| Tradeify FX, SpiceProp, Funding Traders | 23 Dec 2026 | Tradeify FX: Malaysia is on its newest restricted list. SpiceProp: delays payouts at its own judgement, pays only in crypto. Funding Traders: no automatic trading bots |
| Spreading a small start over many cheap accounts | 23 Dec 2026 | With $1,500 it loses more than half the money in 55-80% of histories; one account at a time 27%. Every account takes the same trade, so they fail together |
| WSFunded Instant, Velaris Instant, Instant Funding Evolve, Alpha Direct | 24 Dec 2026 | WSFunded and Alpha ban bots on these accounts. Velaris: the fee is bigger than the loss you may make, no regulator. Evolve: best day at most 40%, bots restricted |
| Swapping to another account type at a firm already cleared | 24 Dec 2026 | WSFunded Stellar, Rapid and Power; FundingPips 2-Step Standard and Flex; Finotive 2-Step and 2-Step Pro; FXIFY Two Phase; Blueberry Instant Elite. None is at least 10% better: the closest are 0.96x to 1.01x of what you have, the rest far less or a loss |
| Bigger position limit at FXIFY and FTMO | 24 Dec 2026 | Earns more, but needs over 1.5 times the cash, and both ban "too much leverage" without giving a number |
| A different buying order after the first payout, or full sizes sooner | 24 Dec 2026 | 19 other plans. All other orders lose the start more often. Full sizes from $5,000 cash instead of $10,000: only 7% more in the first year |
| Bigger or smaller risk on the first account | 24 Dec 2026 | 11 settings. The best one in 2016-23 made 7% more in 2024-26 and was no safer |
| FXIFY's $5 challenge from day one | 24 Dec 2026 | Earns more from a $3,000 start, but loses the start slightly more often. Your choice, see the dashboard |
| BrightFunded paid extras (90% split, weekly payouts, no minimum days, fee refund) | 24 Dec 2026 | Up to 17% more profit, but 12-95% more cash needed |
| Evercrest, TopTier (TX3), Evertrader, Alpha Funded, Lark 1-Step Max, Fintokei StartTrader (CFD) | 24 Dec 2026 | Evercrest: passes on paper, but reports of refused payouts and contradicting rules. TopTier: too many losing histories. Evertrader, Alpha Funded: bots banned. Lark: no MT5. Fintokei: no Malaysia |
| Starting with Lucid, or with Lucid and FundingPips on day one (small start) | 24 Dec 2026 | Loses a $500 or $1,000 start more often. Lucid as the second account is better, see the dashboard |
| Opening two or more new accounts per payout | 24 Dec 2026 | Earns a bit more, but loses the start more often. Keep one new account per payout |
| Free prop-firm trading competitions | 24 Dec 2026 | Those checked ban bots or have no MT5; winners are up 200-300% |
| Buying the next first challenge before the old one is dead (small start) | 24 Dec 2026 | Spends the small pot faster. Loses the start more often in most cases |
| Later accounts trading at 09:45 instead of 09:35 New York | 24 Dec 2026 | Best in 2016-23, but halves the first-year profit in 2024-26 |
| PipFarm Pay with Profits $100K as the first account | 24 Dec 2026 | Cheap to enter, but about 160 days to the first payout. Loses a $1,000 start in 48% of histories instead of 32% |
| Goat Pay Later $100K | 24 Dec 2026 | $9,000-10,200/yr on $5,000 cash. Too little for the cash |
| WSFunded at half price as the first account, starting with $1,500 or more | 24 Dec 2026 | No better: 4-18% less first-year profit in 2024-26 at $1,500 to $5,000. It only helps smaller starts |
| Opening Lucid already when the first challenge passes, with less than $5,000 | 24 Dec 2026 | As good or worse than waiting for the first payout. From $5,000 it helps a little |
| Pausing after profit on every account, every payout cycle | 24 Dec 2026 | Changes profit by only -1% to +6%. It is used only on the first FundingPips account |
| Three FundingPips accounts before any other firm | 24 Dec 2026 | Best on paper, but loses money against the normal plan if FundingPips stops paying at $25,000 |
| Starting below $1,000 with FXIFY ($5), WSFunded or Blueberry Prime instead of FundingPips | 24 Dec 2026 | FundingPips $10K first does better from $350 up. With only $100-200, FXIFY is the only one that works at all, and about half of those starts lose most of the money |
| Betting bigger or smaller depending on how close the challenge is to its target or limit | 23 Dec 2026 | Even perfect sizing gains only 2-8% at most firms |
| Adding the other four firms already from $10,000 cash | 24 Dec 2026 | Profit is a bit higher than waiting for $20,000, but it just missed the risk limit |
| Choosing another size for the first account so a smaller start earns the same as a bigger one | 24 Dec 2026 | 12 rules tested. None matched a bigger start on profit, bad luck and risk at once |
| Taking FundingPips payouts as early and small as possible in the whole plan | 24 Dec 2026 | The first payout comes sooner, but not every profit and risk figure stays as good. Kept as an option for a $10K or $100K first account |
| Speeding up the first payout at FXIFY Pay Later | 24 Dec 2026 | It needs 7 profitable days whatever you do |
| BrightFunded 1-Step Daily (payout any day) | 24 Dec 2026 | Loses money: its loss limit follows your profit up |
| Taking profit early, or pausing, until the first payout | 24 Dec 2026 | 7 to 32 days faster, but always costs some profit in 2024-26 |
| Dropping a small FXIFY account to buy a bigger one | 24 Dec 2026 | You lose more than the bigger account brings in |
| Adding Finotive, Blueberry or WSFunded early in small sizes | 24 Dec 2026 | Fees drain a small budget: typical profit 26 to 34% lower on average |
| FundingPips 2-Step Pro (weekly payouts) | 24 Dec 2026 | Slower and costs more than the 1-Step, because there are two phases |
| 1.4% risk on the funded FundingPips $25K once four fees ahead | 25 Dec 2026 | +49% profit, but the bad-case cash rose by $1 to $4. The $10K version passed |
| 1.4% risk on the funded $10K straight after the first payout, or once $154 ahead | 25 Dec 2026 | Same gain, but the bad-case cash rose by $11 to $52. Waiting until $308 ahead fixed it |
| Bigger funded trades once four fees ahead at Finotive, Blueberry Prime, WSFunded, BrightFunded, FTMO, AIFO, CMC and Audacity | 25 Dec 2026 | More own cash, a worse first year, or a gain under 10%. Venus passed, but has no proof of paying |
| Three $10K instead of one $25K, or four $10K instead of one $50K, at FundingPips | 25 Dec 2026 | Mostly more profit and less cash, but the first payout comes 1 to 5 days later |
| Eight $10K instead of one $100K without the 1.4% file | 25 Dec 2026 | 5 to 12% less profit |
| Buying extra FundingPips $10K accounts with less than $616 left in the pot | 25 Dec 2026 | Three times the profit too, but bad-case cash rose $19 to $110, or slightly more losing first years. $616 passed |
| 2% challenge risk at the FundingPips $10K once ahead | 25 Dec 2026 | 25% less profit: one losing trade hits the 2% daily limit |
| 1.5% to 1.7% funded risk instead of 1.4% on the $77 FundingPips $10K | 25 Dec 2026 | Only +3% to +8%, with a slightly worse bad first year. The 3% daily-limit version does much better |
| Payouts buying $10K accounts at Blueberry Prime, FTMO and Finotive after four FundingPips accounts | 25 Dec 2026 | +12 to 36% later on, but a lower first year. Waiting until $3,800 ahead: +88 / +91% together with FundingPips accounts 5 to 8, first year still $107 to $188 lower. Kept as an option |
| Waiting 8 to 20 fees before trading bigger at Finotive, FTMO, AIFO, CMC, Audacity | 25 Dec 2026 | Finotive +12 to 14% but slightly more own cash; the rest under 10%, a worse first year, or losing in 2024-26 |
| A different size for phase 2 of the challenge | 25 Dec 2026 | BrightFunded +14 to 16% but up to $494 more bad-case cash; no use at the others |
| Bigger challenges and funded trades after payouts at FTMO, BrightFunded, AIFO, Audacity | 25 Dec 2026 | FTMO and AIFO are near misses (see dashboard); BrightFunded and Audacity need more cash. CMC $100K passed |
| Bigger challenge size from day one at CMC and Audacity | 25 Dec 2026 | +45% to +135%, but bad-case cash goes up |

**28 Dec, a trade that wins more often (FundingPips $10K challenge):** 98 versions with wider stops and nearer targets. Up to 51% winning trades and up to 79% payout chance, but 150-250 days to the first payout and about half the money. Not used.

**29 Dec, a 93% payout chance for $154 (FundingPips $10K):** reachable only with smaller trades: half the first payout, or about 8 months of waiting. Not used.
