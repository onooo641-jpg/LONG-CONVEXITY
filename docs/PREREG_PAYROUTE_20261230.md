# PAYROUTE (30 Dec 2026): what a cheaper and a faster payout route is worth in the first year, all eleven $10K accounts

**Question (Jx: more profit, faster payout, less own cash in the first year).** The tables take $10 + 2% off every payout (Rise's price list) and let the money arrive at each firm's slowest official time. FundingPips sends crypto or card for payouts under $500; its page says processing 1 to 3 working days, then 1 to 2 more until the money shows in the wallet or bank. Which part is worth choosing for?
**Description only, no pass or fail, no setting changes.** Same program, seeds (2791-2794), histories (2,000 per cell) and own money as the dashboard's first-year table (`nexttry_ten_20261230`): the ten others with FundingPips as the second try, plan C with $154. 57% edge, slow times except where stated.
**Arms:** as counted; cost $5 + 1% (crypto to a licensed exchange, my estimate); no cost at all; money there at the firm's quickest official time, counted from the request (trading still stops as long as the slowest processing takes); $5 + 1% and quickest together.
**Check:** the first arm must equal the dashboard's table.
**Correction after the first run (30 Dec):** the waiting days in the simulators count from the **request**, not from the approval as my first labels said. FundingPips' 5 days are 3 for processing + 2 until crypto or bank money shows, so they already are crypto's slowest official time; the normal card may take 3 + 5 = 8. Two arms added for choices that are really ours: FundingPips by normal card at its slowest (8), and AIFO paid in crypto at its slowest (3 instead of 6: its bank transfers take 2 to 3 days more, and the payout method must be the purchase method).

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.payroute_20261230` -> `docs/jx_runs/payroute_20261230.txt`

## Part 2 (PLANLINE, 30 Dec): one fee basis for the first-year table
Found while writing this up: on the dashboard's first-year table of 30 December the ten other accounts are after card and payout fees, but the plan's own line ($2,829 / $3,907) was copied from the main table, which is before them. Description only: the plan's line from the same program and random histories (2791-2794), and all eleven again with 8,000 new histories per market (seeds 2855-2862, 1,000 each), so that a small gap between two firms can be judged. The question it must answer: does starting at FundingPips still earn the most in the first year on one basis? No setting change.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.planline_20261230` -> `docs/jx_runs/planline_20261230.txt`

## Part 3 (BANKONLY, 30 Dec): waiting for $500, so that no crypto is needed
Why: bank transfer and Rise start at $500 at FundingPips. Below that only card (selected regions, Malaysia not confirmed) and crypto on ERC20. No source confirms that an exchange registered in Malaysia takes USDT or USDC on ERC20, and they disagree whether either can be sold for ringgit there at all. If neither works for Jx, the way out is to let the profit grow to $625 (80% = $500).
Description only, a choice for Jx; the plan does not change. Plan C, $154, same costs ($10 + 2%) and random histories in every line (seeds 2863-2866, 1,000 each per market), 57% edge, slowest times. Arms: the plan; every payout only from $625 of profit, with the bot's pause at +3% as today (it trades on after the due date) and at +6.25%; only the later ones; only the first one. The threshold is read from the balance on the day itself. Known limit: the present bot stops opening trades at +3% until the payout, so waiting for $625 needs the pause at 6.25 in the settings file.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.bankonly_20261230` -> `docs/jx_runs/bankonly_20261230.txt`

## Results (30 Dec 2026, all three repeated with identical output)
**Payout route, first year, 2016-23 / 2024-26:**
| Plan C | First year | Typical day of the first payout |
|---|---|---|
| as counted, $10 + 2%, 5 working days | 2,815 / 3,736 | 64 / 64 |
| $5 + 1% | +2.8 / +2.5% | 64 / 64 |
| no cost | +5.2 / +4.5% | 64 / 64 |
| 2 working days | +2.1 / +1.3% | 59 / 59 |
| $5 + 1% and 2 working days | +4.9 / +3.9% | 59 / 59 |
| normal card at its slowest, 8 working days | -2.1 / -1.6% | 67 / 67 |

The ten others with FundingPips second: $5 + 1% +2.2 to +3.4%, quickest arrival +1.1 to +2.7% and 3 to 6 days sooner, Blueberry (14 working days at the slowest) +3.8 to +9.6% and 8 to 11 days. The first arm equals the dashboard's table at all ten.
**One fee basis (PLANLINE):** the plan's line there must read 2,815 / 3,736, paid by day 90 53 / 62%, within a year 73 / 87%, below zero 28 / 14%. With 8,000 new histories per market FundingPips twice makes 2,764 / 3,724 (+-30) with $154, AIFO first 2,655 / 3,776 (+-39) with $170 and 8 points less chance, CMC first 2,740 / 3,535 with $242, all others less. FundingPips first stays the best start: most in 2016-23, level with AIFO in 2024-26, least own money.
**Waiting for $500 (BANKONLY):** every payout, with the bot's pause at 6.25%: +0.6 / +1.1% in the first year on average, first payout day 64 -> 72 / 77, $471 -> $692 / $457 -> $678, paid within a year 72.0 -> 66.5 / 87.6 -> 83.8%, below zero 30 -> 34 / 13 -> 16%. Only the later ones, pause 6.25% after the first payout: +1.2 / +1.7% on average (noise 0.6), typical year -2.8 / +0.4%, everything about the first payout unchanged. So the average money hardly depends on it; what waiting costs is chance and days for the first payout. Not a new setting for the plan: smallest request and pause were searched before and are closed.
(Two mistakes of mine in the first run of this part, found by an odd figure and fixed before anything was used: the $111 account has its own smallest request, which had stayed at $100, so 6 to 7% of the payouts were still under $500; and one line with the pause at 6.25% only after the first payout was added.)
