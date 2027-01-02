# OVERLAP (2 Jan 2027): the second $77 try starts while the first one is still running

**Question (Jx: "I found no way to get paid sooner or to need less than $154. There probably is").** When the first try fails, 40 to 45 days are lost before the second one starts (`scripts/wheredays_20270102.py parts`). Can the second try start earlier for the same two fees, without a lower chance or less money?
**New?** CFDDROP dropped the losing account; CFDRELAY, CFDALIVE and CFDORDER bought a second account only from payouts; PAYLATER part B used another firm's $5 challenge. Two of Jx's own tries side by side was never tested.
**Rules:** FundingPips allows several own accounts with the same trades in the same direction ($400K in total). "Churning and burning accounts is not allowed" stays a risk in any case.

**Rule.** Plan C. The second account ($77, no reset discount) is bought from own money on the first trading day on which the first challenge's closed balance is at or below -x% of the account, or after n calendar days in the challenge. Both take the same trades with plan C's sizes. Own money never pays a third account; after the first payout plan C's rules, one account at a time again: a second account that is alive goes on, one that fails is not replaced while the other is alive.
**Known at the decision:** closed balance and date.
**Arms:** x = 3, 4.5, 6, 8, 10; n = 15, 30, 45. Control: never early = plan C without the reset discount (must be identical).

**What to expect (reasoning, before the run):** the two accounts win and lose the same mornings, so the second one shares the first one's last losses. The chance that at least one is paid must be lower than with two tries one after the other; the question is only by how much, and what the days and the second funded account give.
**Stage 1, kill only** (2016-23, slow, seeds 3195-3198, 500 each, today = plan C with its reset discount): goes on if the share paid within a year is at most 0.5 points lower, first-year average not lower, average payout day at least 3 days sooner. **Stage 2** (fresh seeds 3199-3206, both markets, slow and quick): share paid, average and typical money, losing years not worse, day sooner in every cell, own cash at most $154.

**Correction of the first stage 1 run (same seeds):** the program stopped every history at $154.50 of own money, but two full fees with the card cost are $157.85 (the second one is no reset, so no 12% off). So it had cut off the second account and its figures mean nothing. The early arms now may use $158.50; with a 20% code on the first try the real most is $142.

## Result (2 Jan 2027): FAIL at stage 1, all 8 arms
Check: never early = plan C without the reset discount, 0 of 240 histories differ; early at -6% changes 160 of 240.
| Second try starts | Paid within a year | Average day of the paid | First year, average / typical | Losing years |
|---|---|---|---|---|
| today: after the first has failed | 72.2% | 75.5 | 2,941 / 2,724 | 29.0% |
| at -3% | 59.4% | 62.2 | 2,744 / 2,047 | 41.9% |
| at -6% | 66.8% | 66.7 | 2,837 / 2,495 | 34.7% |
| at -10% | 70.9% | 72.5 | 2,856 / 2,639 | 30.2% |
| after 45 days | 68.8% | 70.4 | 2,955 / 2,742 | 32.2% |
3 to 13 days sooner, but 1.3 to 12.8 points fewer years with a payout in every arm: both accounts take the same trades, so they fail together. Two tries one after the other are two separate chances, side by side they are less than two. Closed. Output: `docs/jx_runs/overlap_s1_20270102.txt`.
