# PREREG #815 (2026-12-01): hedged IPO allocations using pre-IPO perps (Stage 0 conditional)

**Mechanism.** Since 2025, pre-IPO perpetuals have traded on Hyperliquid HIP-3 dexes (e.g. TradeXYZ) and on GRVT before
companies list. They have priced the listing within about 3–5%.
- Sources (third-party):
  - CoinGecko tokenized-equities report, Sep 2026;
  - Coin Metrics State of the Network #367;
  - Pantera on Cerebras.
- **Example:** SpaceX priced at $135 while its perps traded around $155 (Barchart; The Block).
- **The trade:** an IPO allocation at the offer price, hedged by shorting the perp once the allocation is confirmed. That locks
  in the gap (the NF43 structure applied to stock IPOs).
- **Who pays:** underwriters, through IPO underpricing.
- **Capacity:** retail allocation rationing.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Subscribe | the IPO has a pre-IPO perp, and the perp trades above the top of the price range | before the subscription deadline |
| Hedge | short the perp for the allocated shares | when the allocation is confirmed (usually the evening before listing) |
| Exit | sell the shares and buy back the perp at the first listing day's close | listing day |

**Stage 0 (desk, 2026-12-01): CONDITIONAL. It needs facts only Jx can supply.**
- **Moomoo Malaysia:** offers US IPOs only to SC "Sophisticated Investors" (net personal assets > RM3M, income > RM300K/yr, or
  portfolio > RM1M; SC guidelines). Source: moomoo.com/my/support/topic9_564.
- **M+Global (Malacca Securities):** markets US IPOs to retail investors (The Star, 2025-04-17). But they appear to be small
  Nasdaq listings it secures directly. Those have no pre-IPO perps, so they cannot be hedged.
- **IBKR:** US-IPO eligibility for Malaysian residents is not stated publicly. It is visible in the account's IPO section.
- **Hedge venue risk:** HIP-3 dexes run on Hyperliquid, which is on the SC Investor Alert List (2026-11-03).
- **Frequency:** few IPOs have had pre-IPO perps so far (SpaceX, Cerebras; OpenAI and Anthropic have not listed). Gaps vary:
  SpaceX about +15%; Cerebras within 3%.

**Stage 1 (only once access is confirmed):** an event study of every US IPO 2025–26 that had a pre-IPO perp.
- The perp's price at the allocation hour ÷ the offer price − 1, net of fees and funding, per event.
- KILL if the median ≤ 1%.
- **ROI arithmetic:** gap × events per year must be ≥ 50%, e.g. 10% × 5 a year.

## Descriptive history (2026-12-01; n=2, not a test)
HIP-3 dex xyz daily closes (UTC), from `data/public/gate815_candles.parquet`. IPO facts are third-party:
- **SpaceX:** Wikipedia "Initial public offering of SpaceX", and Fortune 2026-06-12.
- **Cerebras:** accessipos.com.

| IPO | Offer | Perp close on allocation day | Gap a hedge locks | First-day close (no hedge) |
|---|---|---|---|---|
| SpaceX (priced 2026-06-11, listed 06-12) | $135 | $172.84 (xyz:SPCX, 06-11) | +28% before fees and funding | $160.95 (+19%) |
| Cerebras (listed about 2026-05-14) | $185 | about $289 (xyz:CBRS 05-13 close) | about +56% | $311.07 (+68%) |

- **Other pre-IPO perps** (CXMT, MiniMax, Zhipu, Unitree, Shein) are China or Hong Kong listings, outside US-IPO access.
- **Reading:** a large gap on both US events. But n=2, and whether retail allocations are reachable decides everything. Next
  step: Jx's access answer. If yes, a forward log of each new US IPO that has a pre-IPO perp.

## Closed 2026-12-01: KILL (access)
- Jx is not an SC Sophisticated Investor and has no US-IPO access through IBKR.
- M+Global's retail US IPOs are small listings with no pre-IPO perps, so they cannot be hedged.
- The mechanism stays documented (n=2: SpaceX +28%, Cerebras +56%) in case Jx's eligibility changes.
