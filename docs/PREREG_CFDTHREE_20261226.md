# CFDTHREE: the $111 FundingPips $10K (3% daily limit) until the first payout (26 Dec 2026)

**Question (Jx):** the first payout still faster. CFDBEST showed the $77 account (2% daily limit) is at its limit; the daily limit is what holds each trade at about 1.7%. The same 1-Step Flex $10K with a 3% daily limit costs $111 (list) and is already used by the plan later on (file 4).
**Earlier:** CFDRULES2 tried it as the first purchase only, with 2.0 / 2.2 / 2.5% challenge risk, before the present funded sizes, request rules and corrected cost limits. New: it is also bought again after every failure until the first payout, with its own funded size.
**Arms:** bought as $111: first purchase only ("once") or every purchase until the first payout ("always"); challenge risk 2.0, 2.2, 2.4, 2.6% (cap 13.3x); funded risk until the first payout 1.4 (today), 1.7, 2.0, 2.4%. 32 arms. After the first payout the plan is unchanged. No size changes inside an account.
**Known at the decision:** purchase: whether a payout has been requested; everything else fixed.
**Stage 1** (2016-23, slow, seeds 1491-1492; `COSTLIM=1`, edge 66): goes on if the mean first-payout day is at least 3 days sooner, mean profit not lower, `cfdfair.worse()` empty. Pick: fewest mean days.
**Stage 2** (seeds 1501-1504, both pools, slow and quick, edges 66 / full / bad): the same in all edge-66 cells; profit at full and bad at most 1% lower.
An arm that is faster and earns no less but needs more own cash is not a pass; it is shown to Jx with its cash cost, as a choice, after the same stage 2 cells.
