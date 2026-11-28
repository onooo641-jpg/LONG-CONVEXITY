# Batch NF33 (#674–#677): hourly wick bids — the wick family on hourly bars (HL, Paradex, thin venues) — pre-registered 2026-11-28, before running

**Why:**
- #529 (daily wick bids) is durable (D1), but daily bars give only a few fills per coin.
- On hourly bars, a resting bid below the previous hour's close catches intraday liquidation wicks that close back within the day. This
  could add fills and capacity.
- Data on disk: HL hourly (`wickscale_hl_1h`, 196 coins, 2026-04-24..2026-11-25), Paradex hourly (NF23, volume = USD), and
  Backpack/Extended/Pacifica hourly (NF15).

**Rule (each venue):**
- **σh** = stdev of the previous 168 hourly returns (≥ 100).
- **Bid** = previous hour's close × (1 − clip(4σh, 1%, 10%)). Filled if the hour's low ≤ bid × (1 − 0.2%).
- **Fill price** = min(bid, the hour's open).
- **Exit:**
  - **A:** the same hour's close;
  - **B:** the close 4 hours later (next traded hour up to +8h, NF15 engine).
- **Size** = min($1,500, 1% of the hour's USD volume). The traded hour needs volume ≥ $20,000. One open trade per market.
- **Costs** (maker entry + taker exit):
  - HL 0.015% + 0.045%;
  - Paradex 0 (stress 0.07%);
  - thin venues 0.02% + 0.05%.
  - ×1.5 stress reported (Paradex stressed at 0.07%).

| # | Venue, exit |
|---|---|
| 674 | **HL**, exit A (same-hour close) |
| 675 | **HL**, exit B (+4h) |
| 676 | **Paradex**, exit B (+4h) |
| 677 | **Backpack + Extended + Pacifica pooled**, exit B (+4h) |

**Split:** Stage 1 = to 2026-08-15 (kill only); Stage 2 = 2026-08-16..2026-11-25.

**Stage 1 KILL:** ≥ 30 fills and mean ≤ 0.

**Stage 2 PASS:** all of
- ≥ 30 fills;
- mean ≥ 0.3%;
- t ≥ 2;
- positive without the 3 best fills;
- stress mean > 0;
- the stale-print check: a one-hour-delayed entry at the next hour's close, with exit 4 hours after that, stays positive (the NF16
  lesson). Exit-A fills are by construction inside one bar, so they get the delayed check as well.

**Multiple testing:** four tests in the wick family. Only a pass with Stage 2 t ≥ 2.5 goes to the forward log.

**Script/output:** `scripts/batch_nf33_20261128.py` → `docs/jx_runs/batch_nf33_20261128.txt`, re-run identical.

## Result (2026-11-28; `docs/jx_runs/batch_nf33_20261128.txt`, re-run identical): **0 of 4 valid**

| # | Venue, exit | Stage 1 | Stage 2 | Delayed check (Stage 2) | Verdict |
|---|---|---|---|---|---|
| 674 | HL, same-hour close | +0.05% (n 2,138) | −0.23% (t −4.90) | +0.09% | FAIL |
| 675 | HL, +4h | **+0.60% (t 5.66)** | +0.01% (n 2,817) | −0.04% | FAIL |
| 676 | Paradex, +4h | +0.38% | **+0.90% (t 2.68)**, $2.6K/yr | **−0.14%** | printed PASS → **not valid** (fails the registered delayed check) |
| 677 | thin venues pooled, +4h | +0.31% (t 4.34) | −0.09% | +0.11% | FAIL |

**Reading:**
- Hourly wick bids on HL paid through mid-August, then went to zero: the same Aug–Nov decay as NF15's hourly cascades.
- The daily #529 rule (durable in D1) does not carry down to hourly bars.
- **Note on #676:** the registered delayed check is harsh for a resting-bid rule, because the edge *is* the wick fill and delaying the
  entry removes it. The verdict stands as registered.
- Paradex wick bids are already forward-logged on daily bars (#636, N15). No hourly line is added.
