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

## Results of amendments 1 and 2 (31 Dec, seeds 2993-2996, 800 histories, 2016-23 slow)
- **Blue Guardian 2 Step Nano: closed.** On the listed rules $50K or $25K with $308 left: average +164%, typical +36%, losing years +0.6 points (`nextbig_nano_20261231.txt`). But its own FAQ and blog (search extract) give the funded account a 50% best-day rule and an 80% share, and a review page gives a payout cap of 2%; with a best-day limit of 40% the typical year is 39% lower (`nextbig_nanobad_20261231.txt`). Several refused payouts on record (one above $12,000), Trustpilot profile restricted.
- **Grid 1 and 2: nothing within the limits** (`nextbig_g1_20261231.txt`, `nextbig_g2_20261231.txt`). Averages +43 to +371%, but either the typical year is lower or the losing years rise by 0.4 to 6 points.

## Amendment 3 (31 Dec, before its runs): after the first payout only payout money is used
**Why.** The extra losing years come from one place: when the payouts are used up, the plan goes back to own cash. **New rule: once the first payout has been asked for, an account is bought only if the money received so far, minus everything spent since the start, covers its price. If not, wait for a payout that is still on the way; if none is, stop.** Then a history with a payout can hardly end below zero and own cash can only fall.
At a failure after a payout, in this order: the largest bigger account whose price is covered and leaves the reserve R; else the $10K account as in plan C; else wait or stop. Known at the decision: money received and paid, list prices.
**Grid (choice on new seeds 3007-3010, 200 histories each, 2016-23 slow):** FundingPips 1-Step Flex, 2% version (1.67% challenge; funded 1.4 or 1.67%; wait 3% or none) and 3% version (2.4%; funded 1.4 or 2.4%; wait 3% or none); sizes "$50K or $25K", "$50K only", "$100K, $50K or $25K", "$100K or $50K"; R = 0, 77, 154, 231, 308. The nine other firms with their adopted settings: "$50K or $25K" and "$50K only", R = 0, 77, 154, 308. Shown: plan C itself with the new rule.
**Choice:** highest average among those with a typical first year at least 5% higher and not more losing years. **Judgement** as in stage 2, unchanged (losing years at most half a point more, everything else not worse); in addition, a history that has stopped counts as stopped for good in the two-year money.

## Judgement of amendment 3's pick (31 Dec, seeds 2997-3004, 4,000 histories a case, `nextbig_s2_20261231.txt`)
"3% a day, $50K or $25K, 2.4% / 2.4%, wait at +3%, $0 stays": passes every registered bar. Average +80 / +88 / +57 / +63% (2016-23 slow, quick, 2024-26 slow, quick), typical +15 / +26 / +35 / +46%, losing years 0.4 to 1.6 points fewer, own cash and first payout day the same; bigger accounts' payouts x 0.7: +20 to +37%.
**Not good enough yet:** with winners 10% smaller on 2016-23 the average is +71%, but the typical year falls from 1,399 to 76. The registered bars look only at the average there. Jx's rule is "without doing the opposite", so the bar is raised.

## Amendment 4 (31 Dec, before its runs): the typical year must hold in the weak cases too
**New bar (added, none removed):** in all eight cases (both markets x slow, quick, winners 10% smaller, 1 point worse) the typical first year is not lower than plan C's, and the share of years ending with at least $500 is at most 2 points lower.
**Grid:** three versions of the bigger account (2% a day 1.67% / 1.4%; 3% a day 2.4% / 1.4%; 3% a day 2.4% / 2.4%; all wait at +3%), sizes "$50K or $25K", "$25K only", "$50K only", R = $0 / 77 / 154 / 308 / 616, after the first payout only payout money (as amendment 3) or own cash allowed as in plan C.
**Choice:** seeds 3007-3010, 200 histories each, four cases (both markets, normal and winners 10% smaller, slow): the highest average on 2016-23 among those that meet every bar in all four (losing years at most half a point more). **Judgement:** fresh seeds 3011-3018, 500 each, all eight cases, all old bars plus the new one.

## Result of amendment 4 (31 Dec, `nextbig_g5_20261231.txt`): 0 of 90 meet every bar
Average +6 to +81%. On 2016-23 with winners 10% smaller the typical year is lower in all but three versions, and those three have 4 to 5 points more losing years. Payout money only: fewer losing years, but 3 to 10 points fewer years with at least $500. Own cash allowed: the other way round.
Description of one bigger account (`bigfacts`): paid 37-63% of the time, first payout after 44-50 days, a failed one is gone after three weeks; returns 7 to 24 times its price on average.

## Amendment 5 (31 Dec, before its runs): the day of the year as a second condition
**Why.** An account bought late in the year cannot pay back within it: it only costs. And own cash is worth using again only while enough of the year is left.
**Rule at a failure after a payout on day d, money ahead x:** (1) d <= DB and x covers the bigger account and leaves R: buy it ($50K, else $25K if allowed); (2) else x covers $77: the $10K account as in plan C; (3) else d <= DO: the $10K account with own cash, inside the $154 as in plan C; (4) else wait for a payout on the way or stop until day 365. From day 365 on: as before (bigger account again allowed, own cash not).
**Grid:** versions 2% a day 1.67% / 1.4% and 3% a day 2.4% / 2.4% (wait at +3%), "$50K or $25K" and "$50K only", R = $0 / 77, DB = 180 / 240 / 300 / none, DO = 0 / 120 / 180 / 240 / none.
**Choice** seeds 3007-3010 as in amendment 4 (all bars in all four cases, highest average on 2016-23). **Judgement** seeds 3011-3018, all eight cases, all bars of amendment 4. If nothing passes, the amendment-3 version is reported as what it is: higher average and higher typical year in normal conditions, lower typical year if the winners are 10% smaller on a 2016-23 market.

## Result of amendment 5 (31 Dec, `nextbig_g6_3_20261231.txt`, `nextbig_g6_2_20261231.txt`): 0 of 160, but close
The day rules do what they should. Example "3% a day, $50K only, $77 stays, bigger until day 240, own cash until day 240": average +61 / +55 / +54 / +50%, typical +11 / +3 / +28 / +19%, losing years +0.4 / +0.8 / +0.4 / +0.1 points, years with at least $500 -1.8 / -2.7 / -0.1 / -1.5 points (limits +0.5 and -2). More money kept back lowers both misses (amendment 4).

## Amendment 6 (31 Dec, before its runs; the last grid)
Same rule as amendment 5. **Grid:** versions 2% a day 1.67% / 1.4% and 3% a day 2.4% / 2.4%; "$50K or $25K", "$50K only", "$25K only"; R = $77 / 154 / 231 / 308; DB = 240 / 300; DO = 210 / 240 / 270. **Choice** on new seeds 3019-3022, 200 histories each, four cases, all bars, highest average on 2016-23. **Judgement** seeds 3011-3018 as registered. One pick, one judgement. If the pick fails there, the search for a bigger next account in the first year is closed and the amendment-3 version is only described.

## Judgement of amendment 6's pick (31 Dec, seeds 3011-3018, 4,000 histories a case, `nextbig_s3_20261231.txt`): FAIL on the added bar, by a little
"3% a day, $25K ($255) instead of the next $10K when at least $231 of payout money stays, until day 300; own cash until day 270":
- Main cases (2016-23 slow, quick, 2024-26 slow, quick): average +30 / +35 / +25 / +26%, typical +7 / +14 / +20 / +20%, losing years +0.2 / +0.3 / +0.1 / 0.0 points, two years +42 to +48%, first payout day and own cash the same; bigger accounts' payouts x 0.7: +3 to +6%. **All bars of stage 2 met.**
- Added bar: typical year with winners 10% smaller on 2016-23 1,343 against 1,430 (-6%); years with at least $500 with fills 1 point worse on 2016-23 -2.1 points (limit -2).
**So nothing is adopted automatically.** Both versions stay as a described choice for the time after the first payout: the small step (above) and the big step of amendment 3 (average +57 to +88%, typical +15 to +46%, but 76 instead of 1,399 in that weak case). The search for a bigger next account in the first year is closed.

## Repeat runs (31 Dec)
Both judgements repeated: identical. The hand-over check gives 0 of 300 histories different with the reset discounts off and 296 of 300 with them on, so it can fail (`nextbig_check_20261231.txt`). Page table: both versions on the same histories, seeds 3011-3018 (`nextbig_page_20261231.txt`).

## Description, not a test: the two steps at the ten other $10K accounts (seeds 3023-3026, 1,000 histories a cell, slow, `nextbig_others_20261231.txt`)
Check with the step off against today's plan: 0 of 100 different at nine accounts, 12 and 11 of 100 at AIFO, whose single free retry is granted again to each account here (`nextbig_others_check_20261231.txt`).
- **Small step:** average first year +20 to +61% (2016-23) and +21 to +64% (2024-26), first payout day and own cash the same (within $1), losing years -0.6 to +0.8 points. Typical year in 2016-23 higher at seven (+$89 to +$305), lower at Blueberry Prime (-$267), Blueberry Flex (-$226) and BrightFunded (-$173); in 2024-26 higher at all ten (+$187 to +$1,048).
- **Big step:** average +34 to +127%, but the typical year in 2016-23 is $170 to $1,777 lower at nine of ten.

## Description, not a test: the step in the first year, then the agreed growth at Audacity (three years, seeds 3028-3031, 4,000 histories a cell, slow, `nextbig_grow_20261231.txt`)
Step off = the agreed plan: 0 of 300 different, step on: 219 and 209 (`nextbig_grow_check_20261231.txt`). After day 365 the agreed plan runs unchanged.
| | after 1 year | after 2 years | after 3 years | typical, 1 / 2 / 3 years | below zero |
|---|---|---|---|---|---|
| 2016-23 agreed plan | 2,800 | 23,891 | 58,483 | 2,655 / 10,299 / 49,181 | 29.1% |
| 2016-23 small step | 3,580 | 25,761 | 60,511 | 2,782 / 11,767 / 53,089 | 29.6% |
| 2016-23 big step | 4,939 | 26,446 | 58,076 | 3,042 / 14,292 / 48,933 | 28.1% |
| 2024-26 agreed plan | 3,658 | 34,964 | 88,188 | 3,751 / 27,706 / 89,441 | 13.5% |
| 2024-26 small step | 4,526 | 36,898 | 89,983 | 4,405 / 30,369 / 91,987 | 13.7% |
| 2024-26 big step | 5,751 | 34,502 | 83,819 | 5,274 / 28,698 / 84,081 | 13.0% |

Correction before anything was quoted: the first run ended every history after 1,032 days, so the third year was about 10% too low in all arms (52,033 instead of 58,483 for the agreed plan). Years 1 and 2 were not affected. `paths_y` now stops with an error in that case; no other script had it.

**So the small step does not hurt the later growth; the big step loses its lead there.** The small step is the one offered to Jx; it is his choice, made only after the first payout, when an account fails with at least about $492 ($255 plus card cost plus $231) of payout money left. On Jx's pages and in the PC message this is rounded to $500. Settings files: `fundingpips3pct25k_challenge` and `_funded`.
