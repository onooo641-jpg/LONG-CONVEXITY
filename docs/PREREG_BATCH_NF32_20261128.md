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
