# Radar summary 2026-12-24

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9342
- S1 reward pools: 1420
- S3 Merkl live: 787
- S4 governance hits: 62
- pages fetched ok: 2337
- pages total: 2412
- candidates surviving to ranking: 86
- of which all five filter parts verified: 21
- near-miss rows total: 41197

## Near-miss by stage/reason (top)

- first_pass / below threshold: 39593
- quality / DefiLlama outlier flag: 484
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 383
- filter / F4 price exposure, needs hedge: 211
- filter / F5 TVL < $1,000,000: 169
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 68
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 6,761 | 9,677,477 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,740 | 4,596,351 | 13.8 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 639 | 1,811,099 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,933 | 16,785,684 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,223 | 46,155,199 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 344 | 1,307,901 | 9.6 | pass | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 433 | 1,743,730 | 9.1 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 876 | 3,563,336 | 9.0 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 829 | 3,414,534 | 8.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 721 | 3,009,255 | 8.8 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,543,497 | 8.6 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 237 | 1,053,849 | 8.2 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 715 | 3,211,700 | 8.1 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 23,301 | 106,308,938 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 19,403 | 88,525,210 | 8.0 | unverified | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 420 | 1,929,597 | 7.9 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SUSDS nan reward tokens ['0x865377367054516e1 | 281 | 1,309,913 | 7.8 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 644 | 3,012,549 | 7.8 | pass | pass | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 293 | 1,507,018 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,263 | 126,514,160 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 216 | 1,144,512 | 6.9 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 358 | 1,903,263 | 6.9 | fail | fail | True | True | unverified-onchain |
| usual-usd0 | Ethereum | BUSD0 nan reward tokens ['0xC4441c2BE5d8fA8126822B | 85,283 | 467,880,931 | 6.7 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 968 | 5,372,555 | 6.6 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 11.71%/yr over 90 d, TVL $1,053,849, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.48%/yr over 90 d, TVL $12,989,718, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.12%/yr over 90 d, TVL $3,211,700, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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

## Prop-firm rule/price changes today: 372 pages

- **Topstep** https://www.topstep.com/: $7,500 / $6,000 / $3,671
- **Alpha Futures** https://alpha-futures.com/: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Blue Guardian** https://www.blueguardian.com/: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Top One Futures** https://www.toponefutures.com/: $20 / $20 / Merry Christmas! You've received $20 in free store credit.
- **Goat Funded Trader** https://goatfundedtrader.com/: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,825+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: ��h��hV�:��:��Q�9�M �4��hA ��΋r Q�z{N�6DiVj��(|�V.�ѭ�A3@�񿰸cА���W�x+z���>����{����ԍY��Ӟ�����lM]��~4y�.d��Ǽ�K~$1 sٳ$�l�I�*Huwx=�m}�k�oq{
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 17 Reviews 30 Offers 1 Announcements 2 Payouts New Discussions 0 / Goat Funded Futures - Goat Static - 1-Step 25K $350.00 / Goat Funded Futures - Goat Static - 1-Step 10K $150.00
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Overview Challenges 24 Reviews 88 Offers 1 Announcements 4 Payouts New Discussions 0
- **Goat Funded Futures** https://goatfundedfutures.com/: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **Traders Launch** https://traderslaunch.com/: $5,189.40 / $935 / $908.73
- **MyFundedFutures** https://myfundedfutures.com/terms: 6.1.2.5. Your Legacy Subscription will renew every 30 days at the price you originally paid at initial purchase, unless the Company notifies
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,487.20 / $277.23 / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,110.60 / $1,256.65 / $2,066.65
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on).
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **Tradeify** https://tradeify.co/post/funded-trading-account: Tradeify is one example of how the process can differ by account type. The current Help Center separates Growth Gauntlet , Select Evaluation / Growth Gauntlet Evaluation Evaluation account sizes include 10K, 25K, 50K, 100K, and 150K. Tradeify's Growth Gauntlet page says it can be pa
- **Tradeify** https://tradeify.co/post/futures-trading-strategies-pass-prop-evaluations: This Tradeify rule is critical for success. Tradeify says noncompliance on a funded account blocks payout requests, and the Growth Gauntlet  / If the ratios are not met at review time, Tradeify says payout requests may be blocked until the account satisfies the policy. / Possible fit: Select Accounts when you need no Daily Loss Limit during evaluation but still respect the max drawdown, or Growth Gauntlet Acc
- **Alpha Futures** https://alpha-futures.com/ops-003: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Blue Guardian** https://www.blueguardian.com/faq: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/payouts: Day 11 | Elite 25K for $82.50 Code: ELITE25 / $520.93 / $436.16
- **Blue Guardian** https://www.blueguardian.com/terms-and-conditions: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/privacy-policy: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/refund-policy: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **FundedNext Futures** https://fundednext.com/cfds: $47.99 $59.99 / $ 15K / $95.99 $119.99
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **Goat Funded Trader** https://goatfundedtrader.com/legal/funded-account-disclaimer: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **Goat Funded Trader** https://goatfundedtrader.com/legal/refund-policy: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **Goat Funded Trader** https://goatfundedtrader.com/legal/complaints-policy: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **Goat Funded Trader** https://goatfundedtrader.com/legal/terms-and-conditions: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **Goat Funded Trader** https://goatfundedtrader.com/legal/privacy-policy: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,096 per payout. We provide top-notch support and superb trading conditions. Tr / 9h ago $5,000 Perpetual +$108 / 12h ago $25,000 Classic Markets +$110
- **HyroTrader** https://hyrotrader.com/transparency/: $10,232,300 / $2,021,071 / $1,467
- **QT Funded** https://qtfunded.com/faq.html: Markets, prices and trading hours / Maximum drawdown, explained with examples / QT Treasury Limited (HE 487624) Cyprus Receives your programme fee, runs identity checks (KYC) and pays your performance fees.
- **QT Funded** https://qtfunded.com/terms-of-service.html: Simulated trading only. All Programme accounts, in both the Evaluation Stage and the Funded Stage, are demonstration accounts that use simul / Not a regulated financial service. The Programmes are not financial, investment, brokerage or deposit-taking services. They are not authoris / Perpetual risk. QT Perps Trading Accounts reference perpetual futures on crypto assets, stocks, indices and commodities. These markets can m
- **Goat Funded Futures** https://goatfundedfutures.com/blog/futures-prop-firm-rules: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/refund-policy: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/terms-and-condition: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/privacy-policy: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **DayTraders** https://daytraders.com/payouts: $2,000 / $750 / $1,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,464,782 / Dec 26 $5,464,782 paid to date / Requested $900
- **Traders Launch** https://traderslaunch.com/results: $5,189.40 / $935 / $908.73
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $1,577.87 / $1,138.93 / $2,183.81
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $2,032.00 / $1,054.40 / $802.42
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **Tradeify** https://tradeify.co/post/instant-funding-vs-evaluation-prop-firm-challenges: Tradeify offers two primary capital access routes: the Evaluation Prop Firm model (Growth Gauntlet/Select) and the Instant Funding model (Li / However, the implicit cost of this model is time and psychological endurance. The trader must overcome the performance anxiety of the test i / This model is engineered for the proven trader who views the evaluation process primarily as an opportunity cost. If a professional trader k
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · Christmas BOGO XMASBOGO40 
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810136-payouts: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810138-trading-rules: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426756-reserve-account-rules: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810134-getting-started: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810137-billing-and-accounts: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810139-platforms-and-instruments: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810142-affiliates-and-competitions: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426598-kyc-verification-what-you-need-and-when: Day 11 | Elite 25K for $82.50 Code: ELITE25
- **Goat Funded Trader** https://goatfundedtrader.com/privacy-policy/: GOAT WRAPPED IS HERE: 5 LIMITED OFFERS FROM $1 See it now × / Goat Funded Trader, a trade name of Wishes Tower International Limited, a company registered in Hong Kong (Company Number 76428795), with re / MetaTrader 5 is made available on this website under a licence held by Goat Funded LTD (Saint Lucia, company number 2025-00240), an affiliat
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/start/challenge/: Stop Loss Rule Copy Trading Policy IP, VPS, VPN, & Max Number of Devices Allowed to Use Prohibited Trading Methods Other Things You Should K
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/articles/12879492-prohibited-trading-methods/: EAs that exploit price feed or price feed errors, HFT, etc., on all programs. / Placing both Buy-Stop and Sell-Stop orders above and below the market price, triggering one of the trades, while the other is canceled or qu
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: Accelerated Challenge/Funded : Trailing Drawdown / Ascent Challenge/Funded: End-of-Day (EOD) Drawdown
- **Goat Funded Futures** https://help.goatfundedfutures.com/eod-challenge.html: Choose your evaluation consistency rule at checkout: 35%, 50%, or none for an extra fee / Evaluation: the option you chose at checkout. With 35% or 50%, no single day may account for more than that share of your total profit. With / Funded: no single day may account for more than 30% of your total profit during a payout period. This is the same with every option.
- **Goat Funded Futures** https://help.goatfundedfutures.com/1-day-pass.html: Your maximum drawdown is the level your balance or equity cannot fall below. It is calculated from your highest end of day balance, and it o
- **Goat Funded Futures** https://help.goatfundedfutures.com/drawdown.html: Used on EOD, 1-Day-Pass (archived), Flex and Instant accounts (Instant Lite included), and on GOAT Daily during the evaluation. Funded GOAT  / The next day your equity peaks at $52,000 but you close at $51,500. The floor stays at $49,500, because only your closing balance moves it. / If your equity drops to $49,500 at any point during the day, even before closing the trade, the account is breached. It does not matter if i
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: GOAT Daily 40% or 50%, chosen at checkout No consistency rule / Yes. At checkout, choose None under Consistency. It costs extra, and your evaluation then has no consistency rule. Once you are funded, the  / No. GOAT Daily has no consistency rule on the funded account, so it places no limit on your payouts. The 40% or 50% consistency rule you cho
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: 1. EOD Challenge. One-phase evaluation with end of day trailing drawdown. Best for traders who want the most forgiving drawdown and room to  / End of day trailing drawdown during the evaluation, then intraday or end of day trailing on the funded account (your choice at checkout) / Daily loss limit is a soft breach. The account pauses until the next trading day and is not closed. It can be removed at checkout on every s
- **Goat Funded Futures** https://help.goatfundedfutures.com/daily-payouts.html: The drawdown type on your funded account. Choose intraday trailing or end of day trailing. With intraday trailing, the limit moves in real t / Two resets are available per evaluation. A reset keeps the options you originally bought, including the funded drawdown type, and the reset  / You choose the funded drawdown type at checkout and can't change it after purchase. Accounts bought before the end of day option was added u
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now × / GOAT WRAPPED IS HERE: 5   LIMITED OFFERS FROM $1 See it now ×
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: Getting Started: From Sign-Up to First Payout
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $1,577.87 / $1,138.93 / $2,183.81
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $1,577.87 / $1,138.93 / $2,183.81
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $1,577.87 / $1,138.93 / $2,183.81

## Page changes today: 289 with real text changes (92 navigation-only)

- Topstep (firm) https://www.topstep.com/: +117 / -117 lines
- Tradeify (firm) https://tradeify.co/: +1 / -0 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +3 / -3 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +1 / -1 lines
- Top One Futures (firm) https://www.toponefutures.com/: +49 / -0 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +5 / -5 lines
- FTMO (firm) https://ftmo.com/en/: +3 / -3 lines
- FXIFY (firm) https://fxify.com/: +8 / -8 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +1 / -0 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +6 / -7 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +65 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +40 / -38 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +8 / -11 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +10 / -10 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +4 / -3 lines
- Traders Launch (firm) https://traderslaunch.com/: +53 / -65 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +4 / -4 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/10296582-prohibited-conduct: +0 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/10305426-prohibited-trading-strategies-at-topstep: +0 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684752-s2f-payouts: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +0 / -1 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +2 / -2 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +5 / -7 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +1 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 5

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- sky: [January 14, 2027] - Skybase Foundation Grant: 360,000 USDS SubProxy Transfer https://forum.skyeco.com/t/january-14-2027-skybase-foundation-grant-360-000-usds-subproxy-transfer/28628
- sky: SFF Security & Maintenance Grant Request for December 2026 https://forum.skyeco.com/t/sff-security-maintenance-grant-request-for-december-2026/28626

### Perp-venue volume surges (1)
- BigONE Futures: 24h volume $831,601,258, 6.5x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (1)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1056 transfers, COW price 0.1064206752, $1,496,241 to 86 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $48124.85
- N10 wick paper (#389 S2c): 209 fills since 2026-12-01; mean net -2.83%; paper P&L $219; new today 2
- N10b wick paper (#520 S2c): 171 fills since 2026-12-01; mean net -1.16%
- N10c minute check: 380 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 6 trades; mean net 13.16%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 13 fills since 2026-12-01; mean net -2.27%
- N14 hourly cascade paper (#569 S2c): 274 trades since 2026-12-01; mean net -1.19%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 24 days logged; 144 subnets today (block 9791683)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1190 fills since 2026-12-01; mean net -3.51%; by venue {'aster': 687, 'extended': 308, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 24 today, rows 672
- N22 DEX new-pool bids (NF42): pools known 3090, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
