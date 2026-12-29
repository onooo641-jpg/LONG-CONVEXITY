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
