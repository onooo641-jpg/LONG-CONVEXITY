# Radar summary 2026-12-06

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9191
- S1 reward pools: 1206
- S3 Merkl live: 670
- S4 governance hits: 60
- pages fetched ok: 1888
- pages total: 1936
- candidates surviving to ranking: 73
- of which all five filter parts verified: 17
- near-miss rows total: 26013

## Near-miss by stage/reason (top)

- first_pass / below threshold: 24903
- quality / DefiLlama outlier flag: 294
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 293
- filter / F4 price exposure, needs hedge: 188
- filter / F5 TVL < $1,000,000: 120
- deep / F2 not long-lived: 53
- deep / F1 reward not persistent: 51
- quality / implausible APR > 1000%: 29
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-22): 5
- gone / disappeared from source (last seen 2026-11-26): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho | Ethereum | LEND Supply USDC on USD3l/USDC 86% | 2,041 | 3,724,401 | 20.0 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 7,254 | 14,730,615 | 18.0 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 828 | 1,760,012 | 17.2 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 4,467 | 9,594,447 | 17.0 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 916 | 3,005,913 | 11.1 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,146 | 4,154,493 | 10.1 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 670 | 2,488,352 | 9.8 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 413 | 1,631,664 | 9.2 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,742 | 6,965,458 | 9.1 | fail | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 294 | 1,195,747 | 9.0 | fail | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,132 | 4,622,426 | 8.9 | unverified | unverified | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 336 | 1,435,370 | 8.5 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 979 | 4,465,624 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 10,460 | 47,724,605 | 8.0 | unverified | pass | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,275 | 6,140,182 | 7.6 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 411 | 2,012,909 | 7.5 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,268 | 6,307,198 | 7.3 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 650 | 3,246,748 | 7.3 | pass | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 456 | 2,344,082 | 7.1 | unverified | pass | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 17,921 | 93,444,073 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| dolomite | Ethereum | USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D | 206 | 1,080,820 | 7.0 | pass | pass | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 220 | 1,168,837 | 6.9 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 367 | 2,012,783 | 6.7 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 220 | 1,210,630 | 6.6 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 197 | 1,100,694 | 6.5 | pass | pass | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.96%/yr over 90 d, TVL $1,334,823, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.27%/yr over 90 d, TVL $1,168,837, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.93%/yr over 90 d, TVL $1,631,664, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- grants.ssvnetwork.eth: [active] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [active] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [active] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [active] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [active] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7
- sdcrv-gov.eth: [closed] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
- sdcrv-gov.eth: [closed] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xf4be48fa2db26bd0c656c46ffa1bbf9dc016375d450e2ebfb03958a19b38aca0
- sdcrv-gov.eth: [closed] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xac477220192616147c2bf87b66e023e407887753147ad4fe077ec1a548e1c2d1
- sdcrv-gov.eth: [closed] Kill emissions for the following pools on Ethereum mainnet: sDUSDfrxUSD (0x6cfD300bF4e3F879ba0C33c800 https://snapshot.org/#/sdcrv-gov.eth/proposal/0x90ee86ed0a94c31616b81867433ff7fd5f8de8300aaecc992fd29222ddd1d46f
- sdcrv-gov.eth: [closed] Activate fxSAVE/fxUSD LlamaLend V2 on Ethereum: set a 3,000,000 fxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3ee038ea3b9cf25d29c1e0c8562dc5d891ae5e68800dec97bb8221360ecf81be
- sdcrv-gov.eth: [closed] Activate USD3/frxUSD LlamaLend V2 on Ethereum: set a 2,500,000 frxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x58180ee0462779cfe2addf37e96f033f6797c5e00b33a0406f23949d01164598
- pantherprotocol.eth: [closed] PIP-45: Activating Internal Transfers, Updating the Token Whitelist and Rewards for the Polygon Zone, https://snapshot.org/#/pantherprotocol.eth/proposal/0x5af096b01a8703c292569e564a17e800c54315b0b2ce1900e6c01ca0d506ef72
- sdcrv-gov.eth: [closed] Add a gauge for the following FXSwap pool on Ethereum mainnet: fynd-pilot wethusdc https://snapshot.org/#/sdcrv-gov.eth/proposal/0xbb27d57f03759035c305a479580c30500d4d3a1c983d675044ce600a1081b28f
- snapshot.dcl.eth: [closed] Add the location 97,56 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xabcc04d620a21e763d4d2a77681aeaf3d16ebfe71cbde875e713c919e447854f
- shapeshiftdao.eth: [closed] SCP-228: Accept and distribute the Zcash retroactive grant for ShapeShift's Zcash work https://snapshot.org/#/shapeshiftdao.eth/proposal/0x8c5cc561d880b798dc82ebd451690237c671d64252f91b0ca2506c393577bec9
- sdcrv-gov.eth: [closed] Kill emissions for ETH+/ETH pool(0x7fb53345f1B21aB5d9510ADB38F7d3590BE6364b) on Ethereum mainnet. https://snapshot.org/#/sdcrv-gov.eth/proposal/0x6f429476abe8eb8b50b082cf22505e3f6be34b917b52d81d53f5d6b363e5be15
- sdcrv-gov.eth: [closed] Add a gauge for the following pool: MET/WETH on Mainnet (Metronome DAO) REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0xc96d84e7a7a9c2ea4ea8659b4ce7b509d3b271577734665dbd6f8aa2fca1e2fd
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswapNG pool: bdUSD/MUSD on Mainnet (Bitcoin Dollar  REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0x531139312e5b87db43061bbcea2b66cb060b7dcae076a35289d26a475373725c
- cowgrants.eth: [closed] Grant Application: CoW BYOS Security Audit https://snapshot.org/#/cowgrants.eth/proposal/0x3357a1a4f928a337883e7fbbe01d2235067c3e7a2a2e4a2696bb9aaebfce9038
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswap-NG pool: DOLA/sinvUSD [ https://snapshot.org/#/sdcrv-gov.eth/proposal/0xb6192d05068cf9ebecb2c52057c267e3f3817a1dda8f89e2db623122c68de76e
- sdcrv-gov.eth: [closed] Update gauge implementations on the stableswap-ng, twocrypto-ng and tricrypto-ng factories and on the https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3c0e84ef6ae492abe2b54aede41e4555ca7907f364aad46f0f613540ecfe7410
- sd-yieldbasis.eth: [closed] 63# Move 2.5M YB to a multisig managing incentives for the YB/crvUSD pair https://snapshot.org/#/sd-yieldbasis.eth/proposal/0xefe4c53029244c091751001b65b884cefc6199cb0ec6a7a2dddb64c5a9f0f97f
- assangedao.eth: [closed] AIP-22: Perpetual Fund grants, paid in $JUSTICE https://snapshot.org/#/assangedao.eth/proposal/0x08acb047d8f67bdfd35ba35df1b501238f8440f2cf2b72a76be2d2d3b42a8fa5
- sdfxn.eth: [closed] Gauge vote FXN - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xe7837bf1209b388558d4e2beed0160f73cde4fad79a7fe4012849c93195614b3

## Prop-firm rule/price changes today: 150 pages

- **The5ers** https://the5ers.com/: I have had multiple payouts from the5ers. Each one was smooth. Plus, trading conditions are great 🙂
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,976+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: ��m��� �zjZN�u͉�O ��s�'=����%��Ȍ��ڨdw��~�1#c�Y��$7�̾1�slh�����q��Q�2Oe�Tn�����J�Z/�4�$��9�%�+�f�صn��ٟMz���t��5Ǖ�iI�� ��nW�}�Աt�Z
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures - Goat Daily - 1-Step 150K $458.00 / Goat Funded Futures - Goat Daily - 1-Step 100K $318.00 / Goat Funded Futures - Goat Daily - 1-Step 50K $198.00
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries Firm Ov / BrightFunded Futures - BrightCore - 1 Step 150K $460.00 / BrightFunded Futures - BrightCore - 1 Step 100K $340.00
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,752.30 / $1,689.30 / $522.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,752.30 / $1,689.30 / $522.00
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $1,768.80
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **E8 Markets** https://e8markets.com/e8-traders-stories: 15h ago $5,000 Perpetual +$103 / 15h ago $5,000 Perpetual +$102 / 17h ago $2,000 Perpetual +$135
- **HyroTrader** https://hyrotrader.com/transparency/: $9,904,766 / $1,850,690 / $497,629
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $1,768.80
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Eligible payout requests are processed within 24 business hours. Payouts aren't processed at weekends or on holidays.
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568582-what-changes-between-evaluation-and-sim-funded: How to request a payout, step by step

## Page changes today: 82 with real text changes (76 navigation-only)

- FundedNext Futures (firm) https://fundednext.com/futures: +0 / -2 lines
- FundedNext (firm) https://fundednext.com/: +1 / -0 lines
- Breakout (firm) https://breakoutprop.com/: +0 / -2 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +7 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +15 / -15 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +54 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +31 / -39 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +13 / -33 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +10 / -27 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +2 / -2 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +17 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +7 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +12 / -12 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +13 / -13 lines
- FundedNext Futures (firm_sub) https://fundednext.com/terms-of-service: +37 / -44 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cookie-policy: +1 / -0 lines
- Breakout (firm_sub) https://www.breakoutprop.com/article/mastering-drawdown-a-guide-to-equity-limits-at-breakout/: +0 / -2 lines
- Breakout (firm_sub) https://www.breakoutprop.com/terms-of-use/: +0 / -2 lines
- Breakout (firm_sub) https://www.breakoutprop.com/privacy-policy/: +0 / -2 lines
- Breakout (firm_sub) https://www.breakoutprop.com/refer-a-friend-terms-and-conditions/: +0 / -2 lines
- Breakout (firm_sub) https://www.breakoutprop.com/pricing/: +0 / -2 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +70 / -70 lines
- BrightFunded (firm_sub) https://futures-help.brightfunded.com/en/articles/17666633-futures-vs-cfd-which-one-is-for-me: +1 / -0 lines
- Audacity Capital (firm_sub) https://audacitycapital.co.uk/funded-trader-program/: +20 / -20 lines
- HyroTrader (firm_sub) https://hyrotrader.com/transparency/: +15 / -15 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17704094-rule-violations-and-account-status: +0 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 9

### Stablecoin depegs (3)
- MUSD: Mezo USD at $0.9784, circulating $18,566,364 https://defillama.com/stablecoin/mezo%20usd
- USDX: Hex Trust USDX at $0.9837, circulating $14,920,232 https://defillama.com/stablecoin/hex%20trust%20usdx
- USDV: Solomon USDv at $1.0876, circulating $10,447,075 https://defillama.com/stablecoin/solomon%20usdv

### Extreme funding (1)
- STRK: funding -125%/yr, open interest $21,476,169 https://app.hyperliquid.xyz/trade/STRK

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- morpho: MIP XXX - Enable a liquidation cursor of 0 on Morpho Midnight https://forum.morpho.org/t/mip-xxx-enable-a-liquidation-cursor-of-0-on-morpho-midnight/2551
- lido: LEGO Grant Proposal: Lodestar Remote-Signer https://research.lido.fi/t/lego-grant-proposal-lodestar-remote-signer/12265

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 476
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 624 transfers, COW price 0.0808969955, $637,293 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:judging': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $44893.337115
- N10 wick paper (#389 S2c): 185 fills since 2026-12-01; mean net -3.32%; paper P&L $-132; new today 8
- N10b wick paper (#520 S2c): 161 fills since 2026-12-01; mean net -1.68%
- N10c minute check: 346 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 2 fills since 2026-12-01; mean net -8.80%
- N14 hourly cascade paper (#569 S2c): 235 trades since 2026-12-01; mean net -1.67%
- N15 Paradex wick paper (#636): 18 fills since 2026-12-01; mean net 2.97%; paper P&L $-104
- N16 dTAO snapshots (#627/#626): 6 days logged; 135 subnets today (block 9662556)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 873 fills since 2026-12-01; mean net -4.20%; by venue {'aster': 476, 'extended': 242, 'backpack': 74, 'dydx': 43, 'pacifica': 38}
- N19 #529 on Luno MY (D5): 64 fills since 2026-12-01; mean net 0.42%
- N20 HyperEVM gaps (NF29 S2): trades logged 25417, HL minutes 7803 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 219
- N22 DEX new-pool bids (NF42): pools known 1258, scored today 32, fills today 2
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 5 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 5 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 9 on pages today, 0 new
