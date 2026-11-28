# Batch NF42 (#742–#745): #683's new-listing hourly bid on brand-new DEX launchpad pools (Solana, Base, BSC, HyperEVM) — forward-only, pre-registered 2026-11-28, before any data

**Why:**
- #683 (in a new market's first 72 hours, rest a bid at the previous hour's close × 0.92 and sell at the same hour's close) just held
  on 713 unseen Binance listings (R3: +0.46%/fill, t 3.4).
- The thinnest, most retail new markets are **memecoin and launchpad pools on DEXes**: pump.fun/PumpSwap, Clanker/Zora on Base,
  four.meme on BSC, HyperEVM launchpads.
- A resting bid there is a **DEX limit order** (Jupiter, CoW, 1inch or a native limit order), filled by keepers when the pool price
  crosses it. That is permissionless and needs no KYC.
- **No free point-in-time history exists.** GeckoTerminal's new-pools list shows only the latest pools. So this is **forward-only**
  from the first radar run.

**Data (radar N22, daily):**
- **Pool discovery:** GeckoTerminal `networks/{net}/new_pools`, pages 1–10, for net in solana, base, bsc, hyperevm. Store pool
  address, created-at time and reserve.
- **Scoring:** for pools created **72–96 h before the run** (so their first 72 h are complete), with reserve ≥ $20K at discovery,
  the top 25 per network by 24 h volume: GT hourly OHLCV (`aggregate=1`, `limit=100`).

**Rule (exactly #683's):**
- In the first 72 h, a traded hour (high > low, volume ≥ $20K) with low ≤ previous close × 0.92 × (1 − 0.2%) fills at
  min(bid, open) and exits at that hour's close.
- One fill at a time per pool. Size min($1,500, 1% of the hour's volume).

**Costs per round trip (pool fee both sides + limit-order fee; fixed now):**
- Solana 0.60%, Base 0.70%, BSC 0.60%, HyperEVM 0.70%. Stress × 1.5.
- **Known limit:** DEX hourly OHLCV lows can be single sandwich or MEV prints, so fills are optimistic. The keeper must actually
  execute at the bid.

| # | Network |
|---|---|
| 742 | Solana launchpad pools (PumpSwap, Raydium, Meteora as listed) |
| 743 | Base new pools |
| 744 | BSC new pools |
| 745 | HyperEVM new pools |

**Forward judgement:**
- **First review 2027-01-31:** at least 30 fills per network to judge.
- **PASS (per network):** NF34 Stage 2 bars on forward fills:
  - ≥ 30 fills;
  - mean ≥ 0.3%;
  - t ≥ 2;
  - positive without the 3 best;
  - positive at costs × 1.5;
  - **plus ≥ $1,000/yr** at the registered size.
- **Multiple testing:** four networks; t ≥ 2.5 is needed before any money.

**Output:** `data/radar/nf42_pools.parquet` and `data/radar/nf42_fills.parquet`; scored by `scripts/batch_nf42_20261128.py` at review.
