# Batch D7 (durable track, new mechanism, #710–#712): dip-buy ladder on the largest coins at full size, 2017–2026 — pre-registered 2026-11-28, before running

**Why (new):**
- #529 trades thin alts at ≤ 1% of daily volume, so capacity is capped by liquidity.
- Large caps have books deep enough to fill the **whole $15K** on a crash day. If panic wicks in majors overshoot too, capacity could
  reach the ≥ $10K/yr target.
- The payer is the same kind (forced/panic selling) but a different universe and sizing. **Never tested here at full size.**

**Universe (fixed in advance):** BTC, ETH, SOL, BNB, XRP, ADA, DOGE (USDT pairs).
- Data on disk: Binance **spot** daily 2017-08..2019-12 (`batchd4_binance_spot_1d`) and Binance **perps** daily 2020-01..2026-10
  (`uncharted_389_binance_ohlc`). This gives nine years, three cycles.

**Rule:**
- **Ladder:** resting bids at previous close × 0.93, 0.90 and 0.85, **$5,000 each** (one $15K pot per coin-day, which is the most
  that can fill). A rung fills if the low trades 0.3% through; fill = min(rung, open).
- **Max open across coins** = $15,000 per day; if more fills, scale pro-rata (the same pot rule as #529).

| # | Exit |
|---|---|
| 710 | the same day's close |
| 711 | the next day's close |
| 712 | the close 3 days later |

- **Costs:** spot 0.1%/side (2017–19); perps maker 0.02% + taker 0.05% (2020–26); ×1.5 stress.

**Split:** Stage 1 = 2017-08..2021-12 (kill only); Stage 2 = 2022-01..2026-10.

**Durability + pass:**
- Stage 2 mean ≥ 0.3%/fill, t ≥ 2;
- positive in **every calendar year** with ≥ 5 fills;
- worst month ≥ −$3,000;
- stress mean > 0;
- **$/yr ≥ $1,000 (floor), ≥ $10,000 target** reported.

**Script/output:** `scripts/batch_d7_20261128.py` → `docs/jx_runs/batch_d7_20261128.txt`, re-run identical.

## Addendum 1 (2026-11-28, after the first run, before acceptance): hindsight-bias check (required)
- **Flaw:** the registered universe is **today's** large coins, chosen with hindsight. It omits coins that were large and then collapsed
  (LUNA in May 2022, FTT in Nov 2022) and includes coins that were small early (SOL, DOGE in 2017–19).
- **Check:** the **point-in-time** universe. At each month start, the 7 USDT coins with the highest trailing-30-day Binance quote
  volume (spot 2017–19, perps 2020–26), excluding stablecoins. Delisted coins are included while they ranked.
- Same ladder, costs and exits.
- **The fixed-list PASS is accepted only if the point-in-time version also passes the same bars.**
- Output: `scripts/batch_d7_pit_20261128.py` → `docs/jx_runs/batch_d7_pit_20261128.txt`.

## Result (2026-11-28; `batch_d7_20261128.txt` and `batch_d7_pit_20261128.txt`, both re-run identical): **FAIL (the fixed-list pass was hindsight bias)**

| Universe | Exit | Stage 1 | Stage 2 | Worst month | Years ≤ 0 |
|---|---|---|---|---|---|
| Fixed today-majors (registered) | same close | +1.94% | +1.20% (t 7.3), $13.5K/yr | −$963 | none → printed DURABLE PASS |
| Fixed today-majors | next close | +3.56% | +1.77%, $15.7K/yr | −$2,938 | none → printed DURABLE PASS |
| **Point-in-time top-7 (addendum 1)** | same close | +1.64% | **+0.06% (t 0.31)** | **−$7,465** | 2022, 2026 |
| **Point-in-time top-7** | next close | +2.65% | **+0.09%** | **−$20,420** | 2022, 2025, 2026 |
| **Point-in-time top-7** | +3 closes | +2.98% | **−0.04%** | **−$39,231** | 2022, 2025, 2026 |

- The point-in-time universe had 88 coins over time, **LUNA/FTT in the top 7 from 2022-01 to 2022-06**.

**Reading:**
- The fixed list's pass came from **excluding the large caps that collapsed** (LUNA, FTT) and including later winners (SOL, DOGE).
  Without hindsight, full-size dip ladders on the biggest coins have no edge since 2022, and a single collapse costs far more than
  a year's gains.
- **Lesson for #529:** its universe is every coin on the venue at the time, delisted included, so it is point-in-time by
  construction. Its 1%-of-volume cap limits exposure to any single collapse. That is why it survived 2022 (D1: LUNA included,
  +0.85%/fill).
- **Rule for future D batches:** every universe must be point-in-time.
