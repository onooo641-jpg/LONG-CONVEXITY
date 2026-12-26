# CFDZERO (26 Dec 2026): FundingPips $10K if the trading edge is gone (diagnostic, no settings change)

Jx: is it luck, will the edge still be there, what if it suddenly turns?
- **Data:** the present FundingPips $10K account (COSTLIM=1, slow), 2016-23 and 2024-26, seeds 451-454. Trade table at 57% of the edge.
- **Rule:** winners (result and best price) are shrunk until the average trade after costs is exactly 0, -0.05 or -0.10 stops, separately for clean and messy mornings and for both periods, so that no filter keeps an edge.
- **Shown:** profit a year, first payout day, own cash, losing first years, and the share of histories whose first payout has not come before $385, $539 or $693 of fees are spent.
- **Known at each decision:** as in the live plan. Nothing is chosen from this run.
Command: `COSTLIM=1 uv run python -m scripts.cfdzero_20261226`
