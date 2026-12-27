# PREREG CFDALL10 (2026-12-27): the calculated best rule at the ten other $10K accounts

**Question (Jx: "you tried this with all 10K accounts right?").** No: CFDBEST / CFDFEWFEES / CFDAFTER were FundingPips only. FundingPips gained at most 3-5% because its files had been searched deepest. The other ten had about 200 joint settings each (CFDFAIR), so more
may be left. CFDAFTER said other firms only after a pass at FundingPips; this is a new question with its own registration, asked by Jx.

**Accounts:** Finotive 1-Phase, Blueberry Prime, Blueberry Flex, WSFunded Ultra, BrightFunded, FXIFY Pay Later, FTMO Swing, AIFO 2-Step, CMC Direct, Audacity Ability One, all $10K, each with its present settings and simulator (COSTLIM=1).
**Calculation:** average-reward dynamic programming (dollars per calendar day over the whole loop) on the 2016-23 trades (57% edge + 1 point). State: phase, closed balance (0.2% steps, rounded down, never onto the failed step), clean / messy, working days to the request
date, profitable (Blueberry Prime 3, FXIFY 7, Audacity 2 as a stand-in for its 50% rule) or traded days (WSFunded 4) still needed, and whether the first payout (refund firms, FXIFY floor) or the paid reset (Blueberry) has been used. Action: size and target (2, 3, 4, 5, 6, 8 stops) or no trade.
A challenge trade closes at the pass level. Minimum challenge days, strikes and FXIFY's trailing floor before the first payout are not in the calculation; the simulator applies them all and is the judge.
**Size limits:** never above the largest risk the account's present settings already use in that phase, same leverage caps; funded trades below the start balance never above today's normal funded risk. So no new conduct question and nothing bigger after a loss than now.
**Arms, 6 per account:** a lost fee counted x1 or x2 in the calculation; used (a) only after the first payout, (b) in every challenge and after the first payout, (c) everywhere.
**Self-check before any verdict:** no idling: a replay of the calculation's own assumptions on random draws must give at least 85% of the calculated dollars a day; rule off = the plan to the cent.
**Stage 1** (2016-23, slow, seeds 1601-1602): `worse()` empty, profit not lower, and one of: profit >= +5%; mean first-payout day at least 3 sooner; mean own cash at least 5% lower. Pick per account: most profit.
**Stage 2** (seeds 1611-1614, both periods, slow and quick, edges 66 / full / bad): `worse()` empty and profit not lower in all four edge-66 cells, the stage 1 gain at least 3% profit (or 2 days, or 3% cash) on average over them; profit at full and bad not below -1%. With 60 arms some false picks are expected at stage 1; stage 2 has fresh seeds and
2024-26, which the calculation has not used. A pass is repeated identically, checked against the firm's rules, then goes into bot and files. One look per account.
**Known at the decision:** closed balance, 09:30-09:36 move, the account's own calendar and counters.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdall10_20261227 fit FIRM.. | iid | s1 FIRM.. | s2 FIRM ARM` -> `docs/jx_runs/cfdall10_*_20261227.txt`

## Correction 1 (written before any stage 1 run)
The first solutions gave replays 4% to 200% ABOVE the calculation. Cause: every lost fee was counted twice in the dollars-a-day figure (at the failure and again at the start). Fixed, solved again. The self-check now also has an upper limit: between 85% and 125% of the calculated figure.

## Correction 2 (after stage 1, Audacity only)
Audacity lost 94%: after two profitable days the calculation took the payout as ready, but the firm's 50% rule still blocked it, and in that state the rule had no trade: idle for good (a fault, not a verdict). Now the simulator's real 50% rule tells the calculation whether days are still needed. Same seeds, same bars, Audacity only; the code path is used by no other account.

## Results so far, and correction 3 (written before the rerun)
Blueberry Flex, stage 2: **FAIL, final** (2024-26 payout 12 days later, year 1 -3%, full edge -10%; the average +29% profit, -28% cash came from 2016-23). The other nine had no pick at stage 1, so their 2024-26 data is untouched.
At Finotive, CMC and Audacity the simulator gave 35% to 80% less than the calculation; at the others 10% to 20%. Three real rules were missing from the calculation (the simulator always had them): (i) the $15 transfer cost on a payout under $500, which punishes the many small payouts it chose;
(ii) Audacity's 50% rule: the state now carries the best day of the cycle in 1% steps instead of a count of profitable days; (iii) three profitable days in the challenge at Finotive and BrightFunded.
Rerun for the nine accounts (not Blueberry Flex): same arms, same bars, fresh seeds (stage 1: 1603-1604, stage 2: 1615-1618). The self-check replay has the same three rules. This is the last run whatever comes out.

## Correction 4 (Audacity only, before its rerun)
Audacity idled again (-94%): a traced account had a best day of 11.97%, above the 9% cap of the best-day steps and with a balance above the 18% top of the grid, so the calculation saw a payable account while the 50% rule blocked it. A void run, not a verdict. Steps now go to 18% and the grid to 38% (the largest possible day and twice that). Same seeds and bars. BrightFunded x1 b passed stage 1 and goes to stage 2.

## Result (final): FAIL at all ten
- Blueberry Flex x1 c: stage 2 FAIL (version 1 of the calculation). BrightFunded x1 b: stage 2 FAIL (slow +1.6% / +2.8%, quick -5.5% / -1.0% profit; mean own cash -10%). The other eight: no arm passes stage 1.
- Self-check after the corrections: replays 1% to 11% above the calculation at all accounts. Audacity needed correction 4 (its valid run: x2 c -3.1%, +24 to +32 days for arms c).
- Not covered: Blueberry Flex was not solved again with the $15 cost (one look per account); the calculation uses the slow calendar only, which is why BrightFunded's rule loses at the quick end.
