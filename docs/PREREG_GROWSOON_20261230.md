# PREREG GROWSOON (30 Dec 2026): is waiting a full year needed?

**Question.** GROWNEXT passed: from day 365 a failed account is replaced by the largest Audacity 2-Step account ($25K 195, $50K 329, $100K 549) that leaves at least 8 x its price of the money received so far. The wait came from CFDSTEP (26 Dec), where growing at the same firm without a wait earned more but had a 2% to 12% lower typical first year. At Audacity the next account is worth more per dollar of fee, so the wait may not be needed. Declared: this is another look at the family "one account that grows from payouts"; the target firm and the price of a step are new.
**Rule.** As Audacity 2-Step F, but not before day D and only if at least M x the price is left. Arms: D = 0, 120, 240; M = 8, 16. Before $1,755 (M 16: $3,315) has been received nothing changes, so first payout and own cash cannot change.
**Known at the decision:** the day, money received and paid.
**Engine, prices, costs, histories:** `scripts/grownext_20261230.py`, unchanged (57% edge, 1 point worse, card and payout fees, $154 or two fees at the others).
**Baseline:** the adopted version (D 365, M 8); also $10K only.
**Stage 1** (2016-23, slow, seeds 2691-2694): average **and** middle after 1, 2 and 3 years not lower than the baseline, share below zero after 1 and 3 years not higher, average after 2 years at least +5%. The arm with the highest average after 2 years goes on. None = the wait stays.
**Stage 2** (seeds 2701-2704, 2016-23 and 2024-26, slow and quick): the same in all four cells. Full and bad edge (slow): average after 1, 2 and 3 years not lower. Payouts of the bigger accounts x0.7: average after 1, 2 and 3 years not lower than $10K only.
**Then** the same arm at the five other accounts where GROWNEXT passed (Audacity, AIFO, CMC, Blueberry Prime, BrightFunded), same limits, seeds 2701-2704.
A pass is repeated identically. A failure is closed: no other D or M.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.grownext_20261230 soon1 | soon2 ARM | soonrest ARM`

## Result (30 Dec 2026, `docs/jx_runs/growsoon_s1_20261230.txt`): FAIL at stage 1, the wait of a year stays
Plan C, 2016-23, slow, 1,000 histories. Adopted version (day 365, M 8): average after 1 / 2 / 3 years 2,818 / 23,087 / 59,729, middle 2,702 / 10,246 / 52,138.
- **No wait, M 8:** average 4,520 / 27,859 / 63,963 (+60% / +21% / +7%), but the **middle first year falls to 2,084 (-23%)**. Day 120 the same, day 240: 3,938 / 27,460 / 64,059, middle first year 2,160.
- **M 16:** lower after 2 and 3 years at every start day.
- So the effect found in CFDSTEP at the same firm is there at Audacity too: part of the first payouts goes into a bigger account that hasn't paid back by the end of the first year. Share below zero unchanged (27.4%). Closed: no other D or M.
