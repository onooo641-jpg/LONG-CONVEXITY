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
