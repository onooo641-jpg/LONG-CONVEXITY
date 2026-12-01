# PREREG #822 (2026-12-01): a prop portfolio of different strategies, one per account

## Question
Prop income grows with the number of accounts, and the limit is how many fail together: five accounts on the same trades
needed $19.5K cash on hand at Lucid (L5-NQ, `docs/jx_runs/marketmix_corrected_20261126.txt`).

Do accounts that each run a **different** strategy make more per dollar of cash on hand than the same number of accounts on
the friend's strategy?
- The strategies are the repo's own pre-registered NQ models, with frozen published defaults (`strategies/registry.py` plus
  `strategies/or5_retest.py`).
- These are Jx's own strategies. They avoid both the shared-strategy bans and Topstep's "same strategy simultaneously" clause
  when the friend trades too.
- Each lost money on its own capital (CANDIDATES #1–#11). The prop rules may still pay them: coin flips are paid at Lucid
  (+$21.5K median).

## Data
- NQ 1-minute and 5-minute bars, 2016-01-01 to 2026-10-29 (`D.load`).
- Candidate strategies (8), defaults unchanged: po3_judas, silver_bullet, turtle_soup, ob_retest, breaker_retest,
  ote_retracement, sfp_reversal, or5_retest.
- Baseline: the friend's orders (`ideas_orders_NQ.parquet`).
- Execution: `simulate(..., BacktestConfig(risk_per_trade_usd=900))`, filled trades only.

## Products (as in prop search 3 / market mix corrected)
- **LucidFlex 50K DLL ON:** EOD drawdown, $80.50, $1,200 daily cap applied to trade P&L.
- **Topstep 50K Consistency:** real-time loss limit.
- Recycle policy, costs and the coin flip (200 runs, seed 1, `radar_price.flip`) are exactly
  `scripts/marketmix_corrected_20261126.single`.

## Decision-time table
| Decision | Input | Known when |
|---|---|---|
| Entry and exit of each strategy | its own frozen rules on bars closed so far | at the signal bar's close (engine `valid_from`) |
| Anti-hedge across Jx's accounts | positions open in Jx's other accounts at the entry minute; an entry opposite to any open position is skipped. Earlier entry wins; ties go in the fixed order above, the friend's strategy first | at the entry minute |
| Strategy selection for the portfolio | SEARCH window only (2016-01 to 2020-12): Lucid recycle net > 0 **and** coin-flip median > 0 on that window | 2020-12-31 |
| Account restarts and payouts | recycle model, day by day | as they happen |

No trade is dropped or kept because of a later outcome. The selection is fixed before any 2021+ data is scored.

## Windows
- SEARCH 2016-01 to 2020-12: selection.
- VALIDATE 2021-01 to 2023-12.
- HOLDOUT 2024-01 to 2026-10.
- Judged on VALIDATE + HOLDOUT together, with HOLDOUT also reported alone.

## Outputs
1. **Per strategy and product, on each window:**
   - real net, worst dip, coin-flip median and share positive;
   - trades per year;
   - correlation of monthly account cash flow with the friend's strategy.
2. **Portfolios on Lucid,** one account per strategy, anti-hedge filter on, using `daily_from_recycle` and `stats` from
   `scripts/portfolio_20261120.py`:
   - **P-own:** the selected own strategies only;
   - **P-mix:** the friend's strategy plus the selected own strategies;
   - **B-k:** k accounts all on the friend's strategy (k = the account count of P-own), identical trades.
3. The same three on Topstep, for information.

## PASS (#822) needs all of these, for P-own on Lucid, 2021-01 to 2026-10
- at least 3 strategies selected;
- net ≥ $10,000/yr;
- cash on hand ≤ $15,000;
- HOLDOUT net > 0;
- net per dollar of cash on hand ≥ that of B-k over the same window.

**P-mix is reported, not judged.** If P-own passes, the next step is a forward dry run on the bridge, one engine per strategy,
with the hedge registry on, before any money.

## Re-run
Run once more and confirm identical output. Add ledger rows (FIGURES_LEDGER) and a CANDIDATES row #822.

```
uv run python -m scripts.own_portfolio_822_20261201 | tee docs/jx_runs/own_portfolio_822_20261201.txt
```
