# Batch NF46 (#764–#766): realised airdrop yield of points / pre-deposit campaigns (issuer-paid), 2024–2026 — pre-registered 2026-11-29, before any campaign figure is collected

**Why (structural; the issuer pays):**
- Protocols buy deposits with points that convert into token airdrops.
- Earlier tests (DeFi incentive rotations, #212 hedged staking) measured only the **advertised APY**. The **airdrop**, often the
  larger part of the return, was never valued.
- The question is the realised extra yield per year on deposited capital, and whether it is still worth it for recent campaigns
  (crowding decay).

**Universe (fixed now, before data; objective rule):**
- Points or pre-deposit campaigns whose depositors held **stablecoins** (#764), **ETH/LSTs** (#765) or **BTC wrappers** (#766).
- The token's TGE (first airdrop claim) falls in **2024-01-01..2026-10-31**.
- Protocol TVL at TGE is ≥ **$500M** (DefiLlama; dropped if below).

| Group | Protocols |
|---|---|
| #764 stablecoin | Ethena (ENA, S1), Usual (USUAL), Resolv (RESOLV), Falcon (FF), Spark (SPK), Elixir (ELX), Huma (HUMA), Stable (STABLE) |
| #765 ETH restaking | EigenLayer (EIGEN, S1), ether.fi (ETHFI, S1), Renzo (REZ, S1), Puffer (PUFFER, S1), Swell (SWELL), Kelp (KERNEL) |
| #766 BTC | Solv (SOLV), Lombard (BARD), Babylon (BABY), Bedrock (BR) |

Any of these that fails the TVL rule is dropped and listed. No additions after the first figure is seen.

**Measure per campaign (first season only; a later season is a separate row only if separately sized):**
- **Airdrop value** = depositor-allocated tokens (per official tokenomics or announcements; third-party news if official is
  unavailable) × price at the TGE-day close (DefiLlama coins API / CoinGecko).
- **Capital-time** = mean protocol TVL over the points window × window length in years (DefiLlama protocol TVL API).
- **Airdrop yield (annualised)** = airdrop value ÷ capital-time. This is the realised extra yield per $ deposited for an average
  depositor, on top of the advertised APY.
- **ETH/BTC groups:** reported as is. A depositor could hedge the price exposure with a perp short; the hedge cost is not modelled.

**Pass ("worth pursuing, forward"):**
- The median airdrop yield in a group ≥ **20%/yr**, **and**
- the median of that group's campaigns with TGE in 2025–26 ≥ **10%/yr** (the crowding check).
- Then a forward log of **live** campaigns: points rate, TVL, and implied value from the points' pre-market where one exists.
- **No money:** smart-contract, depeg and slashing risks need a desk review per campaign.

**Data honesty:**
- Allocation sizes and windows come from third-party or official announcements (cited per row).
- TVL and prices come from DefiLlama.
- Rows whose airdrop share cannot be found are dropped and counted.

**Script/output:** `scripts/batch_nf46_20261129.py` → `docs/jx_runs/batch_nf46_20261129.txt`, re-run identical.

## Result (2026-11-29; `docs/jx_runs/batch_nf46_20261129.txt`, re-run identical): **FAIL in all three groups — points yields decayed from hundreds of %/yr (early 2024) to low single digits (2025)**

| Campaign (TGE) | Window | Mean TVL | Airdrop at TGE | Realised airdrop yield |
|---|---|---|---|---|
| Ethena S1 (2024-04) | 2024-02-19..04-01 | $899M | $631M | **611%/yr** |
| ether.fi S1 (2024-03) | 2023-11..2024-03-15 | $629M | $199M | **95%/yr** |
| EigenLayer S1 (tradable 2024-10) | 2023-06-14..2024-03-15 | $1.66B | $434M | 35%/yr |
| Renzo S1 (2024-04) | 2023-12..2024-04-26 | $942M | $117M | 35%/yr |
| Swell Voyage (2024-11) | 2023-06..2024-07 (approx) | $455M | $34M | 7%/yr |
| Puffer S1 (2024-10) | 2024-01-30..10-01 | $1.38B | $47M | 5%/yr |
| Solv S1 (2025-01) | 2024-06..12 (approx) | $1.36B | $86M | 11%/yr |
| Lombard (2025-09) | 2024-08..2025-08 (approx) | $1.45B | $43M | 3%/yr |
| Babylon (2025-04) | 2024-08..2025-03 (approx) | $4.19B | $50M | 2%/yr |
| Spark S1 pre-farm (TGE 2025-06) | 2023-08..2024-05 | $1.67B | $7.5M | 0.6%/yr (0.3% with the FAQ's 60M) |
| Resolv S1 (2025-06), **dropped by the TVL rule** | 2024-09..2025-06 | $337M | $33M | 14%/yr |

- **Dropped and counted:**
  - USUAL: no TGE price within 7 days in DefiLlama; USD0 TVL below the rule.
  - HUMA: TVL series starts after its window.
  - Falcon, Stable, Kelp, Bedrock, Elixir: depositor share or window not published.
- **Groups:**
  - **#764 stablecoin:** median 306% from 2 rows (Ethena 611%, Spark 0.6%); the 2025–26-TGE median is 0.6%. FAIL.
  - **#765 ETH:** median 34.7%, but **no campaign with a 2025–26 TGE** (registered crowding check). FAIL. The ETH-price hedge cost is
    not modelled either.
  - **#766 BTC:** median 2.7%. FAIL.
- **Reading:** points campaigns are a subsidy that crowds out fast.
  - The first big ones (Ethena, ether.fi, EigenLayer, Renzo; early 2024) paid 35–600%/yr on deposits.
  - Within months the yield fell to 2–14% as billions of farming capital piled in (Babylon's $4.2B earned 2%).
  - This is the same decay NF25 found for trading-points programmes.
- **What would still work:** being in a campaign **in its first weeks**, before TVL arrives (Ethena's 6-week shards season).
  - That cannot be identified in advance from free data, and it is the same "early and uncrowded" condition NF25 noted.
  - Not pursued as a strategy. N-radar campaign leads stay as information only.
- **Sources:**
  - allocations: The Block, Eigen Foundation blog/FAQ, Usual docs, Spark docs, ether.fi gitbook, Renzo (The Block), Puffer (The
    Block), Swell (CoinMarketCap), Solv (Binance Research/CMC), Lombard gitbook, Babylon (The Block), Resolv (Binance Research);
  - TVL and prices: DefiLlama.
