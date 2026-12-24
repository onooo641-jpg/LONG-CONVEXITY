# CFDLESS (24 Dec 2026): less starting cash, nothing lower

Jx: "find a way to decrease capital but same profit or higher never lower or reduced". A smaller start replaces a bigger one only if no figure is worse.
**Present plan** (reference) = CFDMORE: first account FundingPips 10K below $1,000, 50K from $1,000, 100K from $5,000 (smaller if the cash does not cover it), then the 1/3 size step, Lucid from $2,000, four more firms from $20,000 cash. List prices, +1 point.
**New first-stage rule** (every purchase before the first payout): FundingPips at the largest size whose fee is at most **cash / n**, n = 1.5 / 2 / 3 (the 10K if the cash covers only that); **top**: 100K only from $5,000 cash as now, or whenever its fee fits (also in the later 1/3 step);
**ticket**: none, or additionally one FXIFY $5 challenge whose activation is at most a third of the cash. 12 rules.
Starts $350, 500, 600, 750, 1,000, 1,250, 1,500, 2,000, 2,500, 3,000, 5,000. Known at each purchase: own cash, open accounts, payouts received.
**Figures compared, per market:** median profit after one year and after two years, the unlucky two-year profit (1 in 5), the median two-year profit if every firm stops at $25,000, and big loss (down more than half of the own start).
**Choice** on 2016-23, seeds 1 and 2 (mean), for each reference start R = $1,000, 1,500, 3,000, 5,000: the smallest start below R that has a rule with all four profit figures at least 5% better than R's (or simply better where R's is negative) and big loss not above R's. Among rules at that start: highest median two-year profit.
**Adopted** for R if on 2024-26 seeds 1-2, and on fresh shuffles (seeds 3-4) of both markets, no figure is worse than R's (zero tolerance). Adopted results are repeated once.
Also shown, information: the best rule at the same start (R's own size), as a possible improvement without less cash.

## Result (24 Dec, `docs/jx_runs/cfdless_20261224.txt`): FAIL at every reference start
On 2016-23 no smaller start had a rule that was at least as good on every figure. The nearest ($3,000 with n = 3 against $5,000) loses 25% of the first year and half of the unlucky case. The first-account size is not the way to need less cash. 2024-26 was not needed.

## Addendum P (written after that, before running): how much of the start is really used?
The present plan holds most of the start back as a reserve. **Pay as you go** = the same decisions with the reserve kept in the own bank account and paid in only when a purchase needs it. Profit is then identical by construction; nothing is chosen or optimised.
Measured per start, both markets, seeds 1-4: out of pocket = the most the plan ever has below its start (start minus the lowest cash): typical, 4 in 5, 19 in 20, and the share of histories in which only the first account's fee is ever paid. The reserve must still exist: the bad cases use it.

**Addendum P result (`docs/jx_runs/cfdless_pocket_20261224.txt`, a measurement, nothing chosen):** most own money ever paid in, typical / 4 in 5, 2024-26 and 2016-23: $1,000 start 706 / 961 and 766 / 961; $1,500 706 / 1,412 and 1,059 / 1,412; $3,000 756 / 1,783 and 1,077 / 2,471; $5,000 1,332 / 2,664 and 1,998 / 3,753.
Only the first fee is ever paid in 26-33% (2024-26) and 19-26% (2016-23) of histories from $1,000 up. The bad cases use the whole start, so the reserve must exist.
