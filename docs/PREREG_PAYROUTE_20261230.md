# PAYROUTE (30 Dec 2026): what a cheaper and a faster payout route is worth in the first year, all eleven $10K accounts

**Question (Jx: more profit, faster payout, less own cash in the first year).** The tables take $10 + 2% off every payout (Rise's price list) and let the money arrive at each firm's slowest official time. FundingPips sends crypto or card for payouts under $500; its page says processing 1 to 3 working days, then 1 to 2 more until the money shows in the wallet or bank. Which part is worth choosing for?
**Description only, no pass or fail, no setting changes.** Same program, seeds (2791-2794), histories (2,000 per cell) and own money as the dashboard's first-year table (`nexttry_ten_20261230`): the ten others with FundingPips as the second try, plan C with $154. 57% edge, slow times except where stated.
**Arms:** as counted; cost $5 + 1% (crypto to a licensed exchange, my estimate); no cost at all; money there at the firm's quickest official time (only the last step, approval stays slow); $5 + 1% and quickest together.
**Check:** the first arm must equal the dashboard's table.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.payroute_20261230` -> `docs/jx_runs/payroute_20261230.txt`
