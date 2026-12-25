# CFDCLEAN2: what else does a clean or messy opening allow? (25 Dec 2026)

**Question (Jx):** more profit and a shorter payout time on one $10K account, no extra own cash. The baseline is the plan adopted today (CFDAGREE version A: funded trades only on mornings with cleanness at least 0.5; 1.4 / 1.1 / 1.4%; challenge 1.7% every morning). New here: earlier tests of size, stops, second trades and other times never knew whether the morning was clean.

Clean = |09:30 open to the 09:35 bar's close| / (high - low of 09:30-09:36), known at 09:36. S = 0.125 x median 20-day range. Bars: NQ/ES 1-minute. All raw results in stops, after 1 point worse at a 44-point stop (1/44 stop; ES the same share).

## Stage 1a, raw screens
Period 2016-23. **Pass: average at least +0.25, t at least 2.0, both halves (2016-19, 2020-23) positive, and positive on NQ (ES for M5) 2010-15.** 2024-26 is not printed.
Messy mornings (the funded account has no trade then; also in challenges instead of the messy opening trade). Same stop S, target 8 S, flat 15:55 unless stated. One trade. Entries inside 09:40-09:50 and 09:55-10:05 are allowed (opening is not restricted by the profit rule).
- **M1** first 1-minute close outside the 09:30-10:06 range, 10:06 to 12:00; enter next open in that direction.
- **M2** first 1-minute close outside the 09:30-09:36 range, 09:37 to 10:30.
- **M3** at 15:00 in the direction of the move since 09:30, flat 15:55.
- **M4** at 12:00 in the direction of the move since 09:30 if that move is at least 0.5 clean over its range.
- **M5** the normal opening trade on ES when ES itself is clean (at least 0.5) and NQ is messy.
Clean mornings:
- **C1** after a stop-out: first 1-minute close back beyond the original entry before 12:00; enter again, same direction, same stop and target.
- **C2** other stops and targets for the one opening trade: stop 0.08, 0.10, 0.125, 0.15, 0.20 x median range; target 5, 8, 12 x stop or none. A cell is only interesting if its average in units of its own stop is at least 15% above 0.125/8 on 2016-23 and also above it in both halves and on 2010-15, and its neighbours are not worse than 0.125/8.
9 ideas (C2 counts as several). At these bars less than one false pass is expected.

## Stage 1b, account (2016-23, seeds 801-802): size by cleanness
- Challenge: messy mornings at 0.5 or 0.75 of the size.
- Funded: cleanness at least c2 (0.7, 0.8) trades bigger (x1.2, x1.4 of its file), 0.5 to c2 smaller (x0.6, x0.8, x1), never above 1.65% (2.4% on the 3% version).
Checks against the baseline: profit at least +5%, typical days not higher, typical and bad-case own cash not higher, first year not lower, red at most +1 point.

## Stage 2 (at most two versions)
Seeds 811-822, both markets, 57% / full / bad stops, slow and quick, checks as in CFDAGREE stage 2 (profit +5% in both markets at slow, not lower at quick; full edge and bad stops not below -1%; days and own cash not higher). A passing raw screen is first turned into account trades with the same 57% haircut. The new part's own raw result must be positive in 2024-26. Then a placebo, bot code and MT5 replay before use.

Known when: cleanness at 09:36; every breakout on a closed bar, entry at the next open; stop-out known when it happens; no choice uses the rest of the day.

## Results of stage 1 (2016-23)
- **1a:** no new entry passes (best M4, noon after a messy morning, +0.21 but -0.15 on 2010-15). No other stop or target passes: 12 x or no target is better in 2016-19 only. The present trade on clean mornings: +0.383 (2010-15 +0.299).
- **1b:** size by cleanness fails: at most +2.4%. Smaller trades on messy mornings in the challenge cost 7 to 13 days. The sizes are already close to the 2% daily limit.

## Amendment 1 (written before running): settings that were tuned before the clean rule existed
1. **FundingPips $10K**, 2016-23, seeds 803-804: pause before the first payout 2/3/4/5%, after it 3/5/8/12%, smallest later request 1/2/3%, second file 1.1 or 1.4%, third file from 2, 4 or 8 fees ahead. Checks as stage 1b.
2. **Firms where the clean rule is in use** (Venus, WSFunded, BrightFunded, FTMO, AIFO, Audacity, Finotive Pro): x1.5 was the largest size tried and it won, so also funded size x1.75, x2, x2.5 of the old one (never above the daily limit / 1.2 or Finotive's strike / 1.2; size caps stay), with pause as now, 3, 5 or 8%, and first-payout size x0.75, x1, x1.25.
3. **Firms where it failed only because the first money came later** (Finotive 1-Phase, Blueberry Prime, Blueberry Flex, FXIFY, CMC; also FundingPips $100K): the filter **only once the first payout has been made, ever**. Until then nothing changes, so the first money cannot come later. Size then x1, x1.25, x1.5, x2. In the bot this is the "after the first payout" settings file.
Parts 2 and 3: $10K rules, 2016-23, seeds 821-822; the best profit among versions that keep days, own cash (typical, bad case), first year, red (+1 point) and add at least 5%. Part 2 is measured against today's settings.
**Stage 2:** the winner per firm, seeds 831-836, both sizes, both markets, slow and quick, checks as CFDAGREE amendment 2 (profit +5% at slow in both markets, not lower at quick, days not higher, bad-case cash at most 2% higher, full and bad not below -1%). FundingPips $10K as registered in stage 2 above.

## Results of amendment 1, stage 1 (2016-23)
- **FundingPips $10K: nothing.** Best of 192 settings +2.5% (needs +5%). The plan stays.
- **Part 2:** Venus x2 with the first-payout size x0.75 (+16%), FTMO x2 / x0.75 (+5%), AIFO first-payout size x0.94 (+5%), WSFunded x2.5 / x0.75 (+6%). Nothing at BrightFunded, Audacity, Finotive Pro.
- **Part 3 (filter only after the first payout ever):** passes at every one: Finotive 1-Phase +27 to +56%, Blueberry Prime +12 to +34%, Blueberry Flex +24 to +82%, FXIFY +39 to +80%, CMC +60 to +67%, FundingPips $100K +9 to +30%; days unchanged by construction.

## Amendment 2 (written before stage 2): sizes against the firms' own per-trade rules
- **Blueberry Flex** closes the account at a 1% open loss: only x1 (0.75%) is allowed. My grid should not have tried more.
- **WSFunded** allows 2.5% per trade idea: x2.5 is 3.1%, out; the present x1.5 stays. No WSFunded stage 2.
- **Blueberry Prime, FXIFY, FundingPips $100K:** x1.5 instead of x2. The step to x2 adds little and looks more like the "high-risk" trading these firms warn about.
Stage 2 therefore: Finotive 1-Phase x1.5, Blueberry Prime x1.5, Blueberry Flex x1, FXIFY x1.5, CMC x1.25 (first size x0.75), FundingPips $100K x1.5 (all after the first payout), Venus x2 / 0.75, FTMO x2 / 0.75, AIFO x1.5 / 0.94.

## Amendment 3 (written before running): the payout clock, a mistake in CFDAGREE's figures
FundingPips' page (article 34501697434385): "every 14 calendar days after the first **executed** trade on Master". The simulators started the clock on the first funded morning, also when that morning was messy and no trade was made. So the clean-rule figures are too fast wherever a first funded morning is skipped.
- `st = -1`: the clock starts at the first real trade (what bot v1.32 does today).
- `st = 1`: on the first funded morning the bot always trades; if it is messy, with the smallest position (0.01 lot; at the other firms a position risking 0.1%). Known at 09:36: no entry deal on this account yet.
Runs: FundingPips $10K, seeds 711-722 (the ones used for the figures on Jx's page) against the plan before the clean rule, slow and quick, both markets, 57 / full / bad: the same checks as CFDAGREE stage 2. The better of the two that passes is used and all pages are corrected. The same for the other firms with the filter from the first funded day (Venus, WSFunded, BrightFunded, FTMO, AIFO, Audacity, Finotive Pro), against their settings without the filter. Firms with the filter only after the first payout have the same gap on later accounts and get the same treatment.

**Result of amendment 3, FundingPips $10K (seeds 711-722):** with the clock waiting for a trade the clean rule is one day slower than published at slow times (60 / 53 days) and 0 / 3 days at quick times; profit is the same (5,131 / 5,429). It still passes. With the smallest trade on a messy first morning the published figures hold (5,132 / 5,415 a year, 59 / 52 days; quick 5,773 / 5,995, 52 / 46). Used: `InpClockLots` 0.01 in bot v1.33. **MT5 bars:** compiles; in a run where nothing counts as clean the bot trades exactly once, on the first morning, 0.01 lot, same exit as the plain run; the older parts unchanged.

## Results of stage 2 and of amendment 3 at the other firms (seeds 831-836)
- **Filter after the first payout: PASS** at Finotive 1-Phase (both sizes), Blueberry Prime (both), CMC Direct (both), FXIFY $10K, FundingPips $100K. **FAIL:** FXIFY $200K (red after year 1 more than a point higher in 2016-23), Blueberry Flex (poorer in 2024-26).
- **Bigger sizes, part 2: all FAIL** (Venus on bad-case cash, FTMO and AIFO on profit).
- **Clock fixed with the smallest trade, filter from the first day against no filter: PASS** Venus, WSFunded, BrightFunded, FTMO, AIFO. **FAIL on days: Audacity and Finotive Pro.** Their CFDAGREE pass rested partly on the clock mistake.
- **MT5 run 51773946943:** exactly one trade, first morning, 0.01 lot, same exit; all older parts unchanged, 0 mistakes.

## Amendment 4 (written before running)
Audacity (x1.25) and Finotive Pro (x1) with the filter only after the first payout ever, seeds 871-876, stage-2 checks against no filter. If one fails, it goes back to its settings without the filter.

**Result of amendment 4:** both PASS (Audacity +37 / +44%, 10K +52 / +57%; Finotive Pro +14 / +16%), days unchanged. **Placebo** (20 shuffles, seeds 841-842, the five accounts of part 3): the real label beats 20 of 20 in both markets everywhere. Adopted: files `*_funded_after_first_payout`, `LATE` in `scripts/firms_rules_20261225.py`.
