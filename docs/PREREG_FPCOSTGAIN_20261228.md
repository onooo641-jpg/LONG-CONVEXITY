# FPCOSTGAIN (28 Dec 2026): what the lower measured cost at FundingPips is worth
**Question (Jx):** how much is the gain? Information only: no setting, no plan and no table figure changes, whatever comes out.
- **Measured** (`docs/jx_runs/past_prices_20261228.txt`, 45 mornings): average spread 1.12 points plus stop slip averaged over all trades 0.92 = 2.04 points at an average price of 27,403.
- **Charged in the model:** spread 0.0075% of the price plus 1 point at price 29,919, both scaling with the price = 2.97 points at 27,403.
- **Run:** FundingPips $10K, `cost` of `scripts/cfdhidden_20261226.py` with the per-trade cost changed by (2.04 - 2.97) x 29,919 / 27,403 = -1.02 points, against 0 change (must give 5,294 / 5,783), same six seeds, both periods.
- **Known when:** the cost is a constant; no trade is chosen with it.
- **Limits:** 45 mornings of past prices, not real orders; fill delay is not in it.
