# Radar summary 2026-12-28

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9360
- S1 reward pools: 1411
- S3 Merkl live: 844
- S4 governance hits: 56
- pages fetched ok: 2305
- pages total: 2388
- candidates surviving to ranking: 76
- of which all five filter parts verified: 18
- near-miss rows total: 44130

## Near-miss by stage/reason (top)

- first_pass / below threshold: 42487
- quality / DefiLlama outlier flag: 490
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 390
- filter / F4 price exposure, needs hedge: 216
- filter / F5 TVL < $1,000,000: 171
- deep / F1 reward not persistent: 69
- deep / F2 not long-lived: 69
- quality / implausible APR > 1000%: 62
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 7,419 | 10,618,645 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,768 | 4,232,387 | 15.2 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,815,139 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,894 | 16,697,458 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,387 | 46,816,373 | 10.4 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 342 | 1,339,350 | 9.3 | pass | unverified | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,554,509 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 789 | 3,398,765 | 8.5 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 853 | 3,677,766 | 8.5 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 689 | 2,976,286 | 8.4 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 789 | 3,481,690 | 8.3 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,594 | 93,960,740 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 19,529 | 89,101,177 | 8.0 | unverified | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 562 | 2,562,270 | 8.0 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 349 | 1,693,344 | 7.5 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 620 | 3,027,002 | 7.5 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 393 | 1,999,673 | 7.2 | unverified | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,516 | 133,047,055 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 310 | 1,695,270 | 6.7 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 201 | 1,111,165 | 6.6 | pass | pass | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 249 | 1,384,093 | 6.6 | fail | fail | True | True | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 1,886 | 11,371,095 | 6.1 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 889 | 5,373,947 | 6.0 | fail | fail | True | True | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 569 | 19,716,872 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.46%/yr over 90 d, TVL $12,933,480, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.15%/yr over 90 d, TVL $3,481,690, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- curve-dex (Ethereum) FRXUSD-MSUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 5.69%/yr over 90 d, TVL $5,937,672, pool 54a73b0a-d1f0-4a82-9e9f-2a6520351527

## Governance proposals mentioning incentives (last 45d, newest 25)

- comp-vote.eth: [closed] The Release of the First Growth and Incentives Tranche https://snapshot.org/#/comp-vote.eth/proposal/0xbd4b3fa7b0a8dc2428976ed3ce9a3d7450d50f02ca2a67fb89408a50c05f7639
- sdfxn.eth: [closed] Gauge vote FXN - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0x27279a388042af7643402e24138c4770eabc37bea0b30153453a8650ad796ce3
- sd-yieldbasis.eth: [closed] Gauge vote YB - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x3bdd1eaf3f8ac240abb4f5b74518a518708a724d76f76d63856d891ac27668aa
- sdfxs.eth: [closed] Gauge vote FXS - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0xafb1d39a52449812562625565705560a69948403c7e3277d97a5aa487fe72d14
- sdcrv.eth: [closed] Gauge vote CRV - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x1493d7c7b7b5c2343aa31880beb7e170327adf16dddc8ff99a2c1181c7f7be47
- beets-gauges.eth: [closed] Beets Sonic gauge vote (Round 51) https://snapshot.org/#/beets-gauges.eth/proposal/0xa30b4fe347288136ce15847119015ec842a0d8f1b4fcd20288bc54775b5d8895
- 1inch.eth: [closed] [1IP-109] 1inch Public Policy & Regulatory Engagement Grant Proposal 2027 https://snapshot.org/#/1inch.eth/proposal/0x19a12ee0563fb4e38635b472170d183c1ddcef0224fa273d4f2cc7d0015da6e8
- tokenlon.eth: [closed] TIP 44: Tokenlon Core Contributors Grant（Tokenlon 核心贡献者资助计划） https://snapshot.org/#/tokenlon.eth/proposal/0x2eb6df3a76a86d06fb6f9fa1aa06455aa48ddc469579ccbf19865187b89ca2a5
- plantswap.eth: [closed] Proposal to move most PLANT rewards from the CAKE Vertical Garden to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x05248efcfc107aba0d21e072e7edb9e516d1ac36b23839dc8342a5292269131c
- lido-snapshot.eth: [closed] 2027 Ecosystem Grant Request (EGG): Executing GOOSE-4 https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d
- 1inch.eth: [closed] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [closed] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
- concentratordao.eth: [closed] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/concentratordao.eth/proposal/0xce9f67d0506c1899ed1ed8d2f6690604087b001e9d574587b06635764aff7329
- sdcrv-gov.eth: [closed] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/sdcrv-gov.eth/proposal/0x4d1c86c65be31be6932ebbb78630e11d585db68094d25add861e4c514d3ca35a
- plantswap.eth: [closed] Proposal to sell Foundation PLANT rewards at a fixed price https://snapshot.org/#/plantswap.eth/proposal/0x02525d8ab67902a0abdf1b71714d1cf1abea4c77923bc519e00a4b42efaea91c
- plantswap.eth: [closed] Reallocate CAKE Garden rewards to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x39e12a165b54ebc5a5330f40530be025e2ee535cceb7bf4ad7f143c1e41a07b7
- plantswap.eth: [closed] Concentrate PLANT farm rewards in the PLANT-BNB pool https://snapshot.org/#/plantswap.eth/proposal/0x980ff17b8cf8eafc71153b7be57fbdb44a7c6091dde72fd8ae8221eaa14f4fbb
- snapshot.dcl.eth: [closed] Add the location -22,25 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x2d410eeb2d538ec30aaae044dfc78bae0735c3ad5adc86bd32e035371008c0e3
- sdcrv-gov.eth: [closed] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
- sparkfi.eth: [closed] SAEP-27: Update SubProxy Management to Fund stSPK Staking Rewards from SPK Buybacks https://snapshot.org/#/sparkfi.eth/proposal/0xb061c43bda4dcef0fc170b6f9f94d246d3bb24bf811b197d2daf009c86d18664
- grants.ssvnetwork.eth: [closed] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [closed] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [closed] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [closed] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [closed] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7

## Prop-firm rule/price changes today: 196 pages

- **Funded Futures Family** https://www.fundedfuturesfamily.com/: Prices include code FFONE. The % off is on the TruTik price; WealthCharts is $16 more per account and Tradovate is $32 more. The large price
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,927+ traders
- **BrightFunded** https://brightfunded.com/: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **Crypto Fund Trader** https://cryptofundtrader.com/: &)��f�"aR�A7� �t �n7�x�$3⪿��>��E��c]w�Y����
- **The Trading Pit** https://thetradingpit.com/: $5K CFD Challenges excluded
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **AquaFunded Futures** https://aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime Legal / 1 Signature 5K 4 payouts / 2 Signature 10K 3 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $1,171.31
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,125.36 / $1,680.66
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,125.36 / $1,680.66
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / No DLL. No consistency rule. No ceiling. / $6,354.30
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,022.74 / $1,495.45 / $1,711.60
- **FundedNext Futures** https://fundednext.com/privacy-policy: 10. Do We Use Automated Processing, Profiling or Make Significant Decisions? / This Notice is intended to provide transparency regarding our processing activities. It should be read together with our Terms and Condition / Address: AI Robotics Hub, Executive Office-7, Ajman Free Zone, Ajman, UAE
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **E8 Markets** https://e8markets.com/e8-traders-stories: 11h ago $50,000 Classic Markets +$750 / 2d ago $5,000 Perpetual +$190 / 2d ago $25,000 Perpetual +$108
- **BrightFunded** https://brightfunded.com/payouts: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** https://brightfunded.com/terms-and-conditions: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** https://brightfunded.com/privacy-policy: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $850 / $1,002 / $1,200
- **HyroTrader** https://hyrotrader.com/transparency/: $10,288,134 / $2,055,869 / $1,460
- **AquaFunded Futures** https://aquafunded.com/forex-funded-account: 50% OFF + $100
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $3,872.25 / $1,525.36 / $7,263.10
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $6,354.30 / $2,546.16 / $4,022.40
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8528346-keys-to-managing-your-funded-account: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime Legal / 1 Signature 5K 4 payouts / 2 Signature 10K 3 payouts
- **BrightFunded** https://www.brightfunded.com/: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** https://www.brightfunded.com/payouts: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/payouts: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/terms-and-conditions: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/privacy-policy: 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout / 30% Off + Free Account Upon Payout
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $850 / $1,002 / $1,200
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $850 / $1,002 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $850 / $1,002 / $1,200
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $850 / $1,002 / $1,200
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $850 / $1,002 / $2,131
- **AquaFunded Futures** https://www.aquafunded.com: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **AquaFunded Futures** https://www.aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $3,872.25 / $1,525.36 / $7,263.10
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $3,872.25 / $1,525.36 / $7,263.10
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $3,872.25 / $1,525.36 / $7,263.10

## Page changes today: 145 with real text changes (63 navigation-only)

- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +4 / -4 lines
- FXIFY (firm) https://fxify.com/: +7 / -8 lines
- The5ers (firm) https://the5ers.com/: +7 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +36 / -34 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +52 / -53 lines
- The Trading Pit (firm) https://thetradingpit.com/: +5 / -2 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +35 / -37 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +30 / -6 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +6 / -3 lines
- Traders Launch (firm) https://traderslaunch.com/: +38 / -38 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +7 / -0 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -2 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +5 / -5 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +9 / -9 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +7 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +21 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +28 / -16 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +22 / -22 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +0 / -4 lines
- FundedNext Futures (firm_sub) https://fundednext.com/terms-of-service: +1 / -1 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfd-challenge-terms: +1 / -1 lines
- FundedNext Futures (firm_sub) https://fundednext.com/futures-challenge-terms: +2 / -2 lines
- FundedNext Futures (firm_sub) https://fundednext.com/instant-account-terms: +3 / -3 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +39 / -64 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cookie-policy: +18 / -44 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 5

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $250,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- morpho: [RFC] Curb Grant Request: A Market-Hours Oracle Any Curator Can Deploy for Morpho's xStock Markets https://forum.morpho.org/t/rfc-curb-grant-request-a-market-hours-oracle-any-curator-can-deploy-for-morphos-xstock-markets/2637

### Malaysia access / bot-role docs / market-maker programme changes (3)
- 1inch Fusion resolvers: changed: Updated over a month ago https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1062 transfers, COW price 0.113991605, $1,528,244 to 89 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $48284.18452529999
- N10 wick paper (#389 S2c): 211 fills since 2026-12-01; mean net -2.68%; paper P&L $614; new today 1
- N10b wick paper (#520 S2c): 172 fills since 2026-12-01; mean net -0.94%
- N10c minute check: 383 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 6 trades; mean net 13.16%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 16 fills since 2026-12-01; mean net -1.32%
- N14 hourly cascade paper (#569 S2c): 279 trades since 2026-12-01; mean net -1.12%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 28 days logged; 146 subnets today (block 9820788)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1207 fills since 2026-12-01; mean net -3.51%; by venue {'aster': 700, 'extended': 312, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 774
- N22 DEX new-pool bids (NF42): pools known 3542, scored today 6, fills today 0
- N23 SC alert watch: 2 watch-term matches; new this check 0
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 14 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 12 on pages today, 1 new
- NEW The Trading Pit: 30% off   https://thetradingpit.com/
