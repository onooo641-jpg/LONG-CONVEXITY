# Batch NF32 (#668–#669): #627's exact momentum rule on universes already in the repo — pre-registered 2026-11-28, before these runs

**Why:**
- #627 (Bittensor subnet momentum, +6.9%/month, t 1.77) needs out-of-sample confirmation in other universes.
- NF30 and NF31 wait on downloads. These two universes are already on disk, so they need no fetch.
- NF22 #632 used a **weekly** rebalance with a skip week; #627's **monthly** rule was never run on them.

**Rule: #627's exactly.**
- On the first daily close on or after each month's 1st, rank eligible tokens by 28-day return.
- Hold the top 10, equal weight, to the next month's first close.
- Hedge with a short of the universe's base asset.

| # | Universe | Hedge | Eligible | Costs (round trip) |
|---|---|---|---|---|
| 668 | HL spot USDC tokens (`fivehigh_hl_spot_1d.parquet`) | HYPE perp | 30-day median volume ≥ $20,000; ≥ 60 days of history; traded bars on both entry and exit days | NF22's: 1.14% + 0.09% |
| 669 | every HL perp (`uncharted_385_candles.parquet`), BTC excluded | BTC perp | 30-day median volume ≥ $1M; ≥ 60 days | 2 × 0.045% + 0.09% |

**Window:**
- #668: 2024-12 (HYPE available)..2026-11.
- #669: 2023-06..2026-11.
- Stage 1 = holds starting before 2025-07-01 (kill only); Stage 2 = 2025-07-01..2026-10-31.

**Stage 1 KILL:** ≥ 6 holds and mean ≤ 0.

**Stage 2 PASS:** all of
- ≥ 10 holds;
- mean ≥ 3%/month;
- t ≥ 2;
- positive without the best 3 months;
- positive with costs × 1.5.

**Placebo:** 10 random eligible tokens per month, 200 draws (seed 1). #627's family counts as **confirmed in a universe** only if it
also beats the placebo's 90th percentile there.

**Script/output:** `scripts/batch_nf32_20261128.py` → `docs/jx_runs/batch_nf32_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf32_20261128.txt`, re-run identical): **0 of 2 tradeable; momentum confirmed relative to random in HL spot, not in perps**

| # | Universe | Stage 1 | Stage 2 | Placebo Stage 2 (mean / 90th pct) | Momentum percentile | Verdict |
|---|---|---|---|---|---|---|
| 668 | HL spot tokens (HYPE-hedged) | −19.4% (n 6) | −11.7% (n 16) | −13.9% / −12.2% | **96th** | KILL (Stage 1) |
| 669 | HL perps (BTC-hedged) | −3.1% (n 20) | −2.3% (n 16) | −1.2% / +0.7% | 22nd | KILL (Stage 1) |

**Reading, with NF21 #627** (Bittensor: +6.9% against a placebo of +0.55%, 96th percentile):
- **Relative** 4-week momentum beats random selection in both thin spot/AMM token universes (Bittensor alphas, HL spot). It does not in
  perps.
- **HL spot:** the whole universe bleeds about 14%/month against HYPE after costs, and HL spot cannot be shorted, so the relative edge
  cannot be turned into profit.
- **Bittensor:** staking yield offsets the bleed (placebo ≈ 0), so only there is the same relative edge positive in absolute terms.
- This strengthens #627's case that the effect is real (two independent universes), and confirms that it depends on the yield.
- The forward test N16 and the yield verification remain the gate.

**Post-hoc check (2026-11-28; descriptive only, not a test; Jx questioned the reading):**
- The same #668 rule, **unhedged in USD**, in Stage 2: momentum −3.11%/month against a random 10-token portfolio at −5.11%/month.
- HYPE itself rose +8.58%/month in that window. Most of the "−14% vs HYPE" bleed was the hedge leg, not the tokens.
- **Corrected reading:**
  - HL spot tokens fall about 5%/month in USD after the 1.23%/month cost.
  - Momentum's relative edge (about +2 points a month) is real, but it is not enough to turn a falling universe positive without
    shorting.
  - The conclusion is unchanged.
