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
