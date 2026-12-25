# CFDFUND: funded size by balance until the first payout ($10K accounts), 25 Dec 2026

**Question (Jx: less own cash on the $10K accounts, profit not lower, first payout not later).** CFDSTATE changed the challenge. Own cash also grows each time a funded account is lost before it has paid. Does the size of the funded trades, by balance, save own cash?

**New?** One flat risk before the first payout, a pause and the smallest request were tuned before; CFDLEVER tested the size by cushion after payouts. The size by balance BEFORE the first payout, on clean mornings only, was not tested.

**Rule.** Until an account's first payout its risk is today's x (L below the start, M from the start to +2%, H from +2%), with L <= M <= H, so never more risk after a loss. L in .4/.6/.8/1, M in .8/1/1.25/1.5, H in 1/1.25/1.5/1.9. Highest risk: FundingPips 1.65%, Finotive 1.65%, Blueberry Flex 0.75%, WSFunded 2.4%, FTMO, AIFO, CMC 3.3%, Audacity 2.4% (3% daily limit), Blueberry Prime, BrightFunded, FXIFY 3.3%; the size limits stay. Messy mornings, pause, requests and everything after the first payout stay as adopted. Known at 09:36: balance, cleanness.

**Data, costs:** as CFDSTATE (Dukascopy US100 trade table, 57% edge plus 1 point worse, official slow times).

**Stage 1a** (2016-23, slow, seeds 961-962): all L/M/H triples at the eleven accounts against the adopted settings; the five with the lowest mean own cash among those with profit and typical days within 3% of today's go on. Kill-only.
**Stage 1b** (seeds 963-966): those five x challenge table (today's; plus the CFDSTATE tables that had at least 5% lower mean own cash and at most 10% more days there) x pause (today's; .02; .04). Pick: nothing worse (days typical and slow case, profit, year 1, red, own cash typical and 95%), mean own cash at least 5% lower, then the lowest mean own cash. None = FAIL.
**Stage 2** (seeds 967-978, both markets, slow and quick, 57%; full and bad edge for profit -1%): same PASS rule as CFDSTATE stage 2: nothing worse in any cell and mean own cash lower in every cell. No follow-up on a failure.

**Stage 1:** one pick, Audacity (funded x0.8 below the start, pause 4%, challenge table without messy mornings until half of the target): mean own cash -31%, 21 days faster. All others: no arm.

**Stage 2:** Audacity **FAIL**: own cash -18 to -25%, but the first payout 15 to 21 days later in 2024-26 and the profit up to 1.1% lower. CFDFUND closed, nothing adopted.
