# CFDAGREE (25 Dec 2026): skip the weak opening signals on one FundingPips $10K

Jx: more profit, faster payout, no more capital, one $10K account. Skipping a trade needs no extra size (nothing for the firms' size rules, which killed CFDREGIME) and no cash. Already tested and not repeated: skipping by size of the opening move, volatility, gap size, trend-day share (CFDTREND). **New: does something else confirm the move?**

**Known at the signal (all from bars that end by 09:36 New York, before the entry):**
- a ES, b YM, c RTY moved the same way from 09:30 to the end of the 09:35 bar; d at least two of the three; e all three
- f NQ's move 08:30-09:30 in the same direction; g opposite
- h overnight move (previous 15:55 close to 09:30 open) in the same direction; i opposite
- j clean move: |close - open| at least half of the high-low range of 09:30-09:36; k at least 0.7
- l the last minute (09:35 bar) moves in the trade's direction
- m NQ's move, in units of its own 20-day median range, larger than ES's in its units
- n volume 09:30-09:36 at least its median over the previous 20 days
Rule: take the trade only if the condition holds, in every phase. 14 rules.

**Data:** the bot's own trade table (US100 trades of the plan), NQ/ES/YM/RTY 1-minute futures bars for the conditions; 57% edge, 1 point worse, all official rules (as CFDMORE after the news-wait fix). A real bot would read US500/US30/US2000 on the same MT5.

**Stage 1 (2016-23 only), kill only:** (i) raw result per trade in units of the stop: taken minus skipped trades with t > 2.0, and positive in both 2016-19 and 2020-23; (ii) account simulator, seeds 701-703: profit at least +5%, typical days, typical and bad-case own cash not higher, first year not lower, red at most +1 point. With 14 tries about 0.3 false passes are expected at t > 2 with both halves, so stage 2 is what counts.
**Stage 2 (at most the two best by profit), seeds 711-722, both markets, slow and quick:** same checks at 57% everywhere, profit +5% in both markets at slow, not lower at quick; full edge and bad stops not lower than -1%. 2024-26 is looked at here for the first time for these conditions.
A pass then needs bot code, a replay on MT5 and a check that the CFD prices give the same yes/no as the futures.

**Stage 1 result (2016-23, `cfdagree_stage1`):** no rule passes as registered, because fewer trades mean slower days. But **j (clean move at least 0.5) separates strongly:** taken +0.391 stops, skipped +0.007, t 3.2, both halves; profit +4.4% with half the trades and half the fees, bad-case own cash 616 -> 385, first money 59 -> 74 days. k (0.7) goes the same way (t 3.7). ES agreement is weaker (t 2.1).

## Amendment 1 (written before any of this is run; 2024-26 still not looked at)
Clean = |close - open| / (high - low) of 09:30-09:36, known at 09:36.
**Part P, use it per phase:** the least cleanness is 0, 0.3, 0.4 or 0.5 in challenges and, separately, on funded accounts. Where funded trades are filtered, all funded trades still have one size per file, so the size may go up a little: first file 0.9% (5x) or 1.4% (15.84x), second 0.8 or 1.1%, third 1.4 or 1.7%. 2016-23, seeds 701-702, registered checks (profit +5%, days, cash, first year, red).
**Part W, wait until it is clean:** on a messy morning look again at fixed later times, all outside the news windows: signal known at 09:38, 09:51, 10:06, 10:16, 10:31; enter at the first of them where the move since 09:30 is at least 0.5 (also 0.4, 0.6) clean, same stop, target 8 stops, flat 15:55. Priced from NQ 1-minute bars, stop before target inside one bar. Kill if these later trades average less than +0.20 stops (today's average) or have t < 1.5 on 2016-23, or are negative in one half.
**Then stage 2 as registered** on at most two versions, first look at 2024-26. Extra bar there because the threshold was found on 2016-23: clean minus messy trades must be positive in 2024-26 too.

**Amendment 1 results (2016-23):** Part W fails (later trades +0.02 to +0.15 stops, t at most 1.6, one half negative). Part P: the filter belongs on the funded account only (clean at least 0.5, or 0.4; every trade still taken in challenges): 16 of 100 pass, +19% to +32%.

## Stage 2, fixed before looking at 2024-26
Two versions, both: every trade in challenges; on funded accounts only when the opening move is at least 0.5 clean.
- **A:** funded sizes 1.4% (15.84x) until the first payout, 1.1%, 1.4%. (The 1.7% third file earned a little more but 1.2 x 1.7% is over the 2% daily limit, so it is not used.)
- **B:** today's sizes, 0.9% (5x), 0.8%, 1.4%.
Checks as registered (seeds 711-722; 57% / full / bad stops; slow and quick; both markets), plus days not higher. Extra: (1) clean minus messy raw result positive in 2024-26; (2) for information, the same split where the threshold was not found: NQ 2010-15 and ES, YM, RTY 2016-26, same entry, stop and target from futures bars; (3) stress: 5% of stops fill 20% worse. If A and B both pass, A is used if it earns at least 3% more than B in both markets, otherwise B.

## Stage 2 result (first look at 2024-26)
- **Raw split:** 2024-26 clean +0.532, messy -0.066 stops (t 2.9; 727 trades). NQ 2010-15 +0.322 / -0.090 (t 2.2). ES has the same sign in all three periods (t 2.5, 0.5, 1.3). YM and RTY mixed, 2024-26 the wrong way (t -1.5, -0.7): the effect is an NQ/ES one, not a law of every index. By year it fails in 2017 and 2023.
- **Account:** **A PASSES** slow and quick: +26.8 / +17.5% (slow), days 64 -> 59 / 60 -> 52, own cash not higher. B passes slow, misses quick by one day. A earns 6% / 5% more than B, so **A**.

## Amendment 2 (written before running)
**Placebo:** A with the clean/messy label shuffled across days (20 shuffles, same share skipped, same sizes). A must beat at least 19 of 20 in both markets, otherwise the gain comes from the sizes or from trading less, and A is not adopted.
**The other CFD firms** (settings in use, $10K and the size on the page): on funded accounts only clean mornings, funded risk x1, x1.25 or x1.5 (never above the daily limit / 1.2, or Finotive's 2% strike / 1.2; size caps unchanged). Stage 1 on 2016-23, $10K where it exists, seeds 721-722: the best profit among versions with days, own cash (typical and bad case), first year not worse, red at most +1 point, profit +5%. Stage 2 seeds 731-736, both sizes, both markets, slow and quick, 57%: the same checks (profit +5% at slow in both markets, not lower at quick; bad-case cash at most 2% higher); full edge and bad stops not lower than -1%.
**Bot v1.32:** `InpMinClean` (funded only). The MT5 replay must show the same decision as the rule on every day, and US100 bars must agree with the futures label on at least 85% of days with the clean-messy gap still positive.

## Results of amendment 2
- **Placebo:** the real label beats 20 of 20 shuffled ones in both markets (5,020 against 3,278 on average, best 4,016 / 5,538 against 3,786, best 5,240). Sizes and fewer trades alone would lose money against today.
- **Stress (information):** any threshold from 0.3 to 0.55 beats today in both markets (4,538-5,060 against 4,069; 5,351-5,977 against 4,655). If a quarter of the labels were random the gain falls to +10 / +11%; at half it is gone (0 / -7%). So the rule needs roughly half of the measured gap to be real.
- **Other firms, funded only on clean mornings, bigger size:** PASS at Venus (x1.5), WSFunded (x1.5), BrightFunded (x1.5), FTMO Swing (x1.5), AIFO (x1.5), Audacity (x1.25), at both sizes. Finotive 1-Phase x1.5 (+34 to +54%), Pro x1.25 (+21 to +25%), Blueberry Flex x1.5 and CMC x1.25 miss only on days (1 to 5 later). Blueberry Prime and FXIFY stop at stage 1 on days. These are the same trades as at FundingPips, so they are not independent proof of the rule.

## Amendment 3 (written before running), last one
For the four near misses, the same filter with **today's funded size (x1)**; for **FundingPips $100K** x1; and for the FTMO $10K settings file as it is (challenge 1.0%, pause 3%) with the filter and x1.5. Fresh seeds 761-772, stage-2 checks unchanged (days not higher, no tolerance). No further tries.

## Results of amendment 3 (`cfdagree_firms_follow`)
- **PASS:** Finotive 1-Phase Pro x1 (33,094 -> 38,503 / 35,695 -> 42,034, days 45 / 43) and the FTMO $10K file x1.5 (934 -> 1,518 / 1,165 -> 1,775, days 162 -> 147 / 157 -> 144).
- **FAIL:** Finotive 1-Phase at both sizes (one day later in 2024-26, slow), Blueberry Flex, CMC Direct, FundingPips $100K (only the full-edge profit in slow 2024-26). They keep their settings. No further tries.

## Bot v1.32 on MT5 (run 51766057996)
730 days, 346 traded, 0 mistakes, largest difference in cleanness 0.0006. US100 against futures: same label on 97.9% of 726 days (bar 85%); with the US100 label clean +0.658, messy -0.064 stops. **Both bars met: adopted.** Settings files, `CLEAN` in `scripts/firms_rules_20261225.py` and Jx's pages updated. The daily paper log (`scripts/forward_cfd.py`) records the clean value from now on; it equals the reference on 727 of 727 days since 2024.
