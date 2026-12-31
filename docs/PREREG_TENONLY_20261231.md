# PREREG TENONLY (31 Dec 2026): every firm I dropped, judged again as a $10K account

Jx (31 Dec): "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too for the first year think outside eof the box"

## Why this is new
- The firm searches of 17-24 December judged each programme as a **$100K account** (bar: $10,000 a year, cash ratio, payout caps) with the bot of that time (every morning, 1% risk). NEOM ACCESS was dropped only because "largest size $10K".
- Jx buys one $10K account with at most $154. SAMEFIRM (29 Dec) looked again only at the ten passing firms and found the two biggest improvements of that week (Audacity 2-Step, CMC).
- One type was never priced at this size: **$9-10 for a try, the main fee only after passing** (saved comparison pages: NEOM ACCESS $10 + $99, ProPips ProPass $10 + $103.50, Athena Edge and FundedCove FlexPass $10 + $138, Legion Fast Track $9 + $80).
  With $154 that is four to seven tries instead of two.

## Question
Is there a $10K programme that, bought with the same $154, beats plan C in the first year on profit, day of the first payout and own cash, or improves one of the ten other accounts as its second try?

## Data and engine
- Mornings, trade results and draws as in all $10K tests (`scripts.simready`, corrected loss limits, payout cost $10 + 2%, card fee 2.5%); one-year draws `paths_y`, seeds from 2979 on.
- Programmes: (a) every $9-12.5K row in the saved propfirmmap.com pages (prices of 28 Aug to 22 Dec 2026), instant accounts and pay-after-pass included; (b) every programme coded in CFDFIRMS3, CFDFIRMS4 and CFDDEEP, at $10K with the listed $10K price,
  else 15% of its $100K price (at least $40, activation at 17%).

## Decisions and when their inputs are known
| Decision | Input | Known |
|---|---|---|
| Trade or not, side, size | opening move and range 09:30-09:35 New York, past 20 days, account balance | 09:35-09:36 the same morning |
| Challenge won: close at the target | running profit of the open trade | at that moment |
| Next try, activation | the account's own state and the money spent so far | after the trade |
| Payout request | balance, days since the first funded trade | on the day |

## Stage 1: optimistic screen (kill only)
- For a listed programme everything unknown is taken in its favour: no best-day rule, no minimum days, payouts every 14 days, fee back with the first payout, no commission, no news rule, size up to 15 times the account. "Trailing" in the listing = trails the closed balance and stops at the start.
  Coded programmes keep the rules that the general simulator knows (days, best-day share, buffers, on-demand payouts).
- Settings: clean mornings only; challenge risk 0.8 / 1.4 / 2.0%, funded 0.6 / 1.0 / 1.4% before the first payout, 1.0% (1.4% where it was 1.4%) after it, waiting at +3% or not: 18 combinations. 2016-23, slow calendar, seed 2979, 150 histories; the best setting per programme on seed 2980, 300 new histories.
- A programme goes on when its best setting reaches **90% of plan C's** average first-year money on the same histories, or 75% with the typical first payout at least 14 days sooner, or 75% with at most 70% of plan C's own cash. Everything else is closed for good at $10K.

## Desk check of the survivors (official pages only)
Closed if one is clear: own bot banned, Malaysia excluded, no US100 on a platform the bot can use (MT5; a port only if the result is at least 25% better), no longer sold, documented non-payment. Then the 22 rule categories. A silent page = priced as allowed and marked "risk".

## Stage 2: the full test, with the official rules
- Settings chosen on 2016-23 (seeds 2981-2982), judged on fresh seeds 2983-2990, 500 histories each: 2016-23 and 2024-26, slow and quick calendar, winners -10%, no edge. A 30-day limit in the challenge, payout caps, rising splits and best-day levels are added to the simulator where the firm has them.
- Three uses: (A) instead of plan C; (B) as the second try after a failed first FundingPips try, and first with FundingPips second; (C) as the second try of the ten other accounts, whose second try is now FundingPips.
- **PASS** (all in both markets, slow and quick): average and typical first-year money not lower, share of histories paid not lower, typical day of the first payout not later, average own cash not higher, years below zero not more, and at least one of: average +5%, 5 days sooner, own cash -10%.
  With winners -10% the average must still not be lower. A firm whose payouts I cannot confirm from an independent source is reported as such and is not put into Jx's plan.
- A pass is run a second time and gets a rules entry and a settings file before Jx is told to use it.

## Results so far and desk check (31 Dec, written before stage 2)
Stage 1 (`docs/jx_runs/tenonly_s1_20261231.txt`): 311 rule sets, 33 cost more than $154, 278 screened, 14 went on. Plan C on the same histories: $2,771 (typical $2,697), paid 71.7%, day 85, own cash $119.
Same screen again with the rules read on the pages (`tenonly_s1b_20261231.txt`):

| Survivor | Stage 1 | What the pages say | Outcome |
|---|---|---|---|
| FXC Funded One Phase $42 | 130% | bots allowed, MT5, US100, Malaysia not excluded; funded limit 8% / 4% a day; first payout at most 5% of the account | **stage 2** |
| FXC Funded Instant $70 | 184% | loss limit follows the highest equity, 7 qualifying days | closed (84%, more own cash) |
| Venus 1-Step $68 | 173% | no company named, no payout proof (27 Dec) | closed, Jx's decision |
| Master Funders Speed Challenge $10 | 160% | must be passed within 24 hours with five separate +2% trades; Match-Trader only | closed |
| Shark Funded Prime Instant $83 | 148% | open loss at most 1%; Trustpilot 2.4 on 120 reviews | closed |
| Flagship Haul $20 | 147% | own platform (VOID Trader) only; share starts at 50% by a score; paid monthly | closed |
| PropHelix Instant $145 | 124% | TradeLocker only; typical year already a loss, more own cash | closed |
| T4T Capital 1-Step $36 | 121% | loss limit follows the balance (own site): 42% | closed |
| Living Off 4x / Sparrow / TradePath Instant Lite $120-133 | 112-114% | trailing 5%, 3% buffer stays in, best day 20-25%: 17-33% | closed |
| Forge of Traders One Phase $55 | 108% | bots are a hard breach | closed |
| Atlas 2-Step $40-50 | 98% | 5 trading days per payout: 95%, typical year $1,950 against $2,697, first payout later | closed as plan A |
| Hex 2-Step Classic $32 (60% sale) | 91-110% | several refused payouts on record (23 Dec), $80 at list price: 40% | closed |
| NEOM NEO ACCESS $10 + $99 | 87% | best day at most 25% of the profit, 35% from the third payout: 40% | closed |

## Stage 2, FXC Funded One Phase $10K: rules used
Official pages fxcfunded.com, /rules, /legal-documents (saved 22 Dec 2026, terms of 28 Oct 2026); price $42 from propfirmmap.com ($5K = $32 on both).
- Target 10%; 5% a day from the day's starting equity, 10% fixed; funded 4% a day, 8% fixed; 80%; fee not refunded.
- 2 qualifying days (held 10+ minutes with at least 0.25% risk) before the pass and before the first payout. 63% of the bot's clean trades last that long (`scripts.tenonly_facts_20261231`): taken as **3 trading days**.
- First payout on demand, **at most $500 of profit = $400 to Jx, the rest is lost**; then every 14 days, no cap; the account restarts at $10,000 after each payout.
- **A size may never go up after a losing trade.** On the real order of mornings that leaves 95% of the bot's lots (lowest tenth 82%): all risks x 0.95.
- At most 3% risk a trade, stop within 2 minutes, news allowed, at most 40% of equity in one position (read as margin: "risk"). Costs of the US100 there are not published ("risk"): normal cost, and 1 and 2 points more as information.
- Payouts by bank or crypto: $10 + 2% as everywhere.

**Settings:** clean mornings; challenge 1.4 / 1.7 / 2.0 / 2.4%; funded before the first payout 0.6 / 0.8 / 1.0 / 1.4%, after it 1.0 / 1.4%; wait at +3%, at +5% or not: 96. Highest average first year on 2016-23, slow, seeds 2981-2982 (250 histories each), among those whose typical day is not later than plan C's.
**Judged** as written above (seeds 2983-2990, 500 histories each, four cells; winners -10%; no edge as information). Only use A is run: B and C need the same firm to pay, so they are run only if A passes and a payout can be confirmed.
Trust line, reported in any case: how often FXC would have to pay to draw level with plan C.

## Amendment 1 (31 Dec, after stage 2, before any new page was screened): the list was not complete
propfirmmap.com lists 322 firms; the saved pages behind part (a) covered 143 of them (131 still listed). The other 191 were judged earlier only through their own sites, as $100K accounts and with an assumed $10K price, or not at all.
Their pages are read now and every $9-12.5K row goes through **the same stage 1** (same seeds, histories, 18 settings and bar) and the same desk check. Futures firms drop out by themselves (no such rows).
Programmes that the ten accounts, plan C or an earlier $10K test already cover (SAMEFIRM, NEXTFIRM, TENONLY part b) are not judged a second time; a row whose listed rules or price are clearly better than the ones tested is looked at again.
Stage 2 for anything that survives: exactly the FXC procedure (settings on seeds 2991-2992, judged on 2993-3000).

## Results (31 Dec)
**Stage 2, FXC Funded One Phase $10K** (`tenonly_s2_20261231.txt`, second run identical): chosen 2.4% in the challenge, 1.0% before the first payout, 1.4% after it, no wait. Against plan C on the same 4,000 histories a cell:

| | average first year | paid | day of the first payout | own cash | below zero | level with plan C if FXC pays in |
|---|---|---|---|---|---|---|
| 2016-23 slow | 2,826 -> 3,342 (+18%) | 73 -> 84% | 85 -> 46 | 115 -> 81 | 28 -> 19% | 85% of the cases |
| 2016-23 quick | 3,280 -> 3,552 (+8%) | 73 -> 84% | 78 -> 43 | 116 -> 82 | 28 -> 19% | 92% |
| 2024-26 slow | 4,008 -> 4,423 (+10%) | 89 -> 95% | 71 -> 42 | 103 -> 68 | 11 -> 6% | 91% |
| 2024-26 quick | 4,340 -> 4,671 (+8%) | 88 -> 95% | 65 -> 36 | 104 -> 68 | 12 -> 7% | 93% |

Winners -10%: +15 to +36%; no edge: +40 to +80%. The first payout is smaller: typically $295 / $211 against $465 / $447 (`tenonly_first_20261231.txt`). **On paper a pass in every cell.**

**Why it is not adopted:**
1. Rule 13 allows "maximum 40% equity in one position". At 1.0% risk the bot's position is typically 6.8 times the account, at 2.4% 16 times (`tenonly_facts_20261231.txt`). That fits only if the rule means margin and the index has 1:100. At 1:20 (at most 8 times the account) the first year is 2,527 / 3,077 against 2,802 / 4,005 for plan C, at 1:10 1,129 / 1,159 (`tenonly_s2cap_20261231.txt`). FXC does not publish its index leverage.
2. Payouts: a Trustpilot reviewer names @Funded_FXC and says a payout was refused for more than 40% of equity in use, although the firm's moderator had said the rule applies only to the funded phase; on FXC's own profile two more report refused payouts without a reason, one reports a payout within 3 hours. Trustpilot has restricted the profile (propfirmmap: grade D, trust 0 of 100). No independent payout proof found in five searches.
3. Rule 50 (no bigger size after a loss) would need a change in the bot.
By the rule above ("a firm whose payouts I cannot confirm is not put into Jx's plan") and the desk criterion "documented non-payment" it is closed. Uses B and C were not run.

**Amendment 1** (`tenonly_pages_20261231.txt`, `tenonly_s1d_20261231.txt`): 190 pages, 507 accounts at 136 firms; 446 rule sets not screened before, 100 cost more than $154, 346 screened, 58 went on. Desk check of the 58 (page text, saved official pages, notes of 16-24 December); each is closed by at least one of:

| Reason | Programmes |
|---|---|
| Bots banned, or banned once funded | Next Level Instant Flex $20 (also best day 15%, $100 a day), Phoenix, Maven (3), Funded Profit, Instant Funding (2), OneFunded, Alpha Trader, WenCrypto, Fundedbit, FundedTrade, Altura; OneStopProp, Top One Trader Nova, Orion Nova (only in the challenge) |
| Best day at most 10-20% of the profit | SFX, 100X Club, Capital Mint (2), AquaFunded Instant (2), Hantec Instant24, Orion Nova, Tradovault, **WSFunded POWER** ($9.99 + $76: 20% once funded, official FAQ), TX3 |
| No MT5, or the wrong market | PumpkinVine (7), Firewood, Pipster, Oracle and Altura (prediction markets), Humbprop, WeMasterTrade (now cTrader) |
| Refused payouts on record | WeMasterTrade ($11,280 refused), Pipstone (2.0 on 587 reviews; also 1% open-loss limit, 60 seconds), Hex |
| One try only, so own cash above plan C's | Funded Daily $142, Capital Mint $143, Funded Profit $129, PropXP $125, Dolvero $129, OneFunded $139, Goat $138, Blueberry Instant Lite $125, 100X $119, Humbprop $119 |
| Typical year a loss even on the screen's assumptions | Evercrest, Hex (2), OneStopProp, AquaFunded Instant Pro, Tradovault, Oracle |
| Buffer of 5-8% stays in | Hydra (2) |
| Other | FundYourFX (1% profit on ten days in a row), AquaFunded 2-Step and 1-Step (Malaysia: instant accounts only), FundingPips Zero (tested 24-30 December) |

**Verdict: no pass.** 624 different programmes that $154 can buy, at all 321 firms on propfirmmap.com and those read on their own sites. One is better on paper and is not usable. Plan C and the ten other accounts stay as they are; no better second try for the ten either.
Also looked up: cashback sites give 2-5% of a fee (at most about $3 a try, paid later).
