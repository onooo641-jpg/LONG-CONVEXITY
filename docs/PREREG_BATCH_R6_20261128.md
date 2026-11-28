# Batch R6 (robustness track, #758): #529 on Binance 2023-06..2026-10, including the 2025–26 crash era that hurt #389 — pre-registered 2026-11-28, before running

**Why:**
- #529 (#389 + #522 on one $15K pot) has been checked on:
  - Binance spot 2018–19 (D4);
  - Binance perps 2020-01..2023-05 (D1, D6 risk: worst month −$1.5K);
  - HL 2023–26 (WK2, R1).
- The one red flag in the family comes from **Binance 2025-09..2026-07**: #389 alone had a −$22,260 peak-to-trough on the 918-perp
  Binance path (S2a context).
- #529 has **never been run on Binance after 2023-05**. This closes that gap on the same data (`uncharted_389_binance_ohlc`, 918
  perps including delisted, to 2026-10-31).

**Rule:** exactly D1/D6's #529:
- `D1.combined(D1.fills389(bn, BN), D1.fills_k(bn, 4, BN, 1))`, costs 0.02% + 0.05%;
- $1,500 / 1% of the day's volume;
- $15K pot.
- **Window:** fills 2023-06-01..2026-10-30.

**Pass ("holds incl. the crash era"):** all of
- mean per fill > 0 with t ≥ 2 over the window;
- D6's risk bars on monthly P&L: worst month ≥ −$3,000, max drawdown ≥ −$6,000, losing months ≤ 35%;
- **2025-09..2026-07 sub-window P&L reported** (no separate bar).

Also reported: by half-year; and #389 alone in the same window for comparison with the S2a red flag.

**Script/output:** `scripts/batch_r6_20261128.py` → `docs/jx_runs/batch_r6_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_r6_20261128.txt`, re-run identical): **HOLDS incl. the crash era**
- **#529, Binance 2023-06..2026-10 (918 perps):** 13,577 fills, mean **+3.83%** (t 27.2).
  - Worst month −$1,239; losing months 12%; max drawdown **−$1,310**.
  - **2025-09..2026-07** (the window where #389 had its −$22K path): +1.74%/fill, P&L +$105K.
  - Every half-year positive; lowest 2025-H2 +0.83%.
- **Comparison, #389 alone, same window:** +1.45%/fill, worst month −$5,533, max drawdown **−$18,705**; 2025-09..2026-07 −0.88%/fill
  (−$15.4K). The combined rule, with #522's volatility-scaled bids and next-close exit, is what survives the crash era.

**Diagnostics (post-run, not a criterion; the headline must not be over-read):**
- The headline $67,852/yr is **inflated by 135 fills with next-day rebounds > +50%** ($129.8K of $231.8K total). These are 2025–26
  Binance micro-cap squeezes (ALPACA's delisting squeeze +595%/+454%, AIA, PUMPBTC, BR, SIREN and others).
- **Without those fills: about $29.9K/yr.** That matches the other eras (Binance 2020–23 $31.5K, HL 2023–26 $26.7–29.9K).
- The top 10 coins carry 29% of P&L. Exits are all next-day (no gap artefacts).
- **Reading:** #529's edge holds through 2025–26 on Binance. The robust size is about $30K/yr at Binance-era volume, and the
  lottery-like squeeze rebounds are a bonus, not a basis. HL's live fills (N10) decide the real size.
