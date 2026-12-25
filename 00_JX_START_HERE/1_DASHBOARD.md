# DASHBOARD: start here (updated 25 December 2026)

**Status:** nothing trades real money yet. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, bought again if it fails

| | Now | Before this change | Old settings, same rules |
|---|---|---|---|
| Profit a year | **$5,140 / $5,420** | $4,080 / $4,600 | $3,570 / $3,600 |
| Days from the first purchase to money in hand, typical | **59 / 52** | 63 / 58 | 85 / 91 |
| Slow case (1 in 10 take longer) | **143 / 119** | 157 / 147 | 238 / 242 |
| First payout, typical | **$440 / $430** | $260 / $250 | $440 / $420 |
| First year, typical | **$3,720 / $4,180** | $2,540 / $3,030 | $2,410 / $2,250 |
| Own cash, typical | **$154** | $154 | $154 |
| Own cash, bad case (1 in 20) | **$545 / $462** | $616 / $462 | $647 / $602 |
| Down after year 1 | **2.5% / 0.6%** | 7.0% / 4.1% | 9.7% / 10.2% |

If FundingPips is quick (account opens in 2 working days, payouts in 2), it is about 46 to 52 days and about $5,800 to $6,000 a year. One first payout in ten is under about $150. It covers all fees paid until then in 8 to 9 of 10 cases.

### The latest improvement: skip messy mornings on the funded account
The bot looks at how the price moved in the first six minutes. If the move covers at least half of the range of those minutes, the morning is "clean". If the price went up and down a lot, it is "messy".

| Average result per trade, in units of the risk | Clean mornings | Messy mornings |
|---|---|---|
| 2016-23, where I found it | +0.39 | +0.01 |
| **2024-26, not looked at before** | **+0.53** | **-0.07** |
| Nasdaq futures 2010-15, not looked at before | +0.32 | -0.09 |

- **Funded account:** trades only clean mornings, about half of them, with a bit more size (1.4%, then 1.1%, then 1.4%). Fewer funded accounts are lost, so fees fall by about a third.
- **Challenge:** still trades every morning, because skipping there is slower.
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

## All CFD firms at $10K, same rules for everyone

<!-- table 10K -->
| Account | Status | Price | Profit a year | Days to first money, typical | Slow case (1 in 10) | First payout | Own cash, typical | Own cash, bad case (1 in 20) | First year, typical | Down after year 1, % | All fees a year | Profit ÷ fees, % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FundingPips 1-Step Flex $10K | Ready | $77 | **$5,135 / $5,423** | 59 / 52 | 143 / 119 | $440 / $425 | $154 / $154 | $545 / $462 | $3,718 / $4,183 | 2.5 / 0.6 | $871 / $688 | 590 / 788 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$2,805 / $2,810** | 84 / 85 | 198 / 197 | $544 / $504 | $448 / $448 | $1,525 / $1,344 | $2,349 / $2,160 | 14.0 / 13.8 | $1,316 / $1,201 | 213 / 234 |
| BrightFunded Bright $10K | Ready | $96 | **$2,014 / $1,989** | 98 / 94 | 256 / 240 | $353 / $357 | $384 / $384 | $1,728 / $1,344 | $1,521 / $1,564 | 23.0 / 18.4 | $970 / $783 | 208 / 254 |
| FTMO 2-Step Swing $10K | Ready | $98 | **$1,520 / $1,783** | 144 / 136 | 402 / 372 | $261 / $254 | $294 / $196 | $1,048 / $853 | $1,064 / $1,283 | 23.8 / 19.5 | $398 / $303 | 382 / 588 |
| Blueberry Flex 1-Step $10K | Ready | $155 | **$942 / $1,487** | 177 / 155 | 465 / 416 | $285 / $248 | $465 / $310 | $1,323 / $957 | $413 / $919 | 39.0 / 28.5 | $590 / $498 | 160 / 299 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$714 / $760** | 126 / 129 | 329 / 331 | $316 / $283 | $168 / $168 | $509 / $486 | $464 / $488 | 26.6 / 26.4 | $332 / $317 | 215 / 240 |
| WSFunded Ultra $10K | ⚠ "4 days" rule unclear | $79 | **$2,668 / $2,757** | 91 / 92 | 232 / 219 | $415 / $416 | $237 / $237 | $948 / $660 | $2,244 / $2,290 | 9.9 / 8.4 | $588 / $428 | 454 / 644 |
| Finotive 1-Phase $10K | ⚠ payouts cut in some reviews | $110 | **$2,337 / $2,650** | 44 / 42 | 112 / 115 | $292 / $264 | $357 / $330 | $1,568 / $1,239 | $2,037 / $2,264 | 12.0 / 12.1 | $1,780 / $1,540 | 131 / 172 |
| AIFO 2-Step $10K | Waiting: commission | $79 | **$3,235 / $3,538** | 78 / 78 | 193 / 165 | $356 / $348 | $237 / $158 | $879 / $632 | $2,573 / $2,983 | 9.2 / 4.2 | $650 / $495 | 498 / 715 |
| Audacity Ability One $10K | Waiting: lot size | $79 | **$1,855 / $2,556** | 190 / 157 | 501 / 401 | $1,538 / $1,418 | $395 / $237 | $1,501 / $1,027 | $1,278 / $2,068 | 21.2 / 14.6 | $593 / $450 | 313 / 568 |
| CMC Direct $10K | Waiting: commission, bot rebuild | $149 | **$1,527 / $2,106** | 39 / 43 | 107 / 115 | $200 / $212 | $745 / $596 | $2,763 / $2,365 | $1,347 / $1,689 | 23.6 / 20.6 | $2,967 / $2,509 | 51 / 84 |
<!-- end table 10K -->

- **FundingPips is still the best first account:** most profit, least own cash. Only Finotive and CMC pay faster, and both need more cash.
- Venus and Finotive Pro: no $10K price found. $100K table and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md).
- FundingPips uses four settings files as you get ahead; the others use one or two, so their profit has had less work put into it.

**Tried last and not used:** closing the trade as soon as a small payout is secured. With slow payouts the first money comes 6 to 10 days sooner and the slow case about 30 to 40 days sooner. With quick payouts it earns about 2% less in 2024-26 if the edge is fully intact. My rule was no loss anywhere, so the bot stays as it is.

### What the same check found at the other firms
| Firm | Result |
|---|---|
| **Venus, WSFunded, BrightFunded, FTMO, AIFO, Audacity, Finotive Pro** | Skipping messy mornings passed too: +13% to +75% at $100K, and up to +133% at $10K, where fees weigh more. Same trades as at FundingPips, so this isn't extra proof |
| Finotive 1-Phase | +7% to +54%, but one day slower in one market, so not used |
| Blueberry (both), FXIFY, CMC | Slower with it, so not used |
| **CMC, AIFO, WSFunded, BrightFunded** (earlier today) | New settings passed: 9 to 31 days faster and +5% to +33% profit, no extra cash |
| Venus, FTMO (earlier today) | Better on average too (+4% to +21%, 14 to 33 days faster), but one own-cash check failed, so not used |
| Audacity, Blueberry Flex (earlier today) | Faster, but no more profit, so not used |
| Finotive (both), Blueberry Prime, FXIFY (earlier today) | Nothing better found with other sizes |
| Finotive, Venus, Blueberry Prime, CMC, Audacity, AIFO | I had charged them a news rule they don't have. That gives back 5% to 20% |
| Lucid, Topstep, Elevate, TTP (futures) | No figure changes. Money comes about 2 working days later than shown |

## Waiting on you
1. **FundingPips free trial on your PC** from Monday 28 December. Send a screenshot of US100 > Specification (contract size 20, volume step 0.01), and the bot's journal after 5 to 10 trades. Run `auto_pc/2_TEST_WAKE.bat` once.
2. **Then one $10K 1-Step Flex, 2% daily limit, $77, Bi-Weekly 80%.** Payout by card or crypto (from $100; bank and Rise need $500). Keep about **$620** ready in total.
3. **CMC (optional):** sign up free, check that Malaysia is accepted, and screenshot the US100 symbol info.

Tell me "paid $77" or "payout $250" each time. I keep the count and tell you which file is next.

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
