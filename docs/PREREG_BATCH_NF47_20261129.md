# PREREG Batch NF47 #775 (2026-11-29): #529 wick bids on DEX-only spot tokens (on-chain limit orders)

**Idea.** #529 earns by buying forced selling: liquidation cascades that wick the price below its fair level. On DEXes, tokens that
**no centralized perp venue lists** still suffer forced selling: lending-market liquidations dumped into AMMs, panic exits and
liquidity pulls. AMM pools are arbitraged back to fair value, but wicks happen inside the day. Resting **on-chain limit orders**
(CoW limit orders on Base/Arbitrum/BSC, Jupiter limit orders on Solana) can sit under the price as #529's bids do. This is a new
universe: #529 so far covered CEX perps and Luno spot only.

**Stage 0 (desk):**
- Gasless limit orders exist on CoW (EVM) and Jupiter (Solana). Both are open to anyone with a wallet; no KYC; not on the SC list as
  venues.
- Exit by market swap at the close (#389) or the next close (#522).
- **Bot policy:** both are public protocols with public APIs.

**Data:** GeckoTerminal (free).
- **Pools:** top pools by 24 h volume, pages 1–10 (about 200 pools), on **base, solana, arbitrum and bsc**.
- **Daily OHLCV** in USD: up to 1,000 days.
- **Keep one pool per base token** (the highest volume). **Exclude** stablecoins and wrapped majors (USDC, USDT, DAI, USDe, ETH,
  WETH, BTC, WBTC, cbBTC, SOL, WSOL, BNB, WBNB, HYPE), and any token whose symbol is a Hyperliquid perp (HL candle universe, with
  the `k` prefix stripped).
- **Known bias:** today's top pools are survivors, which biases a long-only rule **upward**. A Stage 1 fail is therefore strong
  evidence. A pass would only be good enough for a forward log, never for money.

**Rule:**
- #529 exactly (WK2):
  - #389 bid at the previous close × 0.85, exit at the close;
  - #522 bid at the previous close × (1 − clip(4σ30, 5%, 30%)), exit at the next close;
  - a coin-day where both fill counts as #522;
  - $15K pot, per-fill cap $1,500, size ≤ 1% of the day's USD volume.
- **Costs:** 0.5% per side (pool fee plus limit-order fee) and 0.5% slippage on the exit swap.
- **Harsh case:** price must trade 2% through the bid, costs × 3.

**Stages** (judged on harsh fills):
- **Stage 1 (kill-only):** fills before 2026-01-01. KILL if n ≥ 30 and mean ≤ 0.
- **Stage 2:** 2026-01-01..2026-11-25.
  - **PASS** = n ≥ 30, mean ≥ +0.3%/fill, t ≥ 2, ≥ $3,000/yr on the $15K pot, and positive without the best day.
  - A pass is good only for a **forward log** (survivorship), not money.

```
uv run python -m scripts.batch_nf47_20261129 | tee docs/jx_runs/batch_nf47_20261129.txt
```

## Addendum 1 (2026-11-29, written before the data arrived): data-quality rules and diagnostics
Thin DEX pools have gaps and stray prints that CEX data does not. The engine (`R1._fills`) assumes consecutive daily bars. Added rules:
- **Contiguity:**
  - a fill day counts only if the previous bar is the previous calendar day;
  - #522 also needs the 31 bars before the fill day to be consecutive days, so σ30 is a 30-day measure;
  - the #522 exit bar must be the next calendar day, otherwise the fill is dropped.
- **Volume floor:** fill days need USD volume ≥ **$50,000** and ≥ **100 × the fill size**. This rejects single-print lows in pools
  with no depth.
- **Pool coverage:** pools with fewer than 60 bars are dropped.
- **Diagnostics** (reported, not part of the verdict rule):
  - share of Stage 2 P&L from the top 10 fills;
  - fills and mean by network;
  - Stage 1 and Stage 2 date spans (GeckoTerminal's free history may be short).
- **Verdict rule and costs: unchanged.**

## Result (2026-11-29; `docs/jx_runs/batch_nf47_20261129.txt`, re-run identical): **FAIL**
**Data:** GeckoTerminal's free API served at most **~184 days** per pool, not the 1,000 requested.
- 496 pools: Solana 181, BSC 139, Base 112, Arbitrum 64.
- Only 157 have ≥ 60 bars, and Stage 1 (before 2026) has no fills.

**Stage 2 (2026, harsh):** 732 fills, mean **−1.83%** (t −2.32), 37% winners, −$23K/yr.
- By network: BSC −2.49% (564), Arbitrum −3.45% (40), Solana −0.33% (27), Base +2.11% (101).
- The fail comes **despite** the survivorship bias in its favour.

**Reading:** DEX-only tokens that wick 15% or more keep falling. Their forced sellers are not mechanical liquidations (these tokens
have no perps or lending markets), so a wick is information, not a temporary dislocation. This supports the re-evaluation: #529 works
only where the forced seller is a liquidation engine.
