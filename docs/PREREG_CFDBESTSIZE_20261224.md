# CFDBESTSIZE (24 Dec 2026): which account size has the best ROI at each CFD firm

Question (Jx): each firm's best size with the best ROI.

- **Data / rule:** the runs of `scripts/allfirms_20261223.py` unchanged (same bot settings, 200 shuffled histories per market). All rules are percentages, so the trades and dates are the same at every size.
  Only money changes: payouts scale with size, each fee becomes that size's list price (no codes), payouts under $500 cost $15 (assumption), a payout under the firm's dollar minimum (WSFunded $100) counts as $0.
- **Prices:** firms' own pages where saved (FTMO, FXIFY, AIFO, CMC, Audacity, Blueberry resets page), otherwise Prop Firm Match / Velotrade list prices (Finotive, WSFunded, BrightFunded). FTMO and BrightFunded: euro x 1.1. Venus: only the 100K price is known, so no choice there.
- **Best size** = highest profit / all fees paid, 2024-26, quoted spreads; tie (within 1% of the best ratio): the smaller size. Reported next to it: profit / own cash needed, and the 10K size.
- **Known at each decision:** the size is chosen at purchase from the price list. No trade is chosen or dropped.
- **Check:** the published size must reproduce the published average, fees and cash.
- Descriptive: no pass or fail, the buying plan does not change. Not covered: whether a firm limits US100 lots at 200K.
