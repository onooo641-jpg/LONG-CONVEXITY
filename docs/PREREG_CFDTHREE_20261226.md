# CFDTHREE: the $111 FundingPips $10K (3% daily limit) until the first payout (26 Dec 2026)

**Question (Jx):** the first payout still faster. CFDBEST showed the $77 account (2% daily limit) is at its limit; the daily limit is what holds each trade at about 1.7%. The same 1-Step Flex $10K with a 3% daily limit costs $111 (list) and is already used by the plan later on (file 4).
**Earlier:** CFDRULES2 tried it as the first purchase only, with 2.0 / 2.2 / 2.5% challenge risk, before the present funded sizes, request rules and corrected cost limits. New: it is also bought again after every failure until the first payout, with its own funded size.
**Arms:** bought as $111: first purchase only ("once") or every purchase until the first payout ("always"); challenge risk 2.0, 2.2, 2.4, 2.6% (cap 13.3x); funded risk until the first payout 1.4 (today), 1.7, 2.0, 2.4%. 32 arms. After the first payout the plan is unchanged. No size changes inside an account.
**Known at the decision:** purchase: whether a payout has been requested; everything else fixed.
**Stage 1** (2016-23, slow, seeds 1491-1492; `COSTLIM=1`, edge 66): goes on if the mean first-payout day is at least 3 days sooner, mean profit not lower, `cfdfair.worse()` empty. Pick: fewest mean days.
**Stage 2** (seeds 1501-1504, both pools, slow and quick, edges 66 / full / bad): the same in all edge-66 cells; profit at full and bad at most 1% lower.
An arm that is faster and earns no less but needs more own cash is not a pass; it is shown to Jx with its cash cost, as a choice, after the same stage 2 cells.

## Stage 1 result: PICK none
No arm is sooner (best -0.4 days). Bought as $111 until the first payout it earns 4% to 7% more, with typical own cash about $60 higher.

## Part B (written before running): the calculated best rule (CFDBEST) on the $111 account
Why: the calculated rules were 8-15 days sooner but cost 3-5% of profit; the $111 account earns about that much more.
Exact programming as in CFDBEST with the 3% daily limit, cap 13.3x, sizes 0, 0.5, 0.8, 1.0, 1.4, 1.7, 2.0, 2.4, 2.6%, targets 2, 3, 4, 5, 6, 8; price of a fee L = 0, 4, 8, 14 days, value of 1% payout M = 0, 2, 4 days. Bought as $111 until the first payout; after it: today's plan.
Stage 1 seeds 1511-1512 and stage 2 seeds 1521-1524 with the bars above. **Because the $111 price alone lifts typical own cash, a second line is fixed now:** an arm that fails ONLY on own cash (typical, bad case, mean), is at least 7 days sooner on average, and has profit, year 1 and losing first years not worse, is taken through the same stage 2 and, if it holds there, shown to Jx as a paid choice ("costs $X more cash, Y days sooner"), never as a pass. No further version.

## Part B, stage 1 result: PICK none, paid choice none
Eight arms are 13-18 days sooner on average (typical day 43-45 against 53) with 1-2% more profit, but own cash is higher (typical $209 against $149) and losing first years are 3.5-5.8% against 2.8%. They also raise the size after losses, which the standing rules exclude. FAIL, closed as a search.

## Information run for Jx's decision (written before running; one version, nothing chosen from it, never a pass)
What made those arms fast, with fixed sizes and nothing bigger after a loss: the $111 account until the first payout; every challenge trade 2.4% (cap 13.3x); funded trades 0.8% every morning, each closed as soon as the balance reaches the 1% needed for a payout (at most 8 stops), then no trades until the request date. After the first request: today's plan. Seeds 1531-1534, both pools, slow and quick, edges 66 / full / bad. Known at the decision: closed balance and the request date.
Shown to Jx with its cash cost whatever the outcome.

**Result of the information run (`cfdthreeb_info`, `cfdthreeb_even`):** typical day 35-43 against 46-56, 12-17 days sooner on average, profit +1.2% to +3.5% in all 12 cells; typical own cash $209 against $145-149, first payout $68, losing first years up to 4.1% against 1.8%. Payouts cover all fees later: typical day 65-85 against 50-58; average money after fees is behind until about day 90, then ahead. Not adopted; shown to Jx as a choice.

## Part B rerun with the CFDAFTER corrections (27 Dec 2026): PICK none, paid choice none
Fast arms: typical day 39-42 against 53, profit +0.6% to +1.7%, own cash $209 against $149, losing first years 3.8-5.2% against 2.8%. Closest: L 8 M 4, +5.0% profit, 3.5 days sooner on average, first payout $595, but own cash $209 / $737 against $149 / $583. `docs/jx_runs/cfdthreeb_s1_20261227.txt`. The information run used fixed sizes and is not affected.
