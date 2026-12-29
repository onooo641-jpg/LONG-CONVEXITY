# DASHBOARD: start here (updated 29 December 2026)

**Status:** nothing trades real money yet. The FundingPips free trial is running. Every number is from a backtest on real prices with 57% of the measured edge, fills 1 point worse, and the slowest payout times the firm states. Two figures mean 2016-23 / 2024-26.

- [Bot setup](2_BOT_SETUP.md) · [All firms](3_ALL_FIRMS_ONE_ACCOUNT.md) · [What failed](4_WHAT_FAILED.md) · [Questions to check](5_QUESTIONS_TO_CHECK.md) · [Daily log](6_DAILY_LOG.md) · [Older results and details](7_OLDER_RESULTS.md)

## Your plan: one FundingPips $10K, $154 at most
Clean mornings only until the first payout. After that, new challenges trade every morning. The PC switches by itself.

| | 2016-23 | 2024-26 |
|---|---|---|
| Chance of a payout before the $154 is gone | **71%** | **88%** |
| If it comes, typical day after buying | 67 (59 if FundingPips is quick) | 63 (57) |
| If it comes, typical amount | $515 ($459) | $460 ($420) |
| Paid by day 45 / 60 / 90 / 120 | 21 / 32 / 50 / 61% | 23 / 43 / 64 / 76% |
| Money after a year, average (years without a payout count as a loss) | **$2,829** | **$3,907** |
| Below zero after a year | 31% | 12% |
| Later years, failed accounts bought again | $4,989 a year | $5,471 a year |

**You need $128 to $145:** $60 for the first try with `XMAS22` (or $77), and $68 only if it fails and you reset within 7 days. If both tries fail, stop.

### What changes later, and when
**The PC does this by itself.** It shows what to do in `BOT STATUS.txt` and, if you switch it on, on your phone ([how](2_BOT_SETUP.md)).

| When | What changes | Who does it |
|---|---|---|
| You buy the account | Challenge settings, 1.4% risk, clean mornings only until your first payout | PC, after you log in to it in MT5 |
| You pass | Do FundingPips' ID check and sign the emailed agreement the same day | You |
| Funded account is open | Funded settings, 1.4% risk, clean mornings only | PC, after you log in to the funded account |
| First payout is booked | 1.1% risk. New challenges trade every morning again | PC |
| Payouts are $308 more than all fees | Back to 1.4% risk | PC |
| Account fails while $616 or more ahead | The $111 account (3% daily limit) | PC tells you; ask Claude before you buy |
| Two tries fail without a payout | Stop, your $154 is used | PC tells you |
| One year after the first purchase, and the account fails | $25K at $2,295 ahead, $50K at $3,177, $100K at $5,994 | PC tells you; ask Claude before you buy |
| December 2027 | New half-day calendar for 2028 | PC tells you; Claude makes it |

Only you can buy, reset, log in and press the payout button. How FundingPips books a payout in MT5 is not confirmed yet: if the money has arrived and `BOT STATUS.txt` still says "before the first payout", double-click START once.

## New on 29 December: all $10K accounts searched again
I tested 15 other $10K programmes of the same firms, other sizes before and after the first payout, a special rule for exactly two tries, and the free account growth some firms give. Same firm, one account, same bot.

| $10K account | Profit a year before | **Now** | First money, typical day | Own cash, typical | What changed |
|---|---|---|---|---|---|
| **CMC** | $2,924 / $3,132 | **$5,637 / $6,009** | 37 / 42, unchanged | about the same | 2.4% instead of 1.25% a trade after the first payout; accounts bought after that are the cheaper Classic ($99) |
| **Audacity** | $3,656 / $4,157 | **$5,167 / $6,088** | 137 / 127 to **78 / 74** | $395 / $316 to **$237 / $237** | Its 2-Step programme instead of Ability One. Same $79 |
| AIFO | $4,470 / $5,117 | **$4,781 / $5,808** | same | same | Free growth counted; later accounts start at the bigger size, as in the bot files |
| FTMO | $2,137 / $2,485 | **$2,305 / $2,873** | same | same | Free growth counted |
| WSFunded | $2,610 / $2,674 | **$2,742 / $2,833** | same | same | Free growth counted; a mistake in the bot file removed |
| Blueberry Prime, Blueberry Flex, BrightFunded | $3,644 / $3,491, $783 / $1,350, $1,980 / $1,962 | $3,685 / $3,605, $807 / $1,423, $1,981 / $2,025 | same | same | Free growth counted |
| Finotive, FXIFY | $3,852 / $4,500, $1,615 / $1,827 | unchanged | same | same | Nothing passed |
| **FundingPips (your plan)** | payout chance 71% / 86% | **71% / 88%** | same | same | Its other programmes are worse. The small rise is a mistake I fixed: news trading is allowed in the challenge |

- **Checked on prices nobody tuned on (Nasdaq 2013-15):** CMC $1,903 to **$3,504** a year, Audacity $2,688 to **$3,378**. Your plan: 66% payout chance with $154 (59% trading every morning).
- **Four mistakes found and fixed in the bot files:** at WSFunded and Audacity the funded bot could have waited forever for a payout, at Finotive the same setting cost up to 5%, and BrightFunded had no $10K files. The files now trade exactly like the backtest at all ten accounts (0 differences in 1,000 histories), and a test keeps it that way. FundingPips' files were right.
- **The CMC bot has the new plan built in:** 0 mistakes on all 2,848 weekdays since 2016, except the market halt of 16 March 2020.
- **Your choice, not passes:** FTMO's Standard type: 26% more, but 2 to 4 days later and up to 6% more own cash. Finotive with bigger trades after the first payout: 11% more, up to 8% more own cash in the bad case. CMC Classic from the start: a third less own cash, first money 8 days later.

### With $154, which account is best? All 11, same money
$154 for each, or $158 where that buys a second try.

| $10K account | Tries it buys | Chance of a payout | Typical day | First payout | Average after a year |
|---|---|---|---|---|---|
| **FundingPips, your plan** | 2 | **71% / 88%** | 67 / 63 | $515 / $460 | **$2,829 / $3,907** |
| AIFO, if it charges no commission | 2 | 56% / 65% | 45 / 51 | $399 / $363 | $2,602 / $3,673 |
| Audacity 2-Step | 2 | 40% / 47% | 45 / 45 | $577 / $668 | $2,102 / $2,921 |
| CMC | 1 | 31% / 36% | 17 / 18 | $260 / $161 | $1,518 / $1,634 |
| WSFunded | 2 | 45% / 55% | 57 / 64 | $428 / $393 | $1,230 / $1,627 |
| Finotive | 1 | 31% / 35% | 24 / 29 | $348 / $312 | $1,047 / $1,390 |
| FXIFY Pay Later | $5 each, $79 at the pass | 60% / 79% | 107 / 106 | $455 / $450 | $846 / $1,299 |
| FTMO | 1 | 32% / 42% | 65 / 77 | $236 / $253 | $732 / $1,212 |
| Blueberry Prime | 1 | 20% / 24% | 56 / 58 | $415 / $447 | $634 / $816 |
| BrightFunded | 1 | 20% / 21% | 44 / 46 | $391 / $385 | $389 / $482 |
| Blueberry Flex | 1 | 26% / 44% | 95 / 106 | $307 / $255 | $213 / $650 |

**FundingPips is first on both the chance and the money.** AIFO comes closest, but its commission isn't confirmed: at $5 a lot it drops to 45% / 52% and $1,366 / $2,168. CMC with $298 (2 tries): 55% / 58% and $2,637 / $2,816.

**CMC and Audacity only win if you can keep buying after failures** (next table).

## All CFD firms at $10K, no limit on tries
<!-- table 10K -->
| Account | Status | Price | Profit a year | Days to first money, typical | Slow case (1 in 10) | First payout | Own cash, typical | Own cash, bad case (1 in 20) | First year, typical | Down after year 1, % | All fees a year | Profit ÷ fees, % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Audacity Ability Challenge 2-Step $10K | Ready | $79 | **$5,167 / $6,088** | 78 / 74 | 205 / 169 | $549 / $644 | $237 / $237 | $1,106 / $869 | $4,128 / $4,865 | 8.6 / 2.6 | $982 / $879 | 526 / 693 |
| FundingPips 1-Step Flex $10K | Ready | $77 | **$4,989 / $5,471** | 86 / 70 | 217 / 168 | $446 / $466 | $145 / $77 | $374 / $226 | $3,417 / $4,114 | 3.9 / 1.1 | $798 / $639 | 625 / 856 |
| Blueberry Prime 2-Step $10K | Ready | $112 | **$3,685 / $3,605** | 91 / 92 | 189 / 205 | $425 / $390 | $336 / $336 | $1,232 / $1,008 | $2,908 / $2,649 | 9.4 / 5.8 | $910 / $636 | 405 / 567 |
| FTMO 2-Step Swing $10K | Ready | $98 | **$2,305 / $2,873** | 113 / 116 | 290 / 266 | $229 / $244 | $196 / $196 | $882 / $588 | $1,550 / $1,952 | 13.8 / 9.6 | $461 / $322 | 500 / 892 |
| BrightFunded Bright $10K | Ready | $96 | **$1,981 / $2,025** | 94 / 93 | 245 / 234 | $343 / $350 | $384 / $384 | $1,748 / $1,384 | $1,421 / $1,505 | 23.2 / 19.2 | $1,005 / $798 | 197 / 254 |
| FXIFY Pay Later $10K | Ready | $5 + $79 at the pass | **$1,615 / $1,827** | 130 / 121 | 312 / 246 | $516 / $421 | $94 / $89 | $380 / $262 | $1,075 / $1,304 | 18.5 / 10.9 | $318 / $281 | 508 / 650 |
| Blueberry Flex 1-Step $10K | Ready | $155 | **$807 / $1,423** | 186 / 168 | 491 / 429 | $290 / $247 | $474 / $333 | $1,463 / $1,085 | $239 / $705 | 43.6 / 31.9 | $653 / $528 | 124 / 270 |
| CMC Direct, after the first payout Classic $10K | Passed (bot built, check it on a CMC login first) | $149, later $99 | **$5,637 / $6,009** | 37 / 42 | 108 / 105 | $260 / $196 | $447 / $383 | $1,464 / $1,192 | $4,852 / $5,159 | 5.6 / 2.5 | $1,943 / $1,774 | 290 / 339 |
| AIFO 2-Step $10K | ⚠ check the commission first: up to $5 a lot is fine | $79 | **$4,781 / $5,808** | 66 / 64 | 168 / 140 | $355 / $343 | $206 / $158 | $790 / $474 | $3,559 / $4,322 | 6.0 / 2.2 | $1,075 / $878 | 445 / 662 |
| Finotive 1-Phase $10K | Ready (some payouts cut to 10%) | $110 | **$3,852 / $4,500** | 43 / 43 | 115 / 98 | $359 / $333 | $330 / $220 | $1,336 / $880 | $3,523 / $3,881 | 6.6 / 1.9 | $1,760 / $1,442 | 219 / 312 |
| WSFunded Ultra $10K | Ready (some payouts refused) | $79 | **$2,742 / $2,833** | 91 / 94 | 240 / 224 | $409 / $382 | $237 / $237 | $936 / $632 | $2,116 / $2,215 | 10.5 / 9.0 | $586 / $426 | 468 / 665 |
<!-- end table 10K -->

- After card and payout fees, 2.5% to 5% of the profit goes away. FundingPips keeps $4,809 / $5,289, Audacity $4,995 / $5,893, CMC $5,403 / $5,777 ([list](3_ALL_FIRMS_ONE_ACCOUNT.md#after-card-and-payout-fees-29-dec)).
- FundingPips here is your 1.4% plan. The older 1.7% version made $5,294 / $5,783 with more own cash ($203 / $145 typical, $663 / $438 in a bad case).
- **FTMO:** since 17 December some countries have a 3% daily limit. Not known if Malaysia is one. Then it is $2,172 / $2,767.
- **BrightFunded** also pays 15% of your challenge profit after 10% on the funded account, if you ask for it. Not counted: about 9% more.
- **AIFO** still needs its commission checked. Up to $5 a lot is fine.
- **Free growth:** if a firm raises your account, the bot must be told the new size ([how](2_BOT_SETUP.md#if-the-firm-raises-your-account-29-dec)).
- $100K accounts and the four futures firms: [all firms](3_ALL_FIRMS_ONE_ACCOUNT.md). The ten $100K accounts that count make $276,003 / $264,547 a year (2024-26 / 2016-23) after fees, all at once, if every payout is paid in full.

## What if fewer trades win?
Your plan, $154 at most:

| Trades that win | Payout chance | Average after a year |
|---|---|---|
| About 2 in 10 (backtest) | 74% / 88% | $3,041 / $3,835 |
| 17% | 61% / 68% | $1,853 / $1,692 |
| 15% | 45% / 44% | $917 / $590 |
| 12.5% (1 in 8) | 34% / 26% | $273 / $83 |
| 1 in 10 | 21% / 18% | -$38 / -$61 |

In 2,780 trades since 2016, every year had 16% to 22% winners. The last 8 months: 38 of 171, 22%.

## Waiting on you
1. **FundingPips free trial: 3 clean trades.** Trade 1 was Monday 28 December (sold, stopped out, about -$1,400 of trial money; the entry, direction and stop looked right). Trades 2 and 3 are due Tuesday and Wednesday at 10:36pm. Every evening: MT5 open, PC to sleep before 10:12pm, plugged in.
2. **After the third trade** send Claude `FOR_CLAUDE.txt` from the desktop. I check fills, stop, size and closing.
3. **Then buy, Thursday 31 December at the earliest:** 1-Step Flex, $10K, 2% daily limit, Bi-Weekly 80%. Code `XMAS22` (22% off and 90% of the first payout), else `BRIDGE` or a friend's referral. The page must show the lower price before you pay. Download `OpeningDriveBot.zip` again on that day.
4. **CMC (optional, later):** [five steps](2_BOT_SETUP.md#cmc-its-own-bot-27-dec).

Tell me "paid $60", "passed", "failed" or "payout $250" each time. I keep the count and tell you the next step.

## If a firm suddenly changes its rules
Firms tighten countries and payout methods when others commit fraud. We can't prevent that, only keep the loss small:
- **One small account first,** so the money at risk is the fee and any profit not yet paid.
- **Ask for every payout as soon as it is allowed** and don't leave profit in the account.
- **Finish ID checks early,** and use only your own ID, bank account and device.
- **Check that Malaysia is still accepted right before every purchase,** including a re-buy after a failure.
- **I check the firms' country lists and payout methods weekly.** FundingPips blocks automatic reading, so that one needs your look at checkout.

## What a backtest can't prove
- **Your real fills.** The free trial measures them. On FundingPips' own prices the spread at the entry minute was 1.0 points usually, 4.65 at worst, in 45 mornings; the backtest charges about 3.
- **That FundingPips pays, and doesn't object to the trade size.** The first payout shows that.
- **That the edge continues.** 2024-26 is good but not statistically certain. Without any edge, the account rules alone still leave some profit on paper ([details](7_OLDER_RESULTS.md#what-if-the-edge-is-gone-26-dec)).
- The profit isn't a calculation bug as far as I can test: two separate programs agree on the trades (all 2,804 days) and on the account money.

## Later, once payouts come in
- **After one year:** if the account fails and you are $2,295 or more ahead, buy a bigger one. On paper that doubles the yearly average ([details](7_OLDER_RESULTS.md#one-account-only-grow-after-one-year-27-dec-passed-at-seven-firms)).
- **A second $10K account:** from payouts only ([best order](7_OLDER_RESULTS.md#two-10k-accounts-best-order-26-dec), older figures).

## Details
Every figure and its command: [`FIGURES_LEDGER.md`](../docs/FIGURES_LEDGER.md). Today's test: [`PREREG_SAMEFIRM`](../docs/PREREG_SAMEFIRM_20261229.md). Folder map: [`5_REPO_MAP.md`](5_REPO_MAP.md). Older sections that were here (hidden costs, faster payouts, paid upgrades, firm checks, Christmas gifts): [older results](7_OLDER_RESULTS.md).
