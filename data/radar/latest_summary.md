# Radar summary 2026-12-21

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9307
- S1 reward pools: 1470
- S3 Merkl live: 794
- S4 governance hits: 64
- pages fetched ok: 2346
- pages total: 2419
- candidates surviving to ranking: 90
- of which all five filter parts verified: 19
- near-miss rows total: 38937

## Near-miss by stage/reason (top)

- first_pass / below threshold: 37384
- quality / DefiLlama outlier flag: 478
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 359
- filter / F4 price exposure, needs hedge: 208
- filter / F5 TVL < $1,000,000: 165
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 67
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-12-14): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,751 | 9,663,190 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,626 | 7,200,888 | 18.4 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,841 | 4,614,572 | 14.6 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 638 | 1,808,975 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,873 | 16,546,111 | 10.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 12,944 | 45,079,595 | 10.5 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 467 | 1,787,031 | 9.5 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,107 | 4,333,478 | 9.3 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 307 | 1,245,652 | 9.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 842 | 3,443,521 | 8.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 703 | 2,981,370 | 8.6 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 822 | 3,581,225 | 8.4 | pass | unverified | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 236 | 1,054,975 | 8.1 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 16,982 | 77,479,564 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,923 | 104,584,993 | 8.0 | unverified | pass | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 596 | 2,743,729 | 7.9 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 552 | 2,775,064 | 7.3 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Arbitrum | USDG-USDC CL1 - dynamic fee reward tokens ['0x436a | 221 | 1,140,073 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,569 | 128,109,503 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 292 | 1,524,113 | 7.0 | fail | fail | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 219 | 1,146,342 | 7.0 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,096 | 10,998,129 | 7.0 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 564 | 3,021,873 | 6.8 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 401 | 2,197,107 | 6.7 | unverified | pass | True | True | unverified-onchain |
| usual-usd0 | Ethereum | BUSD0 nan reward tokens ['0xC4441c2BE5d8fA8126822B | 82,928 | 467,497,386 | 6.5 | pass | pass | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 12.71%/yr over 90 d, TVL $1,054,975, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.47%/yr over 90 d, TVL $8,600,083, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.10%/yr over 90 d, TVL $2,743,729, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- comp-vote.eth: [closed] The Release of the First Growth and Incentives Tranche https://snapshot.org/#/comp-vote.eth/proposal/0xbd4b3fa7b0a8dc2428976ed3ce9a3d7450d50f02ca2a67fb89408a50c05f7639
- sdfxn.eth: [active] Gauge vote FXN - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0x27279a388042af7643402e24138c4770eabc37bea0b30153453a8650ad796ce3
- sd-yieldbasis.eth: [active] Gauge vote YB - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x3bdd1eaf3f8ac240abb4f5b74518a518708a724d76f76d63856d891ac27668aa
- sdfxs.eth: [active] Gauge vote FXS - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0xafb1d39a52449812562625565705560a69948403c7e3277d97a5aa487fe72d14
- sdcrv.eth: [active] Gauge vote CRV - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x1493d7c7b7b5c2343aa31880beb7e170327adf16dddc8ff99a2c1181c7f7be47
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 51) https://snapshot.org/#/beets-gauges.eth/proposal/0xa30b4fe347288136ce15847119015ec842a0d8f1b4fcd20288bc54775b5d8895
- 1inch.eth: [closed] [1IP-109] 1inch Public Policy & Regulatory Engagement Grant Proposal 2027 https://snapshot.org/#/1inch.eth/proposal/0x19a12ee0563fb4e38635b472170d183c1ddcef0224fa273d4f2cc7d0015da6e8
- tokenlon.eth: [closed] TIP 44: Tokenlon Core Contributors Grant（Tokenlon 核心贡献者资助计划） https://snapshot.org/#/tokenlon.eth/proposal/0x2eb6df3a76a86d06fb6f9fa1aa06455aa48ddc469579ccbf19865187b89ca2a5
- plantswap.eth: [closed] Proposal to move most PLANT rewards from the CAKE Vertical Garden to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x05248efcfc107aba0d21e072e7edb9e516d1ac36b23839dc8342a5292269131c
- lido-snapshot.eth: [active] 2027 Ecosystem Grant Request (EGG): Executing GOOSE-4 https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d
- 1inch.eth: [closed] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [active] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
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

## Prop-firm rule/price changes today: 311 pages

- **Tradeify** https://tradeify.co/: 5-payout challenge / $50,000 / $10K
- **Alpha Futures** https://alpha-futures.com/: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **The5ers** https://the5ers.com/: $50K 20% $100K
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,657+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 28 Offers 0 Announcements 3 Payouts New Discussions 0
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **Traders Launch** https://traderslaunch.com/: Get Premium from $74.25 / Get Static from $89.25 / Get Rapid from $55.31
- **The5ers Futures** https://the5ers.com/futures/: $97 One Time / $57 One Time / $97 One Time
- **DayTraders** https://daytraders.com/help/articles/17684752-s2f-payouts: S2F Consistency
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 1 Signature 10K 4 payouts / 2 Signature 20K 3 payouts / 3 Signature 10K 2 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $466.40 / $568.31
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on).
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $3,453.13 / $3,200.00 / $960.00
- **Alpha Futures** https://alpha-futures.com/ops-003: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://help.alpha-futures.com/en/articles/11632512-standard-account-overview: $149/month / $249/month / $129
- **Blue Guardian** https://www.blueguardian.com/payouts: $181.56 / $133.99 / $59.13
- **FundedNext** https://fundednext.com/terms-of-service: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **The5ers** https://the5ers.com/terms-and-conditions/: c. Updated or ongoing Exchange & Market Data Fees shall not be automatically deducted from the User’s account balance. Instead, such fees sh
- **E8 Markets** https://e8markets.com/e8-traders-stories: 15h ago $25,000 Classic Markets +$187 / 19h ago $5,000 Perpetual +$128 / 19h ago $10,000 Perpetual +$101
- **HyroTrader** https://hyrotrader.com/transparency/: $10,167,540 / $1,991,616 / $1,474
- **Crypto Fund Trader** https://cryptofundtrader.com/terms-and-conditions/: ��a�g����ԯV%)m�U�2X��%�6ȅ�^Gq�$�z�;؅;w�1K������_߁g��V�ʇ�~z z�i-�D�9$5s�nO�d�̊p�Y��..���Foۭ�;5o 2�"�t$�C�
- **DayTraders** https://daytraders.com/payouts: $2,000 / $2,000 / $2,000
- **Traders Launch** https://traderslaunch.com/results: $590.54 / $590.54
- **Trade The Pool** https://tradethepool.com/terms-and-conditions/: c. Updated or ongoing Exchange & Market Data Fees shall not be automatically deducted from the User’s account balance. Instead, such fees sh
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/13106558-all-product-overviews-e8-one-vs-e8-zero-vs-e8-pro-vs-e8-signature-vs-e8-classic: Maximum of 4 payouts per account / Maximum of 4 payouts per account
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2L Consistency
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $2,359.96 / $2,218.78 / $1,499.80
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $3,453.13
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 1 Signature 10K 4 payouts / 2 Signature 20K 3 payouts
- **Tradeify** https://tradeify.co: 5-payout challenge / $50,000 / $10K
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://help.alpha-futures.com/en/articles/9492068-monthly-subscription: 50k Advanced Evaluation $209/month, Zero Evaluation $169/month, Standard Evaluation $149 / 100k Advanced Evaluation $349/month, Zero Evaluation $279/month, Standard Evaluation $249/month
- **Alpha Futures** https://help.alpha-futures.com/en/articles/9492077-reset: $129 / $209 / $299
- **Alpha Futures** https://help.alpha-futures.com/en/articles/19007898-static-account-overview: Withdraw up to 50% of your profits every 5 winning days of $100 or more. / Withdraw up to 50% of your profits every 5 winning days of $100 or more. / Withdraw up to 50% of your profits every 5 winning days of $100 or more.
- **Top One Futures** https://help.toponefutures.com/en/articles/13904864-elite-daily-v2-maximum-account-rules: Elite Daily V2 – Daily Payout Rules
- **Audacity Capital** https://audacitycapital.co.uk/de/terms-and-conditions/: Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gratis. Kode: / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr
- **Audacity Capital** https://audacitycapital.co.uk/de/prohibited-trading-practices/: Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gratis. Kode: / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr
- **Audacity Capital** https://audacitycapital.co.uk/de/whistleblower-policy/: Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gratis. Kode: / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr
- **Audacity Capital** https://audacitycapital.co.uk/de/fake-review-policy/: Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gratis. Kode: / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gratis. Kode: / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr / Kode: XMAS Weihnachtsangebot — 20 % RABATT auf alle Programme. Bei ausgewählten Challenges gibt es beim Kauf einer Challenge eine weitere gr
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $2,359.96 / $2,218.78 / $1,499.80
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $2,359.96 / $2,218.78 / $1,499.80
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $2,359.96 / $2,218.78 / $1,499.80

## Page changes today: 235 with real text changes (88 navigation-only)

- Tradeify (firm) https://tradeify.co/: +38 / -73 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +5 / -4 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +5 / -5 lines
- FXIFY (firm) https://fxify.com/: +5 / -4 lines
- The5ers (firm) https://the5ers.com/: +8 / -7 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +14 / -13 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +85 / -63 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +29 / -29 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +8 / -8 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +63 / -58 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +4 / -8 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +5 / -5 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684752-s2f-payouts: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684746-eod-drawdown: +1 / -0 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +1 / -0 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +39 / -29 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +5 / -9 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717214-can-i-do-copy-trading: +5 / -23 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8772868-what-strategies-are-not-allowed: +5 / -9 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +24 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +16 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +16 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +7 / -7 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/ops-003: +1 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 5

### Extreme funding (1)
- TRUMP: funding -144%/yr, open interest $8,801,024 https://app.hyperliquid.xyz/trade/TRUMP

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (3)
- 1inch Fusion resolvers: changed: Updated over 3 weeks ago https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 899 transfers, COW price 0.1, $1,403,352 to 85 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $45405.939532699995
- N10 wick paper (#389 S2c): 201 fills since 2026-12-01; mean net -2.91%; paper P&L $328; new today 1
- N10b wick paper (#520 S2c): 167 fills since 2026-12-01; mean net -1.35%
- N10c minute check: 368 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 10 fills since 2026-12-01; mean net -4.73%
- N14 hourly cascade paper (#569 S2c): 264 trades since 2026-12-01; mean net -1.37%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 21 days logged; 142 subnets today (block 9770171)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1138 fills since 2026-12-01; mean net -3.84%; by venue {'aster': 647, 'extended': 297, 'backpack': 80, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 77 fills since 2026-12-01; mean net 1.12%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 599
- N22 DEX new-pool bids (NF42): pools known 2706, scored today 30, fills today 3
- N23 SC alert watch: 2 watch-term matches; new this check 0
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
