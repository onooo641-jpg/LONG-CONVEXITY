# Batch NF38 (#706–#709): stop-run reversals on thin crypto perps — pre-registered 2026-11-28, before running

**Idea (new for crypto here; #3 "turtle_soup" was an NQ intraday rule):**
- When a coin trades well below its 20-day low (where stop-losses cluster), then **closes back above** that low, the forced stop
  selling has been absorbed and the move failed.
- Buy that close and hold one day. The payer is stop-loss and liquidation sellers who sold the low.
- The mirror case is a failed breakout above the 20-day high, short (the alt-short baseline applies).

**Data on disk:**
- Binance USDⓈ-M daily 2020-01..2026-10 (`uncharted_389_binance_ohlc`, 918 symbols incl. delisted).
- HL daily 2023-04..2026-11 (`uncharted_385_candles`).

**Common:**
- **20-day low/high** = min/max of the previous 20 daily lows/highs (excluding today); ≥ 40 days of history.
- **Eligible day:** USD volume ≥ $1M (Binance) / $500K (HL).
- **Entry** at the signal day's close; **exit** at the next day's close.
- **Size** = min($1,500, 1% of the day's volume). One trade per coin per day.
- **Costs:** 2 × 0.05% taker (Binance), 2 × 0.045% (HL); ×1.5 stress.
- **Capacity floor:** ≥ $1K/yr.

| # | Rule |
|---|---|
| 706 | **Binance long:** low ≤ 20-day low × 0.98 and close > 20-day low |
| 707 | **HL long:** same rule |
| 708 | **Binance short (failed breakout):** high ≥ 20-day high × 1.02 and close < 20-day high. Must beat a **placebo short** (random eligible coins, same days, 100 draws) by ≥ 0.3% |
| 709 | **Binance long, deep:** low ≤ 20-day low × 0.95 and close > 20-day low |

**Split:**
- Binance: Stage 1 = 2020-01..2022-12 (kill only); Stage 2 = 2023-01..2026-10.
- HL: Stage 1 = to 2024-12; Stage 2 = 2025-01..2026-11.

**Stage 1 KILL:** ≥ 30 trades and mean ≤ 0.

**Stage 2 PASS:** all of
- ≥ 30 trades;
- mean ≥ 0.3%;
- t ≥ 2;
- positive without the 3 best days;
- stress mean > 0;
- ≥ $1K/yr;
- plus the placebo condition for #708.

**Multiple testing:** four tests. Only a pass with t ≥ 2.5 goes to the forward log.

**Script/output:** `scripts/batch_nf38_20261128.py` → `docs/jx_runs/batch_nf38_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf38_20261128.txt`, re-run identical): **0 of 4**

| # | Rule | Stage 1 | Stage 2 | Verdict |
|---|---|---|---|---|
| 706 | Binance stop-run long | −0.73% (n 2,219) | −0.63% (t −9.48, n 11,576) | KILL (Stage 1) |
| 707 | HL stop-run long | +0.00% | −0.86% (t −6.45) | FAIL |
| 708 | Binance failed-breakout short | −0.91% | −0.36% (placebo −0.38%) | KILL (Stage 1) |
| 709 | Binance deep stop-run long | +0.58% | −1.08% (t −7.69) | FAIL |

**Reading:**
- Buying the close after a coin breaks its 20-day low and recovers **loses**. The decline continues the next day.
- **Contrast with #529:** the wick edge is the *fill at the wick price* (a resting bid during the forced selling). Entering after the
  bounce, at the close, captures none of it.
