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

## Result (2026-12-01, `docs/jx_runs/regime_522_20261201.txt`, re-run identical)
**A1, regime: NOT the explanation.** Bear markets are not where #522 loses.

| Path | Bull | Flat | Bear |
|---|---|---|---|
| Binance perps | +8.40% (2,353 fills) | **−1.55%** (2,459) | +4.49% (932) |
| Spot 2018–19 | +12.62% | +0.97% | +6.98% |
| HL | +10.80% | **−0.39%** | +6.78% |

- Bear is the worst regime on 0 of 3 paths. The losses sit in **sideways ("flat") markets**.
- The worst stretches are single crash events inside flat markets:
  - 2022 H2 (FTX period): −14.8%/fill;
  - 2025 H2: −6.4%/fill, median depth through the bid 47–60%. One cascade went far through every bid.

**A2, structural decay: YES** (Binance perps, non-bear days).
- **Fill rate:** 12.2 per 1,000 eligible coin-days in 2020–24, 6.2 in 2025–26.
- **Mean per fill:** +5.27% in 2020–24, +0.36% in 2025–26.
- **Half-year slope:** −0.58%.
- **HL:** the fill rate falls from 16.8 (2024 H1) to about 3 (2026); slope −1.69% per half-year.

**Part B, #800 bear filter:** Stage 1 on spot passed (filtered +4.94%, n 390). **Stage 2 FAIL:**
- Binance 2022 is still a bad year (−13.56%);
- start risk 1 in 10 −$21,355, worst −$31,746;
- Binance 2025–26 together −$13,545.

The filter removes the regime where #522 does fine.

**Reading for Jx:** the fade is mostly structural: fewer wicks and a smaller edge per wick, plus occasional crash events that blow
through every bid. A broad market recovery is not a reliable fix. Strong bull stretches (2024 H1, 2025 H1) still pay well, but
the underlying trend is down.
- **Not tested, and not to be tested from this data:** a "flat-market filter". It would be designed on the result just seen.
