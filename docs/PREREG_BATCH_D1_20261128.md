# Batch D1 (durable-edge track, #670–#673): is the wick-bid family durable? Binance 2020-01..2023-05, never used by any wick test — pre-registered 2026-11-28, before running

**Why (Jx, 2026-11-28):**
- Alternate NF batches with durable-edge batches. A durable edge needs a structural payer, ≥ 5 years of data across regimes, and room
  for $15K.
- The wick family (#389, #520, #522, #529) is the core non-prop candidate. The payer is forced liquidations.
- It has only been tested on 2023-06..2026-10 (HL, and Binance for #525). Binance daily candles from **2020-01** are already in
  `uncharted_389_binance_ohlc.parquet` (918 USDⓈ-M symbols). **2020-01..2023-05 has never been used by any wick test.** It contains the
  2020 COVID crash, the 2021 bull run, May 2021, the LUNA and FTX collapses of 2022, and the 2023 chop.

**Rules (unchanged, from the source tests):**
- **#389:** resting bid at previous close × 0.85, filled if the low trades 0.5% through; exit at the close.
- **#520:** distance = 4 × σ30, clipped 5–30%, exit at the close.
- **#522:** #520 held to the next day's close.
- **#529:** #389 and #522 on one $15,000 pot. When both fill on a coin-day, it counts once, as #522.
- **Common:**
  - size min($1,500, 1% of the day's quote volume); pot $15,000/day, with pro-rata scaling;
  - costs: Binance VIP-0 maker 0.02% + taker 0.05%, stressed ×1.5;
  - market listed ≥ 30 days.
- **Engine:** `scripts/batch_wk_20261128.py: fills()`, with #389's fixed distance added as k = None.

| # | Rule on Binance 2020-01-01..2023-05-31 |
|---|---|
| 670 | #389 |
| 671 | #520 |
| 672 | #522 |
| 673 | #529 |

**Durability test (each rule):**
- **Pooled:** mean net ≥ 0.3%/fill, t ≥ 2, $/yr positive without the best day.
- **Every calendar year** (2020, 2021, 2022, 2023-H1): mean net > 0.
- **Regimes:** fills split by BTC's 90-day return at the fill (bull > +20%, bear < −20%, flat otherwise). Reported; a mean ≤ 0 in a
  regime is flagged.
- **Pass = "durable":** all three hold.

**Caveats:**
- Binance is not usable from Malaysia; this is mechanism evidence. HL did not exist before 2023.
- Symbols delisted before the fetch may be missing (survivorship); reported as a caveat.
- The $/yr figures use Binance's volume, which is larger than HL's.

**Script/output:** `scripts/batch_d1_20261128.py` → `docs/jx_runs/batch_d1_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d1_20261128.txt`, re-run identical): **#529's combined rule is DURABLE on unseen 2020–2023; the single rules are not**
- **Data:** 205 Binance symbols with data in the window. **Delisted coins are included:** LUNA (to its May 2022 collapse), FTT, SRM,
  ANC, BTS and others. So survivorship does not flatter 2022.
- One fix before the recorded run: the BTC-regime join failed on timezones in the first run (no regime lines). Fixed; output re-run
  identical.

| # | Rule | Pooled 2020-01..2023-05 | 2020 | 2021 | 2022 | 2023-H1 | Bear / bull / flat | Verdict |
|---|---|---|---|---|---|---|---|---|
| 670 | #389 fixed 15% | +1.52% (t 9.96), $21.2K/yr | +3.10% | +2.12% | **−0.06%** | +2.77% | **−1.13%** / +4.34% / +1.70% | NOT DURABLE |
| 671 | #520 vol-scaled | +4.69% (t 13.9), $11.7K/yr | +4.88% | +10.18% | **−1.73%** | +2.88% | −0.38% / +11.79% / +5.19% | NOT DURABLE |
| 672 | #522 hold to next close | +6.21% (t 12.8), $14.0K/yr | +9.99% | +14.10% | **−3.82%** | +2.81% | +3.25% / +11.92% / +3.98% | NOT DURABLE (2022) |
| 673 | **#529 = #389 + #522 on one pot** | **+4.87% (t 26.2), $31.5K/yr**, $29.4K without the best day | +6.91% | +7.26% | **+0.85% (t 2.56)** | +2.79% | **+3.34% / +7.30% / +2.87%** | **DURABLE** |

**Reading:**
- On 3.4 years that no wick test had touched, including the LUNA and FTX crashes, **#529 (the rule in the forward paper test) stays
  positive in every year and every BTC regime.**
- Each component alone loses in 2022, or in bear regimes for #389.
- The combination works because on crash days where both rules fill, it takes #522's next-day exit, and #389's other fills are
  positive.
- **This is the strongest durability evidence for any non-prop edge in the repo.**

**Caveats:**
- Binance volumes are larger than HL's. The $/yr scales with venue volume (HL OOS was $26.7K/yr).
- Binance is not usable from Malaysia; this is mechanism evidence.
- 2022's margin was thin (+0.85%/fill).
- The forward HL test (2026-12-01..2027-01-26) still decides go-live.
