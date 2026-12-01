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

## Addendum A (2026-12-01, after the registered run printed PASS, before any replay): the executable replay gate
The registered run took orders from each strategy's full-history generator. The standing rule says no idea is PASS until a
program that sees only what was knowable has reproduced its trades. **So #822's PASS is provisional until this gate is
passed.**

**Replay:**
- 80 random trading days per selected strategy, 2016–26, seed 1, from `scripts/replay_822_20261201.py`.
- For each day, step every 5 minutes from 06:55 to 16:00 ET.
- At each step, run the strategy on the 5-minute bars **closed by then** (lookback 5 calendar days), and keep the orders for
  that day whose `valid_from` ≤ now. The first version of each order seen is what a live bot would have sent.
- Compare with the orders the same generator gives for that day with the whole day available (same 5-day lookback).

**Per-day classes:**
- **identical:** the same set of (`valid_from`, side, entry, stop, target), prices within 1e-6;
- **differs:** any order missing, extra or changed. That means a look-ahead or a repaint.

**Gate:** each selected strategy has ≥ 98% of its days identical. A strategy that fails is removed from P-own, and the
registered P-own checks are re-run without it. #822 stays PASS only if they still hold.

## Results (2026-12-01)
- **Registered run** (`docs/jx_runs/own_portfolio_822_20261201.txt`, re-run identical):
  - 6 strategies were selected on SEARCH.
  - P-own on Lucid, 2021–26: $16,669/yr with $2,883 cash on hand. All five checks passed.
  - or5_retest produced no fills: its entry sits above the close and needs its own execution settings. It was not selected, so
    the result is unaffected. Noted, not fixed.
- **Replay gate (addendum A)** (`docs/jx_runs/replay_822_20261201.txt`):
  - silver_bullet, turtle_soup, ob_retest, breaker_retest and sfp_reversal: **100% of 80 days identical**.
  - **ote_retracement: 21%.** It re-dates its setup as bars arrive (repaints), so it is removed.
- **Checks re-run without it** (`docs/jx_runs/own_portfolio_822_gate_20261201.txt`): **PASS.**
  - 5 accounts (= Lucid's per-household cap): $12,821/yr, $2,642 cash on hand, net per $ of cash 28.3 vs 26.6 for 5 × the
    friend's strategy.
  - HOLDOUT: $8,599/yr.
- **Robustness** (`docs/jx_runs/own_portfolio_822_robust_20261201.txt`, 6-strategy set):
  - Entries 1 or 3 minutes late give $17.0K and $18.0K a year.
  - Every year 2021–26 is positive.
  - Over the full 2016–26 period: $12.1K/yr; 2016 −$1.6K.
  - **Coin-flip portfolio median: $29.8K/yr, 100% positive. The strategies earn less than random trades: the money is the
    firm's structure, not the strategies.**
- **Bridge:**
  - `BRIDGE_STRATEGY=<name>` runs an own strategy (`bridge/signals.py`).
  - Its 5-minute bars are built from the live 1-minute feed the same way the research data was.
  - Only today's setups are sent, at most one a day.
  - `tests/test_bridge_own_strategies.py`: the live engine sends exactly the generator's orders for all 5.

**What this does and does not mean:**
- 5 × the friend's strategy at Lucid earns more in dollars ($29K/yr). It needs 2.4× the cash and depends on Lucid accepting a
  strategy from someone else (support question 3).
- The own portfolio is Jx's alone. It avoids every shared-strategy and coordination clause, and Lucid's 5-account cap means
  it does not stack on top of the friend's strategy at Lucid: **it is the fallback if Lucid says no.**
- Next: a forward dry run of the 5 engines on the CrossTrade practice account (sim) before money.

## Addendum B (2026-12-01): forward paper log, before any money
- **What runs:** `scripts/forward_822.py` daily via `.github/workflows/forward_822.yml`, after the close (22:41 UTC, weekdays).
  - Fetches Yahoo NQ=F 1-minute bars for the last 7 days.
  - Runs the **live engine** minute by minute through the latest complete session, for the friend's model and the 5 own
    strategies, on a dry-run broker.
  - Logs to `data/forward/own822_log.csv`: what was sent; whether it equals the whole-day generator (live repaint check); and a
    paper fill at $900 risk.
- **Before the first real Lucid account, all of these must hold:**
  - 20 logged sessions;
  - every model "same" on every day;
  - no session with a fetch or engine error left unexplained.
- Forward P&L is reported, not judged: 20 sessions is too few to judge an account-level prop result.
- **Known live constraint:** two own models can want opposite sides at the same moment (on 27 Nov, ob_retest bought while
  sfp_reversal sold). The forward log scores each model alone; live, the hedge registry blocks the later one, as the backtest's
  anti-hedge filter does.

## Addendum C (2026-12-01): model correction, Lucid's evaluation consistency rule (registered before re-running)
- **Found:** the LucidFlex model (`LF` in `scripts/marketmix_corrected_20261126.py`) has `combine_consistency=None`.
  - Lucid's official pages (support.lucidtrading.com 12945790 and 12945805, captured 2026-12-01 in
    `data/public/prop4_pages.json.gz`) say a LucidFlex **evaluation** passes only if the largest single day is ≤ **40%** of
    the evaluation profit, or ≤ 50% with a paid add-on. Funded accounts have no consistency rule.
  - Payout rules are already modelled as published: 5 days of ≥ $150, 50% of profit up to $2,000, $500 minimum, 5 payouts.
- **Fix (mechanical, rules as published):** `combine_consistency=0.40` on every Lucid account in #822, the plans and the start
  risk. The 50% add-on is reported as a sensitivity at no extra cost; its price is not on the help pages.
- **#822 is re-judged at 0.40** with the same five checks. B-k is recomputed under the same rule. Every Lucid figure in
  NOTES_JX, START_HERE and the welcome-back page is restated with the corrected number.
- **Earlier figures affected** (marked superseded in the ledger): LucidFlex 50K $40,545 (prop search 3 / audit addenda), #822
  OS1–OS4, PL1, PL2.

## Result of addendum C (2026-12-01): #822 FAILS on the corrected model
- **40% rule, as published** (`docs/jx_runs/own_portfolio_822_cons40_20261201.txt`):
  - Only ob_retest and breaker_retest are selected on SEARCH.
  - P-own makes $4,482/yr. It fails "3+ strategies", "≥ $10K/yr" and "net per $ ≥ B-k".
- **50% add-on** (`docs/jx_runs/own_portfolio_822_cons50_20261201.txt`): 5 selected, $10,776/yr (holdout $6,317), but net per
  $ of cash 18.8 vs 26.6 for 5 × the friend's strategy. **FAIL.**
- **Why:** the own strategies' winning days are often more than 40–50% of the $3,000 evaluation target, so they pass far less
  often. The friend's trades (about $900 per winner on a 1:1 target) never break 40%, so **every LucidFlex figure for the
  friend's strategy stands.**
- **What still stands:**
  - The replay gate: 5 strategies reproduce exactly.
  - The bridge's `BRIDGE_STRATEGY` support and its tests.
  - The forward log, which keeps reconciling the friend's live signal across feeds.
- **Lesson:** a figure that leans on one firm's rules needs every rule on that firm's current pages checked first. The
  promo/rules watch now fetches Lucid's help pages daily.
