# PREREG Batch NF56 #796–#797 (2026-11-30): selling crypto option premium after liquidation cascades (Deribit)

**Who pays:** after a liquidation cascade, hedgers and panicked holders bid up implied volatility. That is forced, price-insensitive
buying of insurance, the options analogue of #529's forced selling. #419 (an unconditional crypto variance premium on Derive) was
killed, so this tests **only the post-cascade window**.

**Stage 0 (desk):**
- Deribit is not on the SC Malaysia alert list (exact-name check in NF50).
- Its restricted-country list is checked at fetch time (terms text); a venue that excludes Malaysia fails.
- Data: Deribit DVOL daily (`batchnf55_dvol.parquet`) and BTC/ETH daily closes (Binance USD-M file, then HL).

**Rule:**
- **Signal day:** the coin's daily return ≤ **−5%** and DVOL rises ≥ **15%** day on day (BTC and ETH separately).
- **Trade:** sell a **7-day at-the-money straddle** at the signal day's close.
  - Premium ≈ 0.798 × σ × √(7/365) × S, with σ = DVOL / 100. DVOL is 30-day implied volatility; 7-day implied volatility after a
    spike is usually higher, so this **understates** the premium.
  - Payoff = |S(7 days later) − S|.
- **P&L per $1 of notional** = (premium − payoff − costs) / S.
- **Costs:** Deribit fee 0.03% of the underlying per option leg (two legs) plus 1 volatility point of bid/ask (vega cost
  ≈ 0.4 × 0.01 × √(7/365) × S per straddle). The harsh case doubles the costs.
- One trade at a time per coin; signals inside a running trade are skipped.
- **Baseline (#797, context):** the same straddle sold every Monday, unconditionally.

**Stages:** signals before 2025-01-01 = Stage 1 (kill-only: n ≥ 10 and mean ≤ 0); 2025 onward = Stage 2.

**PASS (#796, harsh)** needs all of:
- pooled Stage 1 + Stage 2: n ≥ 20 events (they are rare), mean ≥ +0.5% of notional, t ≥ 2.5;
- the Stage 2 mean > 0;
- the conditional mean > the #797 baseline mean;
- **tail:** the worst single trade is ≥ −8% of notional (a 7-day straddle can lose a lot in a continuing crash). The worst is
  reported in full.
- **Durability:** no calendar year with ≥ 4 events has a negative mean.

```
uv run python -m scripts.batch_nf56_20261130 | tee docs/jx_runs/batch_nf56_20261130.txt
```

## Result (2026-11-30; `docs/jx_runs/batch_nf56_20261130.txt`, re-run identical): **FAIL**
**Events:** only 12 cascade events with a DVOL spike in 2022-06..2026-11 (BTC 6, ETH 6).
- Pooled harsh mean +0.93% (t 0.53); worst trade **−12.43%**, beyond the −8% tail bar.
- Stage 1 (8): +2.32%; Stage 2 (4): −1.87%; **2026 negative** (4 events).
- Unconditional Monday baseline: +0.24% (t 0.57).

**Reading:** after crashes the premium is richer on average, but there are too few events, and a continuing crash wipes out a short
straddle. Not an edge.

**Stage 0 (separately):** Deribit's terms page served only 242 characters (script-rendered), so Malaysia eligibility was not
confirmed; moot after the fail.
