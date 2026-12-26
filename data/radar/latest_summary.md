# Radar summary 2026-12-26

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9356
- S1 reward pools: 1421
- S3 Merkl live: 793
- S4 governance hits: 56
- pages fetched ok: 2353
- pages total: 2426
- candidates surviving to ranking: 81
- of which all five filter parts verified: 19
- near-miss rows total: 42712

## Near-miss by stage/reason (top)

- first_pass / below threshold: 41085
- quality / DefiLlama outlier flag: 489
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 388
- filter / F4 price exposure, needs hedge: 213
- filter / F5 TVL < $1,000,000: 170
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 68
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-14): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 7,508 | 10,746,443 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,895 | 4,285,507 | 16.1 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 644 | 1,816,257 | 12.9 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 561 | 1,770,680 | 11.6 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 5,031 | 17,081,409 | 10.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,438 | 46,835,415 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 347 | 1,337,934 | 9.5 | pass | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 759 | 2,999,178 | 9.2 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 918 | 3,664,153 | 9.1 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 856 | 3,419,760 | 9.1 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,548,808 | 8.6 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 239 | 1,053,220 | 8.3 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 780 | 3,455,136 | 8.2 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 676 | 3,022,010 | 8.2 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 19,541 | 89,155,141 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,565 | 93,829,172 | 8.0 | unverified | pass | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 413 | 1,897,614 | 7.9 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 226 | 1,145,927 | 7.2 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 377 | 1,942,363 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,947 | 130,080,732 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 956 | 5,373,795 | 6.5 | fail | fail | True | True | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 1,942 | 10,981,772 | 6.5 | pass | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 263 | 1,505,121 | 6.4 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 334 | 1,943,955 | 6.3 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.47%/yr over 90 d, TVL $12,931,941, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 11.21%/yr over 90 d, TVL $1,053,220, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.13%/yr over 90 d, TVL $3,455,136, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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

## Prop-firm rule/price changes today: 186 pages

- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,886+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **Traders Launch** https://traderslaunch.com/: $2,397.72 / $2,153.27 / $908.27
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: S2F Payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / Account size $25K & $50K / Payout cadence Every 48 hours
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,827.90 / $1,827.90
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / $1,827.90
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $960.00 / $1,457.92 / $815.41
- **Blue Guardian** https://www.blueguardian.com/payouts: $388.00 / $388.00 / $111.74
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,089 per payout. We provide top-notch support and superb trading conditions. Tr / 17h ago $25,000 Perpetual +$175 / 17h ago $5,000 Classic Markets +$100
- **HyroTrader** https://hyrotrader.com/transparency/: $10,258,720 / $2,031,855 / $1,462
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: ��f�Q�T&��}�l�WqrQ���>wa�rf��� �0�q]5�9���^ô���$b��7�ض,���Ol�� >�M"� � ��n0��7#�T���ԩ�>� �v�`�6��ʷ�u���m�94EW��ՕL�k������@��
- **Traders Launch** https://traderslaunch.com/results: $2,397.72 / $2,153.27 / $908.27
- **Traders Launch** https://traderslaunch.com/pricing: Showing 80 % profit split prices
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $960.00 / $1,457.92 / $815.41
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: Earn2Trade® Access (2026): Rules, Payouts & $0 Activation / TL;DR: Earn2Trade ® Access is a 60-calendar-day futures funding evaluation with a single one-time payment ($109–$369 regular, no monthly sub / How much does Earn2Trade® Access cost, and how do resets work?
- **FundedNext Futures** https://fundednext.com/usa/cfds: $49.99
- **FuturesElite** https://faq.futureselite.com/en/articles/17585620-live-account-rules-and-costs: Trading hours and the 2% price-limit rule
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts

## Page changes today: 140 with real text changes (55 navigation-only)

- Tradeify (firm) https://tradeify.co/: +0 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +3 / -4 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +15 / -15 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +88 / -62 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +30 / -33 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +56 / -44 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +3 / -0 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +12 / -11 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +2 / -2 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +36 / -22 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +17 / -17 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +7 / -7 lines
- Tradeify (firm_sub) https://tradeify.co/privacy-policy: +3 / -3 lines
- Tradeify (firm_sub) https://tradeify.co/terms-of-use: +3 / -3 lines
- Tradeify (firm_sub) https://tradeify.co/funded-trader-agreement: +3 / -3 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/faq: +3 / -4 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +28 / -29 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/terms-and-conditions: +3 / -4 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/privacy-policy: +3 / -4 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 3

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $100,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1062 transfers, COW price 0.1146527275, $1,537,107 to 89 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $49062.4
- N10 wick paper (#389 S2c): 209 fills since 2026-12-01; mean net -2.83%; paper P&L $219; new today 0
- N10b wick paper (#520 S2c): 171 fills since 2026-12-01; mean net -1.16%
- N10c minute check: 380 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 6 trades; mean net 13.16%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 15 fills since 2026-12-01; mean net -2.14%
- N14 hourly cascade paper (#569 S2c): 277 trades since 2026-12-01; mean net -1.13%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 26 days logged; 145 subnets today (block 9806037)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1196 fills since 2026-12-01; mean net -3.51%; by venue {'aster': 692, 'extended': 309, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 26 today, rows 723
- N22 DEX new-pool bids (NF42): pools known 3315, scored today 32, fills today 1
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
