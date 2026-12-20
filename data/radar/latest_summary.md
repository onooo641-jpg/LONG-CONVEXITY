# Radar summary 2026-12-20

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9307
- S1 reward pools: 1463
- S3 Merkl live: 795
- S4 governance hits: 65
- pages fetched ok: 2344
- pages total: 2419
- candidates surviving to ranking: 91
- of which all five filter parts verified: 18
- near-miss rows total: 38199

## Near-miss by stage/reason (top)

- first_pass / below threshold: 36657
- quality / DefiLlama outlier flag: 474
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 358
- filter / F4 price exposure, needs hedge: 206
- filter / F5 TVL < $1,000,000: 163
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 67
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-12-14): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,750 | 9,661,630 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,626 | 6,854,676 | 19.3 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,917 | 4,734,821 | 14.8 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 488 | 1,290,218 | 13.8 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 651 | 1,762,616 | 13.5 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,899 | 16,608,048 | 10.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 12,885 | 44,832,590 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 834 | 2,902,875 | 10.5 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,193 | 4,660,405 | 9.3 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 312 | 1,245,652 | 9.1 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 715 | 2,966,975 | 8.8 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDG-USDC CL1 - dynamic fee reward tokens ['0x436a | 230 | 1,021,896 | 8.2 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 770 | 3,450,184 | 8.1 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,261 | 10,219,259 | 8.1 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 241 | 1,092,031 | 8.0 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 16,984 | 77,491,041 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,788 | 103,969,267 | 8.0 | unverified | pass | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 595 | 2,738,345 | 7.9 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 420 | 1,964,619 | 7.8 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 562 | 2,782,161 | 7.4 | fail | fail | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 212 | 1,055,566 | 7.3 | fail | fail | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 23,963 | 124,950,180 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 573 | 3,007,295 | 7.0 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,490 | 8,156,580 | 6.7 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xa12cc123ba206d4031d | 1,131 | 6,269,681 | 6.6 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.16%/yr over 90 d, TVL $1,092,031, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.49%/yr over 90 d, TVL $8,606,642, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.10%/yr over 90 d, TVL $2,738,345, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- comp-vote.eth: [active] The Release of the First Growth and Incentives Tranche https://snapshot.org/#/comp-vote.eth/proposal/0xbd4b3fa7b0a8dc2428976ed3ce9a3d7450d50f02ca2a67fb89408a50c05f7639
- sdfxn.eth: [active] Gauge vote FXN - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0x27279a388042af7643402e24138c4770eabc37bea0b30153453a8650ad796ce3
- sd-yieldbasis.eth: [active] Gauge vote YB - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x3bdd1eaf3f8ac240abb4f5b74518a518708a724d76f76d63856d891ac27668aa
- sdfxs.eth: [active] Gauge vote FXS - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0xafb1d39a52449812562625565705560a69948403c7e3277d97a5aa487fe72d14
- sdcrv.eth: [active] Gauge vote CRV - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x1493d7c7b7b5c2343aa31880beb7e170327adf16dddc8ff99a2c1181c7f7be47
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 51) https://snapshot.org/#/beets-gauges.eth/proposal/0xa30b4fe347288136ce15847119015ec842a0d8f1b4fcd20288bc54775b5d8895
- 1inch.eth: [active] [1IP-109] 1inch Public Policy & Regulatory Engagement Grant Proposal 2027 https://snapshot.org/#/1inch.eth/proposal/0x19a12ee0563fb4e38635b472170d183c1ddcef0224fa273d4f2cc7d0015da6e8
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

## Prop-firm rule/price changes today: 185 pages

- **Take Profit Trader** https://www.takeprofittrader.com/: New: 3 Plans Including An EOD Drawdown Plan! SEE DETAILS . Get 40% Off + No Activation Fee On Any Plan. Use Code: NOFEE40 / Reach a profit target while proving you can follow a set of risk rules. You become a PRO trader as soon as your skills are verified. / Money is nothing until it is in your pocket. We know how important it is. Withdraw your profits with our automated system. You keep 80%.
- **Legends Trading** https://legendstrading.com/: Get a Funded Trading Account for $10 | Legend Capital Guide / Get a funded trading account for $10 . / Affiliate link: we earn a share of Legend's revenue if you sign up. It doesn't raise your price, and you get 5% off your first Capital accou
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,637+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Fˁ��C�X�?ðz$2⏋Z�8%V� �L]}%�
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Overview Challenges 5 Reviews 11 Offers 1 Payouts New Discussions 0 / The Trading Pit - Futures Instant - Instant 100K $629.10 / $699.00
- **Traders Launch** https://traderslaunch.com/: $1,583.17 / $1,240.80 / $1,213.20
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,094.10 / $1,521.09 / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $2,143.84
- **Blue Guardian** https://www.blueguardian.com/payouts: $776.00 / $388.00 / $228.92
- **FundedNext Futures** https://fundednext.com/cfds: $50.99 $59.99 / $ 15K / $101.99 $119.99
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,115 per payout. We provide top-notch support and superb trading conditions. Tr / 11h ago $50,000 Perpetual +$1,292 / 11h ago $50,000 Perpetual +$100
- **HyroTrader** https://hyrotrader.com/transparency/: $10,156,374 / $1,980,735 / $1,477
- **DayTraders** https://daytraders.com/payouts: $2,000
- **Traders Launch** https://traderslaunch.com/results: $1,583.17 / $1,240.80 / $1,213.20
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: How to Request a Payout | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $2,811.64 / $2,809.80 / $1,090.63
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $2,143.84
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime Legal
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: Contact our support team from the live chat on your dashboard before you verify your identity or request your first payout. Send us: / For the first two reward requests, traders can withdraw a maximum of 6% of the initial account balance or $10,000, whichever is lower. Goat  / For the first two reward requests, traders can withdraw a maximum of 6% of the initial account balance or $10,000, whichever is lower. Goat 
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $2,811.64 / $2,809.80 / $1,090.63
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $2,811.64 / $2,809.80 / $1,090.63
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $2,811.64 / $2,809.80 / $1,090.63

## Page changes today: 112 with real text changes (81 navigation-only)

- Take Profit Trader (firm) https://www.takeprofittrader.com/: +45 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +4 / -4 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Legends Trading (firm) https://legendstrading.com/: +57 / -25 lines
- The5ers (firm) https://the5ers.com/: +4 / -4 lines
- E8 Markets (firm) https://e8markets.com/: +15 / -15 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +63 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +45 / -35 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +19 / -6 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +66 / -64 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284208-consistency-at-topstep: +1 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +10 / -10 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +16 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +17 / -17 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +3 / -3 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8229993-restricted-countries-policy: +1 / -0 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8230009-news-trading-policy: +1 / -1 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8229980-navigating-your-dashboard: +0 / -1 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/faq: +4 / -4 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +26 / -26 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/terms-and-conditions: +4 / -4 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/privacy-policy: +4 / -4 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/refund-policy: +4 / -4 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +22 / -12 lines
- FundedNext (firm_sub) https://help.fundednext.com: +1 / -1 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +72 / -72 lines
- BrightFunded (firm_sub) https://futures-help.brightfunded.com/en/articles/17666633-futures-vs-cfd-which-one-is-for-me: +1 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 3

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $250,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 899 transfers, COW price 0.09798596469999998, $1,375,088 to 85 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $46528.911132
- N10 wick paper (#389 S2c): 200 fills since 2026-12-01; mean net -2.92%; paper P&L $344; new today 1
- N10b wick paper (#520 S2c): 166 fills since 2026-12-01; mean net -1.35%
- N10c minute check: 366 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 10 fills since 2026-12-01; mean net -4.73%
- N14 hourly cascade paper (#569 S2c): 261 trades since 2026-12-01; mean net -1.37%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 20 days logged; 142 subnets today (block 9762694)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1122 fills since 2026-12-01; mean net -3.79%; by venue {'aster': 637, 'extended': 292, 'backpack': 79, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 59426, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 24 today, rows 574
- N22 DEX new-pool bids (NF42): pools known 2606, scored today 21, fills today 1
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
