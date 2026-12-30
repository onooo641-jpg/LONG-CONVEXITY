# REMIND (30 Dec 2026): the PC must tell Jx to click on the day the plan counts on

**Found while reading the PC tool:** plan C asks for a payout on the first allowed day (14 days after the first trade) from $100 of profit. The PC only says "PAYOUT READY" when the bot has paused, that is from +3%, and one evening later. Between +1% and +3% it says "Nothing to do". After a winning challenge trade it says "TARGET REACHED" only on the next trading evening, and it doesn't mention "Set Reward Cycle", without which FundingPips doesn't switch trading on (article 48636294148497).
So the backtest was right, but somebody who follows the PC would be slower than the backtest.

**Measured (description, no choice):** plan C against the same plan with late clicks, 2,000 histories a line, seeds 2831-2834, slow, all fees in: payouts asked only from +3%; every payout 1 / 3 / 7 days late; the funded account started 1 / 3 / 5 working days late.

**Fix (mechanical, no change to the trades):** `setup.ps1`
1. **PAYOUT DAY:** on a funded account, from 14 calendar days after the first trade since the last booking (deposit or payout), if the balance is at least 1% above the size: "ask now", with the amount. Before that day, if the bot is paused: the date to ask on.
2. **TARGET REACHED** right after the winning trade (balance at least 12% up on a challenge), with the steps: ID check, agreement, Set Reward Cycle > Bi-Weekly 80%, log in to MT5 the same day.
3. An order refused while FundingPips processes a payout (it allows no trades then) came out as "PROBLEM: an order was refused". Now it is part of the payout-day message and is forgotten once the payout is booked. Every other refused order stays a PROBLEM.
**Known at each message:** journal, balance and bookings on that PC. The dashboard's own "next request date" stays the authority.
**Pass:** all PC tests (`tests/ps/setup_mt5.ps1`, new checks for each case above and for the cases that must stay silent) on a Windows server with a real MT5.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.lateclicks_20261230` -> `docs/jx_runs/lateclicks_20261230.txt`

## Result of the measurement (30 Dec, before the fix; description only, written down before it ran, pushed together with it)
First-year average, 2016-23 / 2024-26, against the plan (2,570 / 3,604 on these draws):
| Late click | First-year money | First payout day |
|---|---|---|
| Every payout asked 1 day late | -2.3 / -2.5% | 64 -> 64 / 64 -> 64 |
| 3 days late | -5.5 / -5.6% | 64 -> 66 / 64 -> 65 |
| 7 days late | -12.7 / -9.3% | 64 -> 67 / 64 -> 67 |
| Payouts asked only from +3% | -0.1 / +1.8% | 64 -> 65 / 64 -> 64 |
| Funded account started 1 / 3 / 5 working days late | -2.1, -3.7, -6.0 / +2.0, +1.2, -1.0% | up to 6-7 days later |

So waiting for +3% costs nothing by itself; clicking late does. Repeat identical.

## Result of the fix (30 Dec): PASS
GitHub run 52728566566 (`auto_pc`, Windows server with a real MT5): both jobs green, `setup_mt5.ps1` ends "ALL OK" with the new checks for passing, the payout day, a payout made safe before the day, a refused order while the payout is processed, and the cases that must stay silent. `past_check` 52728566583 and `cmc_pc` 52728566692 (the two other ZIPs were rebuilt too) green as well. The full local suite passes.
The logins and bookings are simulated there. FundingPips' own dates and how it books a payout can only be seen on the real account.
