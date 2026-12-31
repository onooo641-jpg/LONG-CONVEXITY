# NEXTBIG: after the first payout, re-buy a bigger account for about the same price (31 Dec 2026)

**Question.** Plan C re-buys a $10K FundingPips account ($77) when an account fails after a payout. Other firms sell $25K-$100K accounts for not much more. Does buying one of those at that moment raise the first year, while the first payout day, the chance of a payout and the own cash stay exactly the same (nothing changes before the first payout)?
**Already seen (declared):** SIZE154's first table for this use (360 histories, 2016-23, seeds 2993-2996): WSFunded PRIME $50K -30%, $100K +6 to +9% with a lower typical year; Blue Guardian "Nano" 2-step $25K ($67) +80 to +88% average and +42 to +57% typical under generous rules. GROWSOON and CFDSTEP (closed): growth from day 0 at Audacity / at the same firm only when at least 8 prices are left: average +60%, typical -23%. New here: every firm and programme, bought at once when the money already received covers it.
**Rule.** Plan C unchanged until an account fails after a payout. At that failure and every later one: if the money received so far minus everything spent covers the price (with 2.5% card cost), buy the candidate; if not, buy plan C's $10K account. One account at a time. The candidate trades clean mornings only.
**Known at the decision:** the failure, money received and paid until then, the list price.

## Stage 1 (kill only): every account above $12.5K up to $100K costing at most $330 (fee plus activation) at all firms on the saved pages
Unknown rules in the account's favour: fee back at the first payout, first payout after 14 days and every 14 days, trailing limits stop at the start, no best-day rule. Settings: challenge 0.12 or 0.20 x the loss limit (at most 2.4% and daily limit / 1.2), funded 0.10 or 0.14 x (at most 1.4%), wait at +3%. 2016-23, slow, seed 3005, 100 histories; the best cell is read again on seed 3006, 200 histories.
**Goes on:** average first year at least +10%, typical first year not lower, years below zero at most 2 points more.

## Desk check (kill only)
Closed: bots banned; no MT5 or Match-Trader; Malaysia not accepted; refused payouts on record; ban on concentrated trading; best-day rule of 30% or less; phases that cost extra.

## Stage 2 (survivors with their official rules)
Settings chosen on 2016-23 (seeds 2993-2996), judged on fresh seeds 2997-3004, 500 histories each, both markets, slow and quick times.
**PASS:** in all four cells average first year at least +5%, typical first year not lower, first payout day and own cash (average, typical, bad case) unchanged within a day and a dollar, years below zero at most half a point more, two-year money not lower; with winners 10% smaller, with fills 1 point worse and with the new firm's payouts x 0.7 the average is still not below plan C's in the same case. A pass is repeated identically and then tried at the ten other accounts.
Command: `scripts.nextbig_20261231` list | s1 | s2 ...

## Amendment 1 (31 Dec, after stage 1, before any exact run)
Stage 1: 1,182 rule sets at 254 firms; 124 at 65 firms go on (`docs/jx_runs/nextbig_s1_20261231.txt`). The screen gives the fee back at the first payout; that is the main reason why FundingPips' own $25K Flex looks good there (CFDSTEP with exact rules: typical first year 2-10% lower, closed).
Exact runs, in this order:
1. **FundingPips' own $25K / $50K 1-Step Flex** (2% a day $192 / $269; 3% a day $255 / $353; no refund; official lot tiers), bought at a failure after a payout if the money received covers the price **and a reserve R stays: $0, 77, 154, 308**. New against CFDSTEP: the reserve in dollars instead of a multiple of the price, and the 2% version. Settings: challenge 1.0 / 1.4 / 1.67% (3% version also 2.0%), funded 1.1 / 1.4%, wait at +3% as in plan C.
2. **Blue Guardian 2 Step Nano** $25K $66.66, $50K $127: rules as listed today, no refund, then each unread rule in its bad version (loss limit follows the balance; best day 25%; 5 trading days a phase; 1% buffer). Official pages before any pass.
Same choice seeds, same bars. If neither passes, NEXTBIG is closed for the firms known today.

## Amendment 2 (31 Dec, after the first exact FundingPips table, before these runs)
**Seen so far** (800 histories, 2016-23, slow, seeds 2993-2996, exact rules): 2% version, "$50K if affordable, else $25K": average +67 / +64 / +58 / +51% and typical +31 / +24 / +20 / +7% when $0 / 77 / 154 / 308 stay; years below zero +3.1 / +2.7 / +2.0 / +0.9 points; two years about +95 to +100%; own cash unchanged.
**Why CFDSTEP and GROWSOON missed it:** they asked for 8 (or 2 to 4) prices to be left, so the bigger account came late in the year. This is openly another look at that family. Paid for with: the choice only on seeds 2993-2996, fresh seeds for the judgement, the half-point limit on losing years and the 30% payout cut.
**Grid 1, FundingPips 1-Step Flex:** 2% version (challenge 1.4 / 1.67%, funded 1.4 / 1.67%), 3% version (2.0 / 2.4%, funded 1.4 / 2.0 / 2.4%; 2.4% without a wait is what plan C already does in its own $111 account), wait at +3%, +6% or none; largest size $50K or $100K; $154 / 308 / 462 / 616 stay.
**Grid 2, the nine other firms that passed, their adopted settings and prices** (`scripts/grownext_20261230.specs()`): largest size $50K or $100K, the same four reserves.
**Choice:** the highest average first year among those with a typical first year at least 3% higher and at most 0.3 points more years below zero. One FundingPips version and one other-firm version go on.
**Judgement:** stage 2 above, unchanged.
