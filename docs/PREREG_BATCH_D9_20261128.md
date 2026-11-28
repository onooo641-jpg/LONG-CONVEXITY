# Batch D9 (#728–#731, durable track, new mechanism): Crypto Fear & Greed Index as a contrarian timer, 2018–2026 — pre-registered 2026-11-28, before the index is fetched

**Why:**
- The alternative.me Crypto Fear & Greed Index is a free daily retail-sentiment composite (volatility, momentum, social, dominance,
  trends), published since 2018-02.
- Retail capitulation and euphoria are the flows thin alt markets over-react to.
- No earlier test used it (CANDIDATES has no fear/greed rows). The funding-sentiment tests (#432–#435) used BTC/ETH funding, a
  different input.

**Data:**
- **Index (job `ubatchd9`):** `api.alternative.me/fng/?limit=0` → `batchd9_fng.parquet` (day, value).
- **Prices (existing, spliced by era):**
  - Binance spot daily 2018-02..2019-12 (D4 data; long-only ideas only in this era);
  - Binance USD-M daily 2020-01..2023-05;
  - HL daily 2023-06..2026-10.
- **Point-in-time basket:** on the signal day, the 20 alts (excluding BTC, ETH and stablecoins) with the highest 30-day median USD
  volume on that era's venue. Equal weight.

**Common:**
- The index value for day t is published at 00:00 UTC of day t. **Entry is at the close of day t.**
- One position at a time per idea. No new entry while a position is open.
- **Costs:** 0.10% round trip per leg (Binance spot 0.2%), × 1.5 stress.
- **Size:** $15,000 notional per trade.

| # | Idea | Rule |
|---|---|---|
| 728 | **Extreme-fear alt basket long** | index ≤ 15 → buy the basket, hold 30 days |
| 729 | **Extreme-greed alt short vs BTC** | index ≥ 85 → short the basket, long BTC one-for-one, hold 30 days (from 2020-01: perps only) |
| 730 | **Fear shock** | index falls ≥ 30 points over 7 days → buy the basket, hold 14 days |
| 731 | **Extreme-fear BTC long** | index ≤ 15 → buy BTC, hold 30 days (simplest control) |

**Split:**
- Stage 1 = 2018-02..2021-12 (#729 from 2020-01), kill only;
- Stage 2 = 2022-01..2026-10, unseen.

**Stage 1 KILL:** ≥ 5 trades and mean net ≤ 0.

**Stage 2 DURABLE PASS:** all of
- ≥ 8 trades;
- mean net ≥ 2% per trade;
- t ≥ 2;
- positive without the best trade;
- positive at costs × 1.5;
- **positive in each of 2022, 2023–24 and 2025–26** where a period has ≥ 2 trades;
- ≥ $1,000/yr.

**Multiple testing:** four tests. Only a pass with t ≥ 2.5 goes to a forward log.

**Known limit:** few, overlapping-regime events. A 30-day hold in a crash year is a single market bet, so the per-period check carries
weight.

**Script/output:** `scripts/batch_d9_20261128.py` → `docs/jx_runs/batch_d9_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_d9_20261128.txt`, re-run identical): **0 of 4**

| # | Rule | Stage 1 2018–21 | Stage 2 2022–26 (unseen) | Verdict |
|---|---|---|---|---|
| 728 | extreme fear → alt basket long 30 d | +6.68% (n 12, t 0.81) | −4.97% (n 11) | FAIL |
| 729 | extreme greed → alts short vs BTC 30 d | −15.65% (n 4) | −1.21% (n 3) | FAIL |
| 730 | fear shock → alt basket long 14 d | +3.63% (n 13) | −7.67% (n 8) | FAIL |
| 731 | extreme fear → BTC long 30 d | **+10.31% (n 14, t 2.02)** | −1.66% (n 11) | FAIL |

**Reading:**
- "Buy extreme fear" worked in 2018–2021: the March 2020 crash and the 2019 lows.
- It failed after 2022. In 2022 and in 2025–26 extreme fear kept getting worse (the LUNA/FTX era and the 2025–26 slide).
- The folklore signal is a regime artifact, not a durable edge. It is another case where Stage 1 alone would have misled (like D7).
