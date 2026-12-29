# EXTRAS: the dearer or stronger version of an account, bought only from payouts already received ($10K accounts, 29 Dec 2026)

Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too".

## Why
Paid extras and stronger programmes of the same firm were worth more a year in earlier tests, but failed because they were bought too early: own cash, the first year or the first payout got worse.
At AIFO the same extras passed as soon as they were bought only once payouts were well ahead of fees. This test does that at every other firm.
**The first account, and everything until the first payout, stays exactly as today.** So the first payout and the money needed to reach it cannot change.

Two facts behind it (official pages, re-read 29 Dec):
- **CMC gives back paid extras too.** Payout policy: "return 100% of the fee you paid for that challenge, including any add-ons"; refund policy: "Every refund covers the whole Order, including add-ons". My test of 26 December (CFDUPGRADE) assumed they are never refunded, so CMC failed there on a wrong cost.
- FTMO restricts only order execution within 2 minutes of selected news on the *Standard* type once funded. For US100 only the Fed decision and the Fed minutes fall while the trade is open (the rest is at 8:30 New York). The model does not trade on those about 16 days a year.

**Second look, declared:** FTMO Standard, WSFunded 8+5, FXIFY 1-Phase Static and Finotive at 20x were in SAMEFIRM and did not pass there (more own cash, or days). No new settings are searched: only the settings listed there; the one new thing is *when* the second version is bought.

## Rule
At every purchase after the first payout: money ahead = payouts and refunds received - all fees paid, at that moment.
If money ahead >= (1 + c) x the price of the second version, buy the second version, otherwise today's. c = 0, 1, 2, 4, 8.

| Account | Today, unchanged | Second version | Settings of the second version (risk challenge / share on messy mornings / funded, clean only / step) |
|---|---|---|---|
| CMC | Direct $149, after the first payout Classic $99 | Classic with 90% share (+20%), without the 3 trading days (+15%), both (+35%); refunded at the pass | today's |
| FTMO | Swing type | Standard type, same price, up to 20x | 2.4/1/2.4, 2.4/1/1.8, 1.8/1/1.4, 1.8/.5/1.0 step (8, x1.5), 1.4/.5/1.0 step (8, x1.5) |
| Finotive | 1-Phase, 12x | the same at up to 20x | 2.4/1/1.65, 2.4/1/1.4, 2.4/1/1.0 step (8, x1.5) |
| WSFunded | Ultra | 2-Step 8% + 5% ($87), up to 13.3x | 2.4/1/2.4, 2.4/1/1.8, 1.8/1/1.4 |
| FXIFY | Pay Later | 1-Phase Static ($109; price third party, not on the checkout page: risk) | 2.4/1/1.8 step (4, x1.25), 2.4/1/2.4, 2.4/.5/1.4 |
| Blueberry Flex | Flex | Prime ($112) | Prime's settings of today |

Not here: AIFO (its extras are already in the plan), BrightFunded and Blueberry Prime (extras tested with the same five levels on 26 Dec, refund wording there does not name add-ons: no change of facts), Audacity (no extra sold), FundingPips (its $111 version once $616 ahead is this rule already; its 2 Step programmes earn less even without a limit, SAMEFIRM).

FTMO's opening time is corrected to 4 working days in the slow case ("typically takes 1-4 business days"), on both sides.
No trade risks more than 2.4%, steps included. Costs as in the $10K table (COSTLIM=1).

## Known at each decision
Buying: money received and paid by that minute. Trades: as today. Nothing uses a later price or outcome.

## Stages
0. Check: second version = today's version gives today's table exactly (0 differing histories); the same check with another trade size must show differences; one history's purchases printed and compared with the rule.
1. 2016-23, slow, 57% edge, seeds 2341-2343 (600 histories). Per account the arm with the most profit a year among those with nothing worse (`cfdfair.worse`). Gain under 3%: killed.
2. Fresh seeds 2351-2356 (1,200 histories a cell): both periods, slow and quick, 57% edge; full and bad edge slow. **PASS** = nothing worse in any 57% cell, average gain at least 3%, no cell negative, profit not lower at the full and bad edge. One pick per account, no second pick.
3. A pass is run again (identical), then its largest planned trade loss is checked (2.4%).

## FTMO Prime status (a benefit never counted, official page)
"4 reward cycles" on accounts of the same order, each with at least 4% profit before the split, no failed FTMO account in the last 4 months: 90% share and one free FTMO Challenge of the same size.
Counted on 1,200 histories: share of funded accounts that reach it, value a year. It is granted by the firm on request; it goes into the table only if worth 3% or more, else it is a note.

## Results of stages 1 and 2 (29 Dec)
Check: 0 of 160 histories differ at each of six accounts; with 20% smaller trades afterwards 157-160 of 160 differ; purchases added up by hand agree.

| Account | Stage 1 | Stage 2: gain a year (16-23 slow, 24-26 slow, 16-23 quick, 24-26 quick) | Verdict |
|---|---|---|---|
| FTMO: Standard type at 2.4%, from $882 ahead | +73% | **+65%, +40%, +70%, +52%**, nothing worse | **PASS** |
| CMC: both extras, from $668 ahead | +11% | +11%, +13%, +17%, +16% | FAIL: typical own cash $389 -> $407 and $365 -> $374 in 2024-26 |
| Finotive: 20x, from $990 ahead | +13% | +12%, +17%, +14%, +20% | FAIL: losing first years, 1 cell of 4 |
| Blueberry Flex: then Prime, from $1,008 ahead | +100% | +103%, +62%, +107%, +61% | FAIL: typical first year, 2 cells of 4 (its average is higher) |
| WSFunded, FXIFY | nothing without a disadvantage | - | KILLED |

## Amendment 1 (29 Dec, written after stage 2 and before anything below was run)
**a. One last look at the three near-misses, declared as such.** The second version and its settings stay fixed. The three failures are all about the money kept back, and more of it can only make them smaller. So c is doubled: CMC 8, Finotive 16, Blueberry Flex 16.
Fresh seeds 2361-2366, same cells and same PASS rule. No third look: what fails here is written down as a choice at most.

**b. NEXTFIRM again with the corrected cost.** It was killed for plan C at +1.4% with CMC Classic *without* extras as the next account, because the extras were believed lost. New fact, new test:
after the first payout, when an account fails and money ahead >= (1 + c) x $133.65, buy CMC Classic with both extras (settings of today), otherwise the same firm again. One account at a time.
- Stage 1: plan C, 2016-23 slow, seeds 2371-2373, c = 2, 4, 8. Pick the most profit with nothing worse; under +5%: killed.
- Stage 2: that c at all ten accounts other than CMC, fresh seeds 2381-2384 (800 histories a cell), against today's plan (FTMO: with the pass above). PASS per account as in NEXTFIRM: nothing worse and at least +5% in all four 57% cells, profit not lower at the full and bad edge.
CMC keeps its open points (first login of the bot, does it take Malaysians), so a pass is shown as an extra step after the first payout and does not replace the table row of the firm.


## Results of amendment 1 (29 Dec)
**a. Last look: all three PASS**, nothing worse in any of the 24 cells (`docs/jx_runs/extras_s3_20261229.txt`):

| Account | Gain a year (16-23 slow, 24-26 slow, 16-23 quick, 24-26 quick) | At the full edge / bad edge |
|---|---|---|
| CMC: both extras on later Classic accounts, from $1,203 ahead | +11.7%, +13.4%, +14.6%, +16.1% | +12.5/+17.1%, +11.2/+11.3% |
| Finotive: later accounts at up to 20x (2.4% / funded 1.65%, clean only), from $1,870 ahead | +10.6%, +15.5%, +12.0%, +18.0% | +9.7/+13.9%, +6.5/+16.2% |
| Blueberry Flex: then Prime, from $1,904 ahead | +55.6%, +43.1%, +58.7%, +43.8% | +61.6/+46.6%, +62.9/+69.6% |

**b. Next account at CMC Classic with both extras.** Stage 1 (plan C): +12.9% at c = 2, nothing worse, goes on. Stage 2 at c = 2 (from $401 ahead), seeds 2381-2384: **FAIL at all ten accounts**, although every one earns more (`docs/jx_runs/extras_n2_20261229.txt`):
plan C +11.4%, +13.8%, +9.1%, +23.2%, but losing first years 3.5% -> 4.5% and average own cash $158 -> $160 in 2016-23. The others fail the same way (own cash or losing first years up to 1 point worse).

**FTMO Prime:** reached by 12% / 23% of funded accounts, worth $29 / $50 a year (+1.3% / +1.7%): under 3%, so a note, not in the table (`docs/jx_runs/extras_prime_20261229.txt`).

## Amendment 2 (29 Dec, written after amendment 1 and before anything below was run)
**The same one last look for the next-firm rule, by the same step as in amendment 1a:** c doubled to 4 (from $668 ahead: a losing first year then needs five failed CMC accounts in a row instead of three).
All ten accounts other than CMC, fresh seeds 2391-2394 (800 histories a cell), same cells, same PASS rule (nothing worse and at least +5% in all four 57% cells, profit not lower at the full and bad edge). Nothing else changes, no other c, no third look.


## Results of amendment 2 (29 Dec)
Next account at CMC Classic with both extras from $668 ahead, seeds 2391-2394 (`docs/jx_runs/extras_n3_20261229.txt`). First payout and first money day are the same everywhere; own cash too, except where the table names it (typical +31% and +7% in two Audacity cells, up to 5% elsewhere).

| Account | Gain a year (16-23 slow, 24-26 slow, 16-23 quick, 24-26 quick) | Verdict |
|---|---|---|
| WSFunded | +88%, +100%, +91%, +120% | **PASS** |
| FTMO (on top of the Standard type) | +21%, +33%, +19%, +36% | **PASS** |
| **FundingPips, plan C** | +12.5%, +14.0%, +9.2%, +21.3% | FAIL in 1 cell of 4: typical first year $3,355 -> $3,216 in 2016-23 slow (the average rises, $3,468 -> $3,679); own cash and losing first years unchanged. A choice at most |
| AIFO | +21%, +17%, +24%, +25% | FAIL: bad-case own cash, 1 cell |
| Audacity | +19%, +15%, +21%, +20% | FAIL: own cash, losing first years |
| Finotive, Blueberry Prime | +49% to +64%, +52% to +77% | FAIL: own cash, 1 cell each |
| BrightFunded, FXIFY, Blueberry Flex | +136% to +165%, +162% to +204%, +174% to +250% | FAIL: own cash or typical first year |

No third look. The two passes need an account at CMC, whose bot has not yet been logged in once; they are shown as an extra step after the first payout, not in the firms' table rows.

## Repeats
FTMO stage 2 and the three last looks were run a second time: identical output, byte for byte.

## Amendment 3 (29 Dec, written before the run): the passes on prices nobody tuned on, Nasdaq 2013-15
As SAMEFIRM amendment 5: `scripts/extras1315_20261229.py`, builder of PLAN1015 (checked on 2016-23 first, at most 10% away), 57% edge, slow calendars, 800 histories, today's plan against the plan with the pass, at FTMO, CMC and Finotive.
Fed days of 2013-15 for FTMO's Standard type: the Fed's published decision dates, minutes three weeks later. Blueberry Flex is left out: its news-day list does not go back that far.
Reading: the passes stand or fall with their registered stages. If a changed plan loses money on 2013-15 it is shown only as a choice; if it earns less there than today's plan, the pages say so.

### Result of amendment 3 (29 Dec): all three earn more there too
Builder check on 2016-23: -1.2% to +1.7%, ok. Nasdaq 2013-15, a year, today's plan against the plan with the pass, 57% edge, slow calendars:
| | Today | New | First money day | Own cash typical / bad | Below zero after a year |
|---|---|---|---|---|---|
| FTMO (later Standard, $882 ahead) | 1,166 | **1,770** (+52%) | 205 | 294 / 980, unchanged | 36%, unchanged |
| CMC (later Classic with both extras, $1,203 ahead) | 3,504 | **3,933** (+12%) | 46 | 596 / 1,982, unchanged | 18%, unchanged |
| Finotive (later 20x, $1,870 ahead) | 2,500 | **2,730** (+9%) | 63 | 440 / 1,671, unchanged | 17%, unchanged |
The first run stopped before 2016-23 on a missing price loader (`P.LOAD`), fixed; nothing else was changed. Output: `docs/jx_runs/extras1315_20261229.txt`.

### FTMO with a 6% second phase and a 3% daily limit (counted separately)
Slow calendar: 2,151 / 2,806 (Swing always) -> 3,534 / 3,914 (later Standard). Output: `docs/jx_runs/extras_ftmo3_20261229.txt`.

### CMC bot with "No Minimum Trading Days", every weekday 2016-26
1,954 trades in 2,848 weekdays, one difference: on 16 March 2020 the market halted at the open, the bot did not count that evening as one of its two waiting evenings and went on one day later than the reference. Output: `docs/jx_runs/cmcbot_replay_nodays_20261229.txt`.
