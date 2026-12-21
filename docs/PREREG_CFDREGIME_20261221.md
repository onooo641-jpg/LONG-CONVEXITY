# PREREG CFDREGIME (2026-12-21): regime-based risk sizing (entry and exit rules unchanged)

**Question (Jx pasted a research plan: "regime-based risk adjustment", after portfolio allocation).** Already covered:
per-account risk (CFDBOOST/CFDLEVER, adopted), state/loss-based sizing (CFDLEVER, rejected; adding size after losses is
banned at Finotive/FunderPro/WSFunded), other US indices (CFDMORE-B, CFDBOOST: never chosen), account size/leverage
(CFDSIZE), payout cycles (CFDADDON), ~100 firm programs screened. New: vary the trade's risk by a market regime known
before entry, never by the account's own results.

**Regimes (all known at 09:36 NY, computed from bars before the entry):**
- V (volatility): today's 20-day median RTH range / median of that value over the previous 250 sessions.
- T (trend): 20-session efficiency of RTH closes, |C[t-1] - C[t-21]| / sum of |daily close changes| over those 20.
- D (drive): |09:35 close - 09:30 open| / S (how strong this morning's drive is).
Each day is put in a tercile by thresholds from that feature's own earlier days only (expanding, from 250 prior days;
before that, multiplier 1).

**Variants (7):** BASE; for each of V, T, D: "up" = low/mid/high terciles x0.5/x1/x1.5 risk, "down" = x1.5/x1/x0.5.
Same multiplier in challenge and funded. FundingPips: multiplier capped at 1.0 (its 1%-per-idea guideline). Leverage
caps as in the engine.

**Accounts, data, costs, engine, timing:** as CFDEXIT2: six CFD accounts at v1.27 settings, NQ 1m bars 2016-26, cost x2,
CFDLEVER firm simulator (bars). The multiplier is fixed at entry from the regime value; nothing after entry is used.

**Decision per account (same as CFDEXIT2):** choice by the best mean of the 3 worst years 2016-23; Stage 1 PASS only if
not BASE and 2024-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x BASE, cash <= 1.25x BASE. A pass goes to the 2024-26
tick replay (bot quote rule, >= 1.05x real-fill $/yr) and a compliance read before any bot change.

**Output:** `uv run python -u -m scripts.cfdregime_20261221` -> `docs/jx_runs/cfdregime_20261221.txt`.

## Results (Stage 1 and Stage 2; both re-run, identical output)
- Stage 1 (bars): passes at Finotive 1-Phase (D_up, 2024-26 1.16x, walk-forward 1.46x) and FunderPro (T_down, 1.44x,
  1.22x). Fails at WSFunded (D_up 1.09x < 1.10x), Finotive Pro (BASE chosen), Hola (BASE), FundingPips (D_up 0.99x).
- Stage 2 (2024-26 tick replay, bot quote rule): Finotive 1-Phase 26,561 -> 29,153 (1.10x); FunderPro 31,875 ->
  38,132 (1.20x). Both PASS. Files: `docs/jx_runs/cfdregime_20261221.txt`, `docs/jx_runs/cfdregime_ticks_20261221.txt`.

## Addendum A (2026-12-21, compliance read, before any bot change; written before the re-price below was run)
Official pages on file (`data/public/prop7_render_cfd62.json.gz` Finotive Terms; `prop7_render_cfd67/72` FunderPro
Terms and support). Size jumps measured on the Stage 1 book, 2024-26, 727 trades (`/tmp` check, numbers below):

| | BASE: max size ratio, trades >= 2x the previous losing trade | Regime variant |
|---|---|---|
| Finotive 1-Phase D_up | 1.24, 0 | 3.26, **109 (15%)**; size up >1.2x after a loss: 172 (24%) |
| FunderPro T_down | 1.20, 0 | 2.91, 3 (0.4%); size up >1.2x after a loss: 26 (3.6%) |

- **Finotive 1-Phase D_up: NOT adopted.** Finotive Terms define revenge trading as opening a position "with a position
  size of at least twice (2x) the size of the prior losing position" (prohibited, payout rejection/closure possible),
  and §7.26 lists "increasing volume after a loss" as gambling. D_up does this on 15% of trades. The regime rule does
  not use losses, but the firm's test is mechanical. Finotive 1-Phase stays on its current setting.
- **FunderPro T_down: allowed on the pages read, marked "risk".** Terms 13.15 ask for "reasonable alignment in lot
  sizes" and give "one (1) lot followed by ten (10) lots without a clear strategic basis" as the bad example. T_down
  changes size at most 2.9x, by a written rule known before entry, and only 3 of 727 trades are >= 2x a losing trade.
  It is not loss-based, so not martingale (support 378021). FunderPro has no per-trade loss limit on the pages read.
- **Modelling gap found:** FunderPro funded accounts have a 20% margin cap per asset class (Terms 13.13, support
  421458): 20% x index leverage 30 = 6x notional, which the bot enforces (`InpMaxLev` 6 on funded). The Stage 1/2
  frames used leverage 10 for FunderPro in both phases. At x1.5 risk this cap binds on many days.
  **Re-price (rule fixed now):** FunderPro current setting and T_down on the same 2024-26 tick replay with funded
  leverage 6 (challenge stays 10, below the real 30). Adopt T_down only if it is >= 1.05x the re-priced current
  setting and cash <= 1.25x. The re-priced current figure replaces 31,875 on the dashboard either way.
  Run: `CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote.csv uv run python -u -m
  scripts.cfdregime_ticks2_20261221` -> `docs/jx_runs/cfdregime_ticks2_20261221.txt`.

**Addendum A result (re-run identical, `docs/jx_runs/cfdregime_ticks2_20261221.txt`):** with the funded margin cap,
FunderPro current setting $29,828 (cash 6,468), T_down $27,986 (0.94x) -> FAIL. **CFDREGIME adopts nothing.** The
FunderPro headline is corrected to $29,828 (the bot already enforced the cap; only the backtest was high).
