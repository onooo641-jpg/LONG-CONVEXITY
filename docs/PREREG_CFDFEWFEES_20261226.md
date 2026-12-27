# CFDFEWFEES: less own cash at the FundingPips $10K by passing with fewer failed challenges (26 Dec 2026)

**Question (Jx):** less capital for the one $77 FundingPips 1-Step Flex $10K, without less profit or a later first payout. Not from discounts (those are extra).
**New:** CFDSTATE changed the challenge size in four balance bands, CFDBEST optimised for days. Here the trade SIZE is fixed for the whole challenge (nothing bigger after a loss) and only the TARGET (or skipping the morning) depends on the closed balance (0.1% steps) and on whether the 09:30-09:36 move is clean. Funded settings are the plan's, unchanged. Used in every challenge.
**How:** exact dynamic programming on the 2016-23 trades (57% edge + 1 point): minimise days to the pass + L x fees. Size 1.2, 1.4, 1.55, 1.7%; L = 6, 15, 40 days a fee; targets 1, 1.5, 2, 3, 4, 5, 6, 8 stops or no trade. 12 arms.
**Known at the decision:** closed balance and the opening six minutes.
**Stage 1** (`COSTLIM=1`, 2016-23, slow, seeds 1541-1543): an arm goes on if mean own cash is at least 5% lower, mean profit not lower and `cfdfair.worse()` empty (typical and bad-case cash, days, slow case, year 1, losing first years). Pick: lowest mean own cash.
**Stage 2** (seeds 1551-1554, both pools, slow and quick, edges 66 / full / bad): the same in every edge-66 cell except that lower mean cash is enough (no 5%); profit at full and bad at most 1% lower. A pass is repeated and built into the bot. No second look.

**Result: FAIL at stage 1, PICK none.** 1.4-1.55%: mean own cash -18% to -26%, but 11-18 days later and profit -1.2% to -3.0%. 1.2%: worse still. 1.7% with calculated targets: no change. Closed.

## Rerun with the CFDAFTER corrections (27 Dec 2026): still FAIL, PICK none
1.4-1.55%: own cash -17% to -24%, 11-18 days later, profit -0.8% to -2.5%. 1.7% (L 6): +0.2%, own cash -0.6%: no real change. `docs/jx_runs/cfdfewfees_s1_20261227.txt`.
