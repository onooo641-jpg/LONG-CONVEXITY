# #529 go-live kit (prepared 2026-11-29; nothing is live)

> **2026-12-01 (later): DO NOT GO LIVE.**
> - **Why:** #522 / #529 failed the durability rule once the look-ahead was removed. Binance 2022 −5.9%/fill; start-risk
>   reserve $25K for a $15K pot. See `docs/PREREG_529_EXECUTOR_20261201.md` v3b.
> - **What stays:** the executor and the forward test, for information only.
>
> **2026-12-01: run #522 only; the executor now exists.**
> - **Why:** the #529 merge had a look-ahead. Executor replay: both rules $8.3K/yr, **#522 alone $9.8K/yr on $15K**.
>   See `docs/PREREG_529_EXECUTOR_20261201.md`.
> - **Program:** `tools/wick529/executor.py --rules 522 --watch`, once a day just after 00:00 UTC. What it does:
>   - cancels yesterday's bids and books the fills;
>   - sells lots at their exit close;
>   - places the new bids (ALO, or GTC if at or above the ask);
>   - with `--watch`, stays up and cancels the rest once a pot of new fills is reached (two pots open at most);
>   - stops new bids if equity is more than $7,500 below the start.
> - **Account set-up:** leverage 2× on the pot's equity is the hard backstop.
> - **Live:** needs the hyperliquid-python-sdk, `HL_SECRET_KEY` / `HL_ACCOUNT` in the environment on Jx's machine, and
>   `data/wick529/APPROVAL.txt` containing APPROVED.
> - **Go-live gate (registered 2026-12-01):** forward #522 alone ≥ 30 fills, mean ≥ +1.0%, by 2027-01-26
>   (`scripts/review_529_forward.py`).

**Edge:** resting bids under liquidation wicks on every Hyperliquid perp. Rules are in `docs/PREREG_BATCH_WK2_20261128.md`.

**Evidence:**

| Check | What it showed |
|---|---|
| R1 | harsh fills |
| R2 | size vs wick volume |
| R6 | 2025–26 crash era |
| R7 | capacity: roughly linear to about $60K |
| R8 | fills are real wicks: median $4M at the bid, 37 minutes through |
| S2d | no margin reserved by resting orders |
| R12 | venue order limits: HL fits (≤ 377 orders/day vs 1,000; action budget never exceeded); dYdX capped at 100 orders loses 48% |
| D1/D4/D6 | 2018–23 eras and risk |

**Remaining gate:** forward paper test, radar N10 + N10b + N10c (minute check), 2026-12-01 → 2027-01-26.

**Tool:** `tools/wick529/planner.py`
- **Dry run by default:** computes the day's exact bids from public data, with levels identical to the backtest (unit test
  `tests/test_wick529_planner.py`).
- `--live` is deliberately **not implemented**. It will be written only after N10 passes and Jx approves. It would run on Jx's own
  machine with his API wallet key in environment variables, never committed.

**Add-ons in the same planner (dry-run):**
- `--paradex`: #636 bids on Paradex, daily bars from hourly klines. **Bot orders on Paradex are Pro orders (fees paid; R12 addendum)**: use R9's harsh #636 figure, not the zero-fee one.
- `--newlistings`: #683 hourly bids for Hyperliquid perps listed less than 72 h ago. These need an hourly run.
- `--pot N`: per-fill cap = pot ÷ 10.
- `--dydx`: #529 on dYdX, which is **not** on the SC Malaysia alert list (R9: robust under harsh fills; R10: fills are real; **R12: the dYdX limit of 100
  stateful orders per $10K–100K subaccount cuts it to about $10K/yr on a $15K pot**; ~$30K over three subaccounts, or 100 stateful + 200 short-term orders re-placed by a bot, restores ~$16K/yr post hoc; live chain limits in the R12 addendum).
  The planner caps dYdX at `--dydx-max-orders` (default 100).
- `--no-hyperliquid`: skip Hyperliquid entirely.
- All rules are tested against the backtests (`tests/test_wick529_planner.py`).

**Sizing (decide after the forward test):**

| Pot (equity × leverage) | Harsh-fill backtest | Worst month |
|---|---|---|
| $15K | about $16K/yr | about −$1.8K |
| $30K | about $32K/yr | about −$3.7K |
| $60K | about $61K/yr | about −$7.3K |

Set the per-fill cap to pot ÷ 10.

**Mechanics for the live version (to build after the gate):**
- **00:00:30 UTC:** cancel yesterday's unfilled bids (own orders only); place today's post-only bids from the planner.
- **23:59:30 UTC:** market-close same-day (#389-only) positions, and positions whose #522 hold ends today.
- **Pot control:** Hyperliquid rejects fills beyond margin. Set the account leverage so that equity × leverage = pot.
- **Logging:** every order, fill and exit to CSV, compared with the N10 paper log.

**Known risks:**
- crash regimes (#389 alone lost in 2025-H2; #529 stayed positive);
- squeeze-tail dependence of headline figures (use the robust figures above);
- venue risk (Hyperliquid);
- competition for the same wicks.

## Regulatory flag (verified 2026-11-29): Securities Commission Malaysia Investor Alert List
- SC's **Investor Alert List (as at 3/11/2026)** added **Hyperliquid**:
  https://www.sc.com.my/resources/media/investor-alert-updates/investor-alert-list-as-at-3112026
  - The SC says the list "only serves as a guide to investors".
  - No enforcement order was found.
- Hong Kong's SFC added "Hyperliquid / Hyperliquid Hong Kong" to its suspicious VATP alert list on 2026-11-18 (third-party report).
- **What it means for Jx:**
  - using Hyperliquid has **no Malaysian investor protection** and may be restricted later (precedent: Bybit was ordered out in
    December 2024);
  - it is not, by itself, a statement that using it is illegal for an individual. This is not legal advice; confirm with a Malaysian
    lawyer or tax adviser before live capital.
- **Effect on plans:**
  - the #529 forward **paper** test (no money, public data only) runs as registered;
  - **before any live capital on Hyperliquid:** re-check the SC list and any SC statement, re-read Hyperliquid's terms for Malaysia,
    size live capital as fully at risk of platform or access loss, and keep a pre-registered exit (withdraw on any SC order);
  - the same applies to NF43 hedges on Hyperliquid pre-launch perps;
  - **Fallback venues** for the wick family: Paradex (#636), Aster, dYdX and others (NF35). Check each against the SC list before use.
    Luno MY (SC-registered) has only about $1.3K/yr of capacity.
