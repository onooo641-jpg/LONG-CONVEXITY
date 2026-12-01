# PREREG 2026-12-01: why #522 is fading (regime or competition?), and a bear-market filter (#800)

**Why.** #522 is the part of #529 a live program can run. Its profits are falling:
- HL: $13.9K, $11.1K, then $1.8K (2026 to October).
- Binance: 2022 −5.9%/fill; 2026 −$32K pot-weighted.

Jx asked whether it comes back. Two explanations predict different futures:
- **Market regime:** it loses in long bear markets and comes back in recoveries.
- **Structural decay:** competition or deeper books shrink the wicks for good.

**Data.**
- Binance USD-M perps 2020-01..2026-10 (`uncharted_389_binance_ohlc`).
- Binance spot 2018-01..2019-12 (`batchd4_binance_spot_1d`, the D4 data).
- Hyperliquid 2024-02..2026-10 (`uncharted_385_candles`).

**Rule and terms.**
- **#522:** bid at previous close × (1 − clip(4σ30, 5%, 30%)), exit at the next close. Harsh fills: 2% through the bid,
  costs × 3 (`D1.BN`, `D4.SPOT`, `R9.HL_COST`). $15K pot, $1,500 cap per fill, 1% of volume.
- **Regime:** BTC's 90-day return as of the **previous** close (no look-ahead): bull > +20%, bear < −20%, flat otherwise. This is
  D1's existing definition, shifted one day. The threshold is not tuned.

## Part A: diagnosis (descriptive; how it will be read is fixed now)
**A1, regime.** Mean net per fill, t, n and pot-weighted $ by regime, on each of the three paths.
- **"Regime explains it"** if both hold:
  - on Binance perps the bear mean is < 0 while the bull and flat means are > 0;
  - bear is the worst regime on at least 2 of the 3 paths.

**A2, structural decay.** Non-bear days only, by half-year, on Binance perps and HL:
- fill rate (fills per 1,000 eligible coin-days);
- mean net per fill;
- median depth through the bid (1 − low / bid);
- the linear slope of the half-year mean against time.

**"Structural decay"** if, on Binance perps, all three hold:
- the non-bear slope is negative;
- the 2025–26 non-bear mean is below half the 2020–24 non-bear mean;
- the fill rate in 2025–26 is below the 2020–24 rate.

Both, one or neither can hold. All are reported.

## Part B: new rule #800, #522 with a bear filter (no bids while the regime is bear)
- **Known before running, said plainly:** the idea comes from having seen bad years in 2022 and 2026. So Binance perps 2020–26
  and HL 2024–26 are **in sample** for it.
- **Only unseen data:** Binance spot 2018–19. #522 alone has never been computed there; D4 scored only the #529 merge.
- **Stage 1 (spot 2018–19, kill only):** KILL if the filtered mean ≤ 0, or any year has n ≥ 20 and mean < −1%.
- **Stage 2 (all three paths), PASS needs all of:**
  1. no bad year (n ≥ 20 and mean < −1%) on any path;
  2. Binance perps start risk (monthly starts, `start_risk_529_20261129.starts`): 1-in-10 deepest loss no worse than −$7,500, and
     worst no worse than −$15,000;
  3. HL 2024–26 ≥ $5,000/yr;
  4. Binance perps 2025–26 together > $0.
- **Even a PASS is forward-test only.** The design is in sample, so it is not grounds for money on its own. Unfiltered #522 is
  reported beside it.

```
uv run python -m scripts.regime_522_20261201 | tee docs/jx_runs/regime_522_20261201.txt
```
