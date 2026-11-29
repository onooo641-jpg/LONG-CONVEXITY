# PREREG Batch D13 #777 (2026-11-29): durable test of #555 Upbit pump-day short

**Why.** #555 passed on Hyperliquid 2023–26 (`docs/PREREG_BATCH_NF5_20261128.md`):
- Stage 2: +4.54%/trade, t 2.49, 54 trades;
- it beat the random alt-short baseline by 4.2 points.

Hyperliquid prices start in 2023. Upbit daily data (`distinct_upbit_1d`) starts on **2020-05-01**, so 2020-05..2023-05 is **unseen**
for this rule.

**Rule (unchanged from NF5):**
- **Signal:** Upbit KRW value ≥ 10 × its 30-day median (previous days) **and** Upbit close ≥ +30% versus the previous close.
- **Trade:** short the coin at the signal day's close for 3 days, hedged with an equal BTC long.
- **Excess** = −(coin return − BTC return) − 0.09%.
- One open trade per coin.

**Pricing for the unseen era:**
- Binance USD-M perps (`uncharted_389_binance_ohlc`, including delisted symbols). The coin is `<COIN>USDT`, or `1000<COIN>USDT`
  if that is the only listing.
- BTC leg: BTCUSDT.
- The perp must have a close on the signal day and 3 days later.
- **Window:** signals 2020-05-01..2023-05-31.

**Baseline:** the mean 3-day excess of shorting every Binance alt perp (all coin-days in the window, same formula).

**Known bias:** the Upbit file lists only coins still listed in 2026. Coins delisted from Upbit (often ones that collapsed) are
missing. That biases **against** a short, so a pass is conservative.

**DURABLE if all hold:**
- ≥ 15 trades;
- mean ≥ +2%;
- t ≥ 2;
- mean ≥ baseline + 1.0 percentage point;
- the sum is still positive without the 3 best trades;
- no calendar year with ≥ 5 trades has a mean below −2%.

Fewer than 15 trades means "not testable".

**Data check (reported):** for every Upbit signal in the window, whether a Binance perp existed. Signals without one are counted
as skipped.

```
uv run python -m scripts.batch_d13_20261129 | tee docs/jx_runs/batch_d13_20261129.txt
```

## Result (2026-11-29; `docs/jx_runs/batch_d13_20261129.txt`, re-run identical): **NOT DURABLE**
**Unseen 2020-05..2023-05:** 328 Upbit signals; 84 traded; 232 had no Binance perp.
- Mean **−5.36%** (median +2.82%, t −1.22), 56% positive; baseline −0.17%.
- By year: 2020 −11.8% (5), **2021 −7.2% (54)**, 2022 −1.6% (13), 2023 +1.6% (12).
- The median trade wins, but squeeze tails in the 2021 alt mania wipe out the mean.

**Pipeline check** (same code, 2023-06..2026-10, Binance prices; not part of the verdict): 230 trades, +7.31% (t 5.23), every year
positive (+4.4% to +10.0%). This confirms the method reproduces #555's Hyperliquid-era result.

**Reading:** #555 works in the 2023–26 regime and loses in a retail-mania regime (2021), where pumps keep pumping. It is a regime
bet, like #397.
- It stays **forward-log only** (N12b), and is never sized as a core edge.
- A return of 2021-style alt mania is its kill condition.
