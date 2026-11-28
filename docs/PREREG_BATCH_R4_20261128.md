# Batch R4 (robustness track, #741): #555 Upbit pump-day short on an unseen era (Binance perps 2020-06..2023-05) — pre-registered 2026-11-28, before running

**Why:**
- #555 (an Upbit KRW day with value ≥ 10 × its 30-day median **and** close ≥ +30% → short the coin vs BTC for 3 days) passed NF5 on
  HL 2023-06..2026-10 (Stage 2 +4.54%/trade, t 2.49). It is forward-logged via N12b.
- Upbit data starts 2020-05, so 2020-06..2023-05 is an **unseen era** that NF5 could not test (no HL then). Binance USD-M perps cover
  it.

**Rule:** exactly NF5's #555, with venue and cost changed for the era:
- the signal is from `distinct_upbit_1d` (same thresholds; NF5's exclusion list);
- entry at the Binance USD-M close on the signal day;
- excess = −[(coin 3 d return) − (BTC 3 d return)] − **0.10%** (Binance taker × 2 legs at the NF5 cost level);
- one open trade per coin;
- coins matched by base ticker (1000-prefix stripped).

**Baseline:** the mean 3-day short-excess of every Binance alt-day in the same window (NF5's random-short baseline).

**Pass ("holds on the unseen era"):** NF5's Stage 2 bars, on signals 2020-06-01..2023-05-28:
- ≥ 15 trades;
- mean ≥ 2%;
- t ≥ 2;
- sum positive without the 3 best;
- mean ≥ baseline + 1.0 point.

Also reported: by year, and the median.

**Script/output:** `scripts/batch_r4_20261128.py` → `docs/jx_runs/batch_r4_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_r4_20261128.txt`, re-run identical): **DOES NOT HOLD**
- 84 trades on 31 coins. Mean **−5.37%** (t −1.23), median +2.81%, 56% win. The baseline is −0.18%.
- **By year:** 2020 −11.8% (5 trades), **2021 −7.2% (54)**, 2022 −1.7% (13), 2023 +1.6% (12).
- **Reading:** the typical Korean pump does fade (positive median). But in a bull market (2021) pumps keep going and the shorts are
  squeezed. The repo's repeated lesson: medians win, squeeze tails decide.
- #555's 2025–26 pass reflects a weak-alt regime, not a durable edge.
- **Consequence:** #555 is downgraded from "small pass" to "regime-dependent". N12b keeps logging it, but it is not a trading
  candidate unless a future review shows it works in a rising alt market too.
