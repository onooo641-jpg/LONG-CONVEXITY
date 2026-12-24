# CFDPAIR (24 Dec 2026): three more ways to make a small start pay (Jx: "Keep finding more ways to improve profit with less capital")

None of these was tested before (checked: staggered start dates, copies, spread-out sizes, buying order, unlock limit and first-account risk were). Base = adopted small-start plan with the leftover rule. 200 shuffled 2-year histories, spreads +1 point.

## Part A: buy the retry early
Before the first payout the plan waits until a FundingPips challenge is lost (-12%) before buying the next one. A challenge far under water rarely passes but still takes weeks to end.
**Rule Ox:** once the newest challenge has touched -x% (known the same day), buy the next one the following day if cash covers it (largest size as in the plan); the old one keeps running. At most 3 open. x in {4, 6, 8}. After the first payout: the present plan.
Allowed: FundingPips lets one person hold several accounts up to $400K. Accounts take the same trades at different balances.

## Part B: how many Lucid accounts, and when (information for Jx's own choice, no adoption)
Lucid second (after the first payout) helped in 2024-26 and was slightly riskier in 2016-23 (CFDDUO). CrossTrade's $49 a month is per person, so accounts 2 to 5 add no fixed cost.
Plans: N = 1, 2, 3, 5 accounts at the first payout (only if cash minus their first fees and $49 stays >= 2x the open accounts' fees), and 1+4 (one at the first payout, four more once cash is at least $5,000). Accounts bought together move together, incl. Lucid's move-to-live event.
Reported on both pools, seeds 1 and 2.

## Part C: a different entry time on the second and later accounts (stage 1, kill only)
All CFD accounts take the 09:35 trade, so they fail together. Candidate: accounts 2+ enter the same rule at 09:40, 09:45, 09:50, 10:00 or 10:15 (stop and target rule unchanged), **and only when the direction equals the 09:35 trade's** (known by then), so own accounts are never opposite.
Stage 1 on 1-minute NQ bars, 2016-23, cost 0.0075% of price + 1 point: a time survives if its mean result per trade (in stops) is at least 80% of the 09:35 trade's on the same bars and the correlation of daily results is at most 0.7. 2024-26 shown only. If none survives: dead.
If one survives: a separate addendum before any account test.

## Choice and adoption (Part A)
Per start ($500, $1,000, $1,500, $3,000, $5,000) on 2016-23, seed 1: lowest big-loss share among rules whose median first year is not below the present plan's. Adopt if on 2024-26 seed 1 and both pools with seed 2 big loss is never higher and the median first year never lower,
and on average big loss falls at least 3 points or the first year rises at least 10%. A passed rule is re-run.

## Results A and C stage 1 (24 Dec)
- **A: dead.** On 2016-23 only O6 at $3,000 was chosen (big loss equal, first year +29%); on 2024-26 it raises big loss 8 -> 10%. At every other start the present plan had the lowest big loss. Buying early spends the same cash faster. No second seed (failed).
- **C stage 1:** on 2016-23 09:45 (mean +0.111 stops a trade, correlation 0.58) and 09:50 (+0.062, 0.49) survive; 09:40, 10:00 and 10:15 die. Seen already: on 2024-26 09:45 makes +0.063 (32% of 09:35) and 09:50 -0.022, so the average edge does not hold up.
  A second trade can still help by failing on other days, so the pre-registered next step is run.

## Addendum C2 (written before running): accounts 2+ enter at 09:45
Time fixed now: 09:45 (highest mean of the two survivors on the choosing pool). FundingPips (first account) stays at 09:35. Trades from 1-minute NQ bars, only on days when its direction equals the 09:35 trade's; target order needs 1 point beyond, best price less 1 point, all other costs as the plan.
Because the plan's own 2024-26 trades come from ticks, the comparison is against a **control: the same accounts taking the 09:35 trade from the same 1-minute bars**.
Plans: V-all (FXIFY, Finotive, Blueberry at 09:45), V-alt (FXIFY and Blueberry at 09:45, Finotive at 09:35 from bars). Choice per start on 2016-23 seed 1 against the control and adoption as in Part A, with the control in place of the present plan. A pass is only provisional until checked on ticks.

### Results C2: fail
`docs/jx_runs/cfdpair_C2_20261224.txt`, one seed (failed, no second). Control = same accounts on the 09:35 trade from the same 1-minute bars; it is richer than the tick-based plan, so only compare within the bars.
On 2016-23 "all at 09:45" is best at every start (big loss at $1,000: 41 -> 33%, first year 5.7K -> 13.6K). On 2024-26 big loss is about the same (29 -> 28% at $1,000; worse at $500, 26 -> 30%) and the first year halves (23.8K -> 11.5K at $1,000; 40.0K -> 20.5K at $3,000). Not adopted.
A mix (only FXIFY and Blueberry at 09:45) loses 16-19% of the first year at $1,000 to $5,000 in 2024-26.

### Results B: one Lucid account first; more only from about $5,000
`docs/jx_runs/cfdpair_B_20261224.txt` (N = 1 reproduces CFDDUO). Mean of two seeds, 2024-26, big loss / first year at $1,000, $1,500, $3,000, $5,000: none 31% 13.2K, 18% 23.1K, 8% 30.6K, 4% 45.3K; one 28% 25.3K, 16% 33.8K, 6% 37.6K, 3% 52.3K;
two 33% 20.6K, 19% 37.9K, 10% 43.5K, 3% 58.7K; five 43% 10.1K, 31% 31.2K, 17% 49.3K, 6% 70.5K; one then four more at $5,000 cash 31% 26.8K, 20% 40.3K, 11% 48.7K, 6% 70.0K. On 2016-23 every extra account raises big loss (at $3,000: 12, 13, 16, 23, 19%). Information for Jx, not adopted.
