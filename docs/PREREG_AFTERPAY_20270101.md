# AFTERPAY (1 Jan 2027): size and pause after the first payout, judged on the first year of plan C

**Question (Jx):** more profit, a faster payout and less own cash for plan C in the first year, without making one of them worse.
**Why this is not covered.** After the first payout plan C trades 1.1%, 1.4% once $308 ahead, and stops at +3% until the payout date. These numbers were chosen on 25-27 December on the **long-run profit a year** with every failed account bought again. CFDAFTER then calculated the best rule for that period: +3.2% in the long run (bar +5%, so FAIL), but its typical first year was $4,513 against $4,000. CFDCLEAN2, CFDKEEP10 and CFDMORE judged sizes and pauses on the long run too. Nobody looked at the first year of the $154 plan, which ends after 365 days and counts only money that has arrived.
**What cannot change:** everything until the first payout has been asked for. So the chance of a payout and its day stay equal by construction (checked), own cash can only change through later failures.

**Arms** (only after the first payout was asked for, only on the $77 version; clean mornings, entry, stop, target, news wait, requests from 1% unchanged):
- Size: today's 1.1% then 1.4% | 1.4% | 1.55% | 1.65% (the largest that fits the 2% daily limit with a 20% worse stop).
- Pause until the payout date: +3% (today) | +5% | +8% | none. On the payout date with +3% or more the payout is asked for first and no trade is made, as today.
- That is 15 arms beside today's. Two arms with a size that falls while the account is ahead: **D1** 1.4% up to +7%, 1.1% up to +11%, 0.6% above, no pause; **D2** today's sizes, half of it from +3%, no pause. They can trade bigger again after a loss (back to the normal size, never above it), which could look like doubling to a firm, so they are chosen only if they beat the best plain arm by 2 points.
- **R140**, the calculated rule of CFDAFTER (size and target by balance, day and morning): information only, the upper end of what is possible.

**Engine:** plan C, corrected engine (COSTLIM=1), $154.5 at most, card 2.5%, payouts $10 + 2%, 57% edge. Measures: first-year money (average, typical), money after two years, below zero, share paid, day, own cash.
**Stage 1** (2016-23, slow, seeds 3079-3082, 500 histories each): goes on with first-year average at least +3%, typical not lower, two-year money not lower, below zero at most 0.5 points higher, own cash at most 1% higher. The best average goes on, one arm only (see D1, D2).
**Stage 2** (seeds 3083-3090): 2016-23 and 2024-26, slow and quick. **PASS** if in all four the average and the typical first year and the two-year money are not lower, below zero and own cash as above, and the average gain over the four is at least 3%; with the full edge and with 10% smaller wins the average must not be lower in either market.
**After a pass:** the same arms at the accounts whose next account is FundingPips, a replay of every decision through the settings file, the firm's conduct rules, then the bot.
**Known at the decision:** closed balance, payouts asked for, date, the opening move at 09:36.
Commands: `COSTLIM=1 uv run python -W ignore -m scripts.afterpay_20270101 check | s1 | s2 ARM` -> `docs/jx_runs/afterpay_20270101.txt`

## Amendment 1 (before stage 1)
The check found the first payout moved in 1 of 120 histories at 1.65%: the money was asked for, but the account failed the day before it arrived, so the next one was bought too early and broke the $154 limit. Jx would wait a day for the money. It stays in the count (against the new arm). So the condition "first payout equal" becomes: share paid at most 0.3 points lower and the typical day not later.

## Result (1 Jan 2027): stage 1 PICK 1.65% with today's pause (+7.8%); stage 2 FAIL
Average first year +6.7 / +7.6% (2016-23, slow / quick) and +6.8 / +3.0% (2024-26), typical +9 / +9 / +6 / +3%, two-year money and share paid as good or better. But years below zero rise by 1.2 to 1.8 points in all four (limit 0.5) and own cash by 1.1% in one (limit 1%). **Not adopted.** Outputs: `docs/jx_runs/afterpay_s1_20270101.txt`, `docs/jx_runs/afterpay_s2_20270101.txt`.

## AFTERPAY2 (follow-up, written after seeing the result above; the only one)
**Why:** the extra years below zero got one payout and then lost accounts at the bigger size while they were only slightly ahead. And at 1.65% a loss of 1.21 stops breaks the 2% daily limit: 11.5% / 4.8% of the clean stopped trades (2016-23 / 2024-26) in the trade table; at 1.55% it takes 1.29 stops.
**Arms:** after the first payout was asked for: 1.1% while payouts received minus all fees are below G (today's file 3), from G on the bigger file. G = $154 / $231 / $308 (today), size from G = 1.4% (today) / 1.55% / 1.65%, pause +3% (today) / +5% (after the first payout only). 17 arms beside today's. Measured at every trade, as the PC does at every booking; a failed account lowers the amount, so never bigger after a loss.
**Stage 1** (2016-23, slow, seeds 3091-3094 x 1,000): average at least +2%, typical and two-year money not lower, below zero at most +0.3 points, own cash at most +0.5%. Best average goes on, one arm.
**Stage 2** (seeds 3095-3102 x 1,000; 2016-23 and 2024-26, slow and quick): **PASS** if in all four cells average, typical and two-year money are not lower, below zero at most +0.3 points, own cash at most +0.5%, share paid and typical day as in amendment 1, and the average gain over the four is at least 3%; with the full edge, with 10% smaller wins, and with **3% of the stopped trades losing 1.3 stops plus costs** (both arms) the average is not lower in either market. Then one identical repeat.
**If it passes:** file 4 and the PC's threshold change (own test on Windows), replay through the settings files, and the ten accounts whose next account is FundingPips are priced again.

## Result AFTERPAY2 (1 Jan 2027): stage 1 PICK $231 / 1.65% / pause +5% (+6.2%); stage 2 FAIL
Average +6.9 / +5.8 / +6.1 / +3.3%, typical +6.1 / +4.8 / +4.4 / +0.9%, two-year money higher, share paid, day and own cash equal, all stress averages higher (+1.4 to +8.1%). But in 2016-23 years below zero rise by 0.4 points (limit 0.3), slow and quick. **Not adopted.** Outputs: `docs/jx_runs/afterpay_t1_20270101.txt`, `docs/jx_runs/afterpay_t2_20270101.txt`.

## AFTERPAY3: third and last look, one version, no choice left (written before its run)
I had called AFTERPAY2 the only follow-up; this is one more, disclosed as such. Reason: a simpler version can be fixed without today's results. **Size 1.55% in file 4, everything else as today** ($308 threshold, 1.1% below it, pause +3%): one number in one file, used only once $308 ahead.
- **Why 1.55%:** CFDAFTER's calculation of 27 December gave 1.55% as the best size on clean mornings for every balance from the start to +3%. CFDONE and CFDKEEP10 (25 December) had already measured +3 to +8% a year for 1.5 to 1.7% in this phase and dropped it only because the bar then was +10%. And a usual clean loss (1.12 stops) at 1.55% is 1.74% of the account: inside the 2% daily limit at every balance above the 12% line; at 1.65% it is not below $9,240.
- **Seen before:** its stage 1 line in AFTERPAY2 (2016-23 slow: +4.0%, below zero -0.1 points). Nothing else.
- **Test** (seeds 3103-3118 x 1,000 per case, twice as many as before; 2016-23 and 2024-26, slow and quick): **PASS** if in all four the average, typical and two-year money are not lower, below zero at most +0.2 points, own cash at most +0.5%, share paid and day as in amendment 1, and the average gain over the four is at least +2% (about four times its sampling error); full edge, 10% smaller wins and badly filled stops: average not lower. Then one identical repeat. If it fails, size after the first payout is closed.
Command: `... -m scripts.afterpay_20270101 u2`

## Result AFTERPAY3 (1 Jan 2027): PASS
Average first year +4.1 / +3.7% (2016-23, slow / quick), +5.3 / +3.8% (2024-26); typical +3.1 / +3.3 / +4.2 / +3.7%; two-year money +1.8 to +3.3%; years below zero 0.0 to -0.1 points; share paid, day and own cash equal. Full edge, smaller wins and badly filled stops: all higher (+1.7 to +6.2%). Identical repeat. On the trade table behind the dashboard (seeds 3119-3126): +3.5 / +3.4 / +5.5 / +4.4%, nothing worse. **Adopted: FundingPips $10K, file 4 (once $308 ahead), 1.55% instead of 1.4%.** Outputs: `docs/jx_runs/afterpay_u2_20270101.txt`, `docs/jx_runs/afterpay_own_20270101.txt`.

## AFTERPAY-TEN (written before its run): the same question at the ten other $10K accounts
**New?** TUNEFIRST (30 December) judged the first year but left everything after the firm's first payout as it was; those sizes come from long-run tests. Five accounts already trade at the largest size allowed there (CMC, Audacity, Blueberry Prime: 2.3 to 2.4%; Blueberry Flex and FXIFY: 0.75%, 1% daily limit). Five have room:
| Account | Size after the first payout today | Arms | Limit |
|---|---|---|---|
| Finotive 1-Phase | 1.5% | 1.65% | a loss of 2% is a strike |
| WSFunded Ultra | 1.875% | 2.1 / 2.4% | 5% daily, own rule 2.4% |
| BrightFunded | 1.875% | 2.1 / 2.4% | 4% daily |
| FTMO Swing | 0.9%, 1.125% from 4 fees ahead | 1.125 / 1.4 / 1.8 / 2.4% | 5% daily |
| AIFO | 1.5%, 2.25% from 16 fees ahead | 1.8 / 2.25 / 2.4% | 5% daily |
Each from 1, 2 or 4 fees ahead (payouts minus all fees, at that firm's price); below that today's size. Clean mornings, size limits, requests as today. Own money for two tries, the second one is FundingPips with the new file 4 (also in the comparison).
**Stage 1** (2016-23 slow, seeds 3127-3130 x 500): best first-year average with at least +2%, typical and two-year money not lower, below zero at most +0.3 points, own cash at most +0.5%, share paid and day as in amendment 1. One arm per account.
**Stage 2** (seeds 3131-3136 x 1,000; 2016-23 and 2024-26, slow and quick): PASS as AFTERPAY3 (below zero at most +0.2 points in each cell, average gain at least +2%; full edge, smaller wins, badly filled stops: average not lower). Identical repeat only for a pass. One look per account.
Commands: `... -m scripts.afterpay_20270101 v1 | v2 ACCOUNT=ARM|..`

## Result AFTERPAY-TEN (1 Jan 2027)
- **The new file 4 alone** (FundingPips is the second try there; 2016-23 slow, 2,000 histories): first year Finotive +2.5%, WSFunded +2.6%, BrightFunded +3.2%, FTMO +1.5%, AIFO +1.3%, nothing worse.
- **Own sizes after the first payout:** closed at stage 1 for Finotive (1.65%: -0.5 to -1.1%), WSFunded (at most +0.4%), BrightFunded (at most +0.1%), AIFO (+4.2% at most, but 0.4 points more years below zero).
- **FTMO, 1.8% from four fees ahead: stage 2 FAIL.** Average +6.6 / +4.7 / +4.1 / +3.4%, two-year money higher, stress averages +2.8 to +6.6%, but the typical year in 2024-26 with quick payouts is $3,620 against $3,631. The rule says not lower. Not adopted, no second arm.
Outputs: `docs/jx_runs/afterpay_v1_20270101.txt`, `docs/jx_runs/afterpay_v2_20270101.txt`.

## AFTERPAY-111 (written before its run): when to switch to the $111 account
**New?** Plan C buys FundingPips' $111 version (3% daily limit, 2.4% a trade) instead of the $77 one when an account fails while payouts are $616 (8 fees) above all fees. CFDMORE tried 4 and 6 fees on 25 December and dropped them for more own cash in the long run with open-ended own money. Never judged on the first year with $154 at most.
**Arms:** switch from 2, 3, 4, 5 or 6 fees ahead ($154 to $462) instead of 8, with the new file 4. Nothing before the first payout changes.
**Stage 1** (2016-23 slow, seeds 3137-3140 x 1,000): average at least +2%, the rest as AFTERPAY2 stage 1; best average goes on. **Stage 2** (seeds 3141-3156 x 1,000): PASS as AFTERPAY3. One look.
Commands: `... -m scripts.afterpay_20270101 w1 | w2 FEES`

## Result AFTERPAY-111 (1 Jan 2027): stage 1 PICK 4 fees ($308); stage 2 FAIL
Average +2.4 / +1.9 / +1.7 / +1.8% (needed +2.0% over the four: +1.9%), years below zero +0.3 points in 2016-23 (limit 0.2). The $111 account stays from $616 ahead. Outputs: `docs/jx_runs/afterpay_w1_20270101.txt`, `docs/jx_runs/afterpay_w2_20270101.txt`.

## What was changed (1 Jan 2027)
- `00_JX_START_HERE/presets/fundingpips10k_funded_once_300_ahead.set`: `InpRiskPct` 1.4 -> 1.55, the only file that differs (`scripts/cfd_presets.py`). 1.2 x 1.55% = 1.86%, inside the 2% daily limit.
- The simulators' plan C: `VER["A"]` in `scripts/cfdagree_20261225.py`. **Figures of plan C made before 2 January 2027 need `FILE4=.014` in front of their command.**
- The PC counts the money ahead again at every booking, the simulator keeps the step once reached: 0.1% difference in the first year, so it does not matter (seeds 3157-3160).
- Replay of every decision through the settings files: 0 differences at all accounts; with the old 1.4% in the simulator it differs, so the test can fail.
- Windows test of the PC pack with a real MT5: 201 checks, 0 failed (run 53174206601); START and the nightly step load 1.55% by themselves.
- **Closed:** size, pause and money threshold after the first payout, and the switch to the $111 account.
