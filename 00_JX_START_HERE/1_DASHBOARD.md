# DASHBOARD: start here (updated 25 December 2026)

**Status:** nothing trades real money yet. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, bought again if it fails

| | Now | Old settings, same rules | What I told you before |
|---|---|---|---|
| Days from the first purchase to money in hand, typical | **63 / 58** | 85 / 91 | 66 / 79 |
| Slow case (1 in 10 take longer) | **157 / 147** | 238 / 242 | 206 / 225 |
| Profit a year | **$4,080 / $4,600** | $3,570 / $3,600 | $4,860 / $4,810 |
| First year, typical | **$2,540 / $3,030** | $2,410 / $2,250 | $3,540 / $3,470 |
| Own cash, typical | **$154** | $154 | $154 |
| Own cash, bad case (1 in 20) | **$616 / $462** | $647 / $602 | $616 / $539 |
| Down after year 1 | **7.0% / 4.1%** | 9.7% / 10.2% | 7.6% / 7.1% |

If FundingPips is quick (account opens in 2 working days, payouts in 2), it is about 52 days and about $4,660 to $5,220 a year.

**Corrected later on 25 December:** the bot's news wait was priced a little too well. The simulator counted the profit after a news window from a slightly better price than the bot really gets. Fixed, and it now matches the bot's own replay on real prices. Cost: 2% / 3% of the yearly profit. Days and own cash stay the same, and all settings were checked again on 2,400 new random histories per market and stay.

**First payout, in your pocket:** typically **about $250 to $260**. One in ten is under about $110, one in ten over about $550. It covers all fees paid until then in about 7 of 10 cases. It is smaller than the $425 I said before because you now ask as soon as $100 is there. The profit isn't lost: it comes in the next payouts.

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

**Then +14% more profit, same own cash and days (latest):** once you are $616 ahead and re-buy the 3% daily-limit version, that account now risks 2.4% in the challenge (was 2.0%) and funded (was 2.2%), and only pauses at 12% profit (was 3%). Nothing changes before that point, so the first year is only slightly better; the gain comes after it. These trades are bigger, about $240 at the stop, so FundingPips may look harder at them. Go back to the smaller files after any warning.

Both changes passed on 2,400 new random histories per market, at the slow and the quick payout times. The files are ready: [bot setup](2_BOT_SETUP.md).

**Not certain:** FundingPips' 1-Step page doesn't say whether a missed payout date stays open (its other pages do). If not, it is 70 / 65 days and $4,180 / $4,580 a year, and the latest change adds only about 9%. You will know long before you need those files. News days come from a calendar I built, and speeches are an assumption (2% of days).

## All CFD firms at $10K, same rules for everyone

<!-- table 10K -->
| Account | Status | Price | Profit a year | Days to first money, typical | Slow case (1 in 10) | First payout | Own cash, typical | Own cash, bad case (1 in 20) | First year, typical | Down after year 1, % | All fees a year | Profit ÷ fees, % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FundingPips 1-Step Flex $10K | Ready | $77 | **$4,082 / $4,599** | 63 / 58 | 157 / 147 | $261 / $249 | $154 / $154 | $616 / $462 | $2,537 / $3,027 | 7.0 / 4.1 | $1,216 / $1,113 | 336 / 413 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$2,805 / $2,810** | 84 / 85 | 198 / 197 | $544 / $504 | $448 / $448 | $1,525 / $1,344 | $2,349 / $2,160 | 14.0 / 13.8 | $1,316 / $1,201 | 213 / 234 |
| Blueberry Flex 1-Step $10K | Ready | $155 | **$942 / $1,487** | 177 / 155 | 465 / 416 | $285 / $248 | $465 / $310 | $1,323 / $957 | $413 / $919 | 39.0 / 28.5 | $590 / $498 | 160 / 299 |
| BrightFunded Bright $10K | Ready | $96 | **$867 / $1,214** | 105 / 119 | 315 / 318 | $358 / $389 | $672 / $533 | $2,496 / $1,897 | $412 / $652 | 38.6 / 33.8 | $1,164 / $1,012 | 74 / 120 |
| FTMO 2-Step Swing $10K | Ready | $98 | **$767 / $1,058** | 197 / 193 | 595 / 555 | $221 / $259 | $294 / $294 | $1,123 / $882 | $318 / $508 | 37.9 / 36.1 | $398 / $347 | 193 / 305 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$714 / $760** | 126 / 129 | 329 / 331 | $316 / $283 | $168 / $168 | $509 / $486 | $464 / $488 | 26.6 / 26.4 | $332 / $317 | 215 / 240 |
| Finotive 1-Phase $10K | ⚠ payouts cut in some reviews | $110 | **$2,337 / $2,650** | 44 / 42 | 112 / 115 | $292 / $264 | $357 / $330 | $1,568 / $1,239 | $2,037 / $2,264 | 12.0 / 12.1 | $1,780 / $1,540 | 131 / 172 |
| WSFunded Ultra $10K | ⚠ "4 days" rule unclear | $79 | **$1,742 / $1,972** | 98 / 107 | 275 / 280 | $389 / $391 | $316 / $237 | $1,185 / $934 | $1,290 / $1,402 | 19.4 / 16.5 | $747 / $619 | 233 / 319 |
| AIFO 2-Step $10K | Waiting: commission | $79 | **$1,976 / $2,142** | 84 / 84 | 206 / 204 | $279 / $272 | $237 / $237 | $1,041 / $843 | $1,468 / $1,615 | 15.0 / 14.2 | $707 / $589 | 279 / 364 |
| CMC Direct $10K | Waiting: commission, bot rebuild | $149 | **$1,527 / $2,106** | 39 / 43 | 107 / 115 | $200 / $212 | $745 / $596 | $2,763 / $2,365 | $1,347 / $1,689 | 23.6 / 20.6 | $2,967 / $2,509 | 51 / 84 |
| Audacity Ability One $10K | Waiting: lot size | $79 | **$1,089 / $1,560** | 205 / 168 | 589 / 508 | $1,281 / $1,231 | $553 / $474 | $2,143 / $1,746 | $547 / $1,101 | 28.9 / 23.9 | $870 / $819 | 125 / 190 |
<!-- end table 10K -->

- **FundingPips is still the best first account:** most profit, least own cash. Only Finotive and CMC pay faster, and both need more cash.
- Venus and Finotive Pro: no $10K price found. $100K table and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md).
- FundingPips uses four settings files as you get ahead; the others use one or two, so their profit has had less work put into it.

**Tried last and not used:** closing the trade as soon as a small payout is secured. With slow payouts the first money comes 6 to 10 days sooner and the slow case about 30 to 40 days sooner. With quick payouts it earns about 2% less in 2024-26 if the edge is fully intact. My rule was no loss anywhere, so the bot stays as it is.

### What the same check found at the other firms
| Firm | Result |
|---|---|
| **CMC, AIFO, WSFunded, BrightFunded** | New settings passed: 9 to 31 days faster and +5% to +33% profit, no extra cash |
| Venus, FTMO | Better on average too (+4% to +21%, 14 to 33 days faster), but one own-cash check failed, so not used |
| Audacity, Blueberry Flex | Faster, but no more profit, so not used |
| Finotive (both), Blueberry Prime, FXIFY | Nothing better found |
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
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Tests: [`PREREG_CFDRULES2`](../docs/PREREG_CFDRULES2_20261225.md), [`PREREG_CFDRULES3`](../docs/PREREG_CFDRULES3_20261225.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md).
