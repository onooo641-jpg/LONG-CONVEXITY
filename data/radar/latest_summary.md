# Radar summary 2026-12-18

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9281
- S1 reward pools: 1451
- S3 Merkl live: 788
- S4 governance hits: 71
- pages fetched ok: 2348
- pages total: 2424
- candidates surviving to ranking: 85
- of which all five filter parts verified: 19
- near-miss rows total: 36679

## Near-miss by stage/reason (top)

- first_pass / below threshold: 35169
- quality / DefiLlama outlier flag: 465
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 354
- filter / F4 price exposure, needs hedge: 202
- filter / F5 TVL < $1,000,000: 161
- deep / F2 not long-lived: 68
- deep / F1 reward not persistent: 66
- quality / implausible APR > 1000%: 56
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-14): 6
- gone / disappeared from source (last seen 2026-12-17): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,741 | 9,649,305 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,626 | 6,716,703 | 19.7 | unverified | unverified | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 644 | 1,738,132 | 13.5 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,641 | 4,849,783 | 12.4 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xa12cc123ba206d4031d | 1,032 | 3,477,875 | 10.8 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,953 | 16,722,994 | 10.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 12,854 | 44,793,740 | 10.5 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,063 | 7,204,615 | 10.5 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 812 | 2,881,085 | 10.3 | pass | unverified | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDC-USD₮0 CL10 - dynamic fee reward tokens ['0x43 | 322 | 1,242,917 | 9.4 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 311 | 1,245,857 | 9.1 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 418 | 1,694,581 | 9.0 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 242 | 1,012,566 | 8.7 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 694 | 2,985,449 | 8.5 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 590 | 2,580,507 | 8.3 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,298 | 101,735,008 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,991 | 50,146,438 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 746 | 3,424,505 | 7.9 | pass | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 228 | 1,099,809 | 7.6 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,317 | 6,631,015 | 7.2 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 407 | 2,069,209 | 7.2 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 544 | 2,781,390 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 23,292 | 121,450,003 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 292 | 1,539,298 | 6.9 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 555 | 3,026,023 | 6.7 | pass | pass | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.40%/yr over 90 d, TVL $1,099,809, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.49%/yr over 90 d, TVL $8,600,902, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.08%/yr over 90 d, TVL $2,580,507, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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
- 1inch.eth: [active] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [active] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
- concentratordao.eth: [closed] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/concentratordao.eth/proposal/0xce9f67d0506c1899ed1ed8d2f6690604087b001e9d574587b06635764aff7329
- sdcrv-gov.eth: [closed] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/sdcrv-gov.eth/proposal/0x4d1c86c65be31be6932ebbb78630e11d585db68094d25add861e4c514d3ca35a
- plantswap.eth: [closed] Proposal to sell Foundation PLANT rewards at a fixed price https://snapshot.org/#/plantswap.eth/proposal/0x02525d8ab67902a0abdf1b71714d1cf1abea4c77923bc519e00a4b42efaea91c
- plantswap.eth: [closed] Reallocate CAKE Garden rewards to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x39e12a165b54ebc5a5330f40530be025e2ee535cceb7bf4ad7f143c1e41a07b7
- plantswap.eth: [closed] Concentrate PLANT farm rewards in the PLANT-BNB pool https://snapshot.org/#/plantswap.eth/proposal/0x980ff17b8cf8eafc71153b7be57fbdb44a7c6091dde72fd8ae8221eaa14f4fbb
- snapshot.dcl.eth: [active] Add the location -22,25 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x2d410eeb2d538ec30aaae044dfc78bae0735c3ad5adc86bd32e035371008c0e3
- sdcrv-gov.eth: [closed] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
- sparkfi.eth: [closed] SAEP-27: Update SubProxy Management to Fund stSPK Staking Rewards from SPK Buybacks https://snapshot.org/#/sparkfi.eth/proposal/0xb061c43bda4dcef0fc170b6f9f94d246d3bb24bf811b197d2daf009c86d18664
- grants.ssvnetwork.eth: [closed] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [closed] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [closed] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [closed] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [closed] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7

## Prop-firm rule/price changes today: 615 pages

- **Topstep** https://www.topstep.com/: $7,500 / $2,400 / $7,000
- **Alpha Futures** https://alpha-futures.com/: $120M / Our futures prop firm. Pass a one step evaluation, become a Qualified Analyst, and trade up to $750K in simulated funds. $120M in performanc / Our futures prop firm. Pass a one step evaluation, become a Qualified Analyst, and trade up to $750K in simulated funds. $120M in performanc
- **Blue Guardian** https://www.blueguardian.com/: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **E8 Markets** https://e8markets.com/: Average First Payout $5,850 / $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,566+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **finotive-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/finotive-futures: $150k: 8 Minis | 80 Micros / $50k : 3 Minis | 30 Micros / $100k : 5 Minis | 50 Micros
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 3.1 from 8 revi
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Overview Challenges 19 Reviews 9 Offers 1 Payouts New Discussions 0 / Ylos Trading - Static Prime - 1-step - 50K $1,490.00 / Ylos Trading - Static Prime - 1-step - 25K $990.00
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Overview Challenges 5 Reviews 11 Offers 2 Payouts New Discussions 0 / The Trading Pit Futures is a prop firm based in Liechtenstein, established in February 2022. It offers futures trading with 1 Step and 2 Ste
- **Traders Launch** https://traderslaunch.com/: $2,397.72 / $1,262.40 / $1,077.03
- **Topstep** https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: Yes. Starting December 17, 2026, you choose how to take your Call Up. Instead of the Live Funded Account, you can choose Final Payout to Bro
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $1,600.00 / $1,238.40
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $540.00 / $457.20
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / $540.00
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $2,632.80 / $2,632.80 / $2,147.99
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/18543937-signature-plans-a-comprehensive-guide: Starting December 17, 2026, Signature 5k, 10k and 20k buyers can upgrade their Sim Funded profit split at checkout from 80/20 to 90/10 or 95 / The profit split is selected at the time of purchase and cannot be changed on an existing account. / All other Signature rules remain the same on both HyperProp and Tradovate, and the Live profit split remains 90/10 for all traders.
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: $120M
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: $120M
- **Alpha Futures** https://alpha-futures.com/privacy-policy: $120M
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: $120M
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: $120M
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: $120M
- **Alpha Futures** https://alpha-futures.com/terms-of-use: $120M
- **Alpha Futures** https://alpha-futures.com/return-policy: $120M
- **Blue Guardian** https://www.blueguardian.com/faq: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/payouts: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/terms-and-conditions: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/privacy-policy: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/refund-policy: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext** https://fundednext.com/usa/cfds: $49.99
- **FTMO** https://ftmo.com/en/trading-objectives/: For the FTMO Challenge: 2-Step, Swing account type, purchased on 17/12/26 or later by traders from selected countries, as shown in the order
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,121 per payout. We provide top-notch support and superb trading conditions. Tr / 8h ago $10,000 Classic Markets +$100 / 9h ago $10,000 Classic Markets +$110
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,850
- **HyroTrader** https://hyrotrader.com/transparency/: $10,137,400 / $1,964,569 / $1,483
- **DayTraders** https://daytraders.com/payouts: $700 / $3,000 / $3,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,454,082 / Dec 26 $5,454,082 paid to date / Requested $583
- **Traders Launch** https://traderslaunch.com/results: $2,397.72 / $1,262.40 / $1,077.03
- **Topstep** https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep: Eligibility is based on both citizenship and permanent residency . OFAC sanctions and partner restrictions apply. Some countries can access  / *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Why the change? We continue to see elevated fraud activity tied to accounts from these regions. These limits protect our community and the w
- **Topstep** https://help.topstep.com/en/articles/14645398-what-is-a-pro-account: $25k / $5,000 / $5,000
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: Moving to the Live Funded Account® (LFA) isn't automatic. It's earned. Starting December 17, 2026, when you're called up, you choose your pa / Topstep's Live Account Team continuously monitors Trader performance to determine when a Trader may be ready to move to Live. Every Trader i / Up to your Account Size transfers. 20% — or a minimum $10,000*— is available to trade right away and 80% is held in Reserve. Learn more here
- **Topstep** https://help.topstep.com/en/articles/8284108-how-to-identify-the-futures-front-month-contract: Staying Outside the 2% Price Limit Zone
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/plans: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / $2,632.80
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: $120M
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: $120M
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: $120M
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: At Alpha Futures it is 50% on Standard evaluations, 40% on Advanced evaluations and on Zero and Standard Qualified Accounts, 20% on Direct,  / Evaluations Standard 50%, Advanced 40%, Zero and Static none. You pass only when you reach the profit target and meet the rule. / Updated December 17, 2026: Current plans are Zero, Standard, Advanced and Direct, plus Static (OPS 003), a limited release. Premium was disc
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: $120M
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: $120M
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: $120M
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: $120M
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: TL;DR: On Alpha Futures, the buffer is the dollar gap between your balance and the Maximum Loss Limit. On Zero, Standard, Advanced and Direc / A futures prop firm buffer is the money still sitting between the account and the rule that closes it. On Alpha Futures that rule is the Max / Static $5K $200 None
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: $120M
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: At Alpha Futures, Static (OPS 003), a limited release, has no consistency rule on the evaluation or the Qualified Account. Zero evaluations  / Updated 17 December 2026. Alpha Futures currently offers Zero, Standard, Advanced and Direct, plus Static (OPS 003), a limited release. Prem / Static (OPS 003) No consistency rule No consistency rule
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: Choose Zero for the lowest monthly price and no evaluation consistency rule, Standard for the cheapest 50K and 100K evaluations, or Advanced / Updated December 17, 2026: The active lineup is Zero, Standard, Advanced, Direct, and Static. Static is a limited release (OPS 003), sold wh / All Alpha Futures accounts use simulated funds. Zero, Standard, Advanced, and Static start with a one-step evaluation; Direct starts on a Qu
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: $120M
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: $120M
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: $120M
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: $120M
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: The best futures prop firm in 2026 is the one whose drawdown, consistency and daily loss rules fit how you trade, at a total cost you can ac / Each firm is compared on total cost, drawdown type, consistency rules, payout conditions and platforms. Alpha Futures evaluations and Qualif / Alpha Futures One-step evaluation (Zero, Standard, Advanced, and Static while the OPS 003 limited release is open); Direct skips the evaluat
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: $120M
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: $120M
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: $120M
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: $120M
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810136-payouts: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810138-trading-rules: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426756-reserve-account-rules: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810134-getting-started: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810137-billing-and-accounts: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810139-platforms-and-instruments: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810142-affiliates-and-competitions: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426598-kyc-verification-what-you-need-and-when: 95% SPLIT ON YOUR FIRST ELITE PAYOUT / Day 5 | Elite 50K $139 · 100K $219 Code: PAYDAY95 / 95% SPLIT ON YOUR FIRST ELITE PAYOUT
- **Earn2Trade** https://help.earn2trade.com/en/articles/18683226-how-do-livesim-withdrawals-work-in-access: To submit a payout request, you must complete 5 winning days (on every request) that meet your account's daily net profit minimum and finish / Withdrawals are processed weekly on Wednesdays via Rise or other platforms. Requests must be emailed to the proprietary firm by 2:00 PM CT o / $50 per withdrawal for non-US customers
- **FXIFY** https://fxify.com/faqs/all-faqs: No, your positions will be flattened over the weekend. If you have trades open, they will automatically closed. All positions must be closed / The MAX and Daily Drawdown apply to both: Challenge and Funded Phase: The MAX Drawdown is a Trailing Type of 8%: It works the same… / Payouts are on demand on this plan. The minimum amount that can be withdrawn is 50 USD. Eligibility to request payout: The 7 minimum profita
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: How do payouts work on 2-Step Bright?
- **DayTraders** https://daytraders.com/help/articles/17704104-billing: Pro Accounts : the $5 activation fee is a one-time charge. There is no monthly option and no rebill.
- **FuturesElite** https://futureselite.com/faq/elite-drawdown-daily-loss-limit-and-contracts: Elite Account (funded): the floor stops trailing at $25,100 (25K), $50,100 (50K), $100,000 (100K) or $150,000 (150K).
- **Tradeify** https://tradeify.co/: $500M+ / Over $500 million in verified payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $594.58 / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $450.00 / $2,511.00 / $2,063.88
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $450.00 / $2,511.00 / $2,063.88
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $1,540.80 / $1,588.80 / $2,088.10
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $10,000 Classic Markets +$100 / 13h ago $10,000 Classic Markets +$110 / 13h ago $100,000 Classic Markets +$2,839
- **HyroTrader** https://hyrotrader.com/transparency/: 15 hours ago Solana 4NNsCo…uYXwYC $44.96 Solscan / 15 hours ago Solana Y36CcP…uEQFPh $76.89 Solscan / 15 hours ago Solana 2EoduZ…Q95Gub $1,200.81 Solscan
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: ��f�Q�T&��}�l�WqrQ���>wa�rf��� �0�q]5�9���^ô���$b��7�ض,���Ol�� >�M"� � ��n0��7#�T���ԩ�>� �v�`�6��ʷ�u���m�94EW��ՕL�k������@��
- **MyFundedFutures** https://myfundedfutures.com/plans: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,540.80 / $1,588.80 / $2,088.10
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Tradeify** https://tradeify.co: $500M+ / Over $500 million in verified payouts

## Page changes today: 226 with real text changes (414 navigation-only)

- Topstep (firm) https://www.topstep.com/: +102 / -102 lines
- Alpha Futures (firm) https://alpha-futures.com/: +9 / -9 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +4 / -4 lines
- Top One Futures (firm) https://www.toponefutures.com/: +4 / -4 lines
- FXIFY (firm) https://fxify.com/: +10 / -7 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +85 / -63 lines
- The Trading Pit (firm) https://thetradingpit.com/: +0 / -6 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +50 / -42 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +17 / -12 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- dYdX v4 (release) https://github.com/dydxprotocol/v4-chain/releases.atom: +5 / -5 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +5 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +1 / -1 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +35 / -44 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +14 / -14 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +82 / -76 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +5 / -5 lines
- CoW solver rewards (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md: +16 / -9 lines
- CoW solver onboarding (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md: +27 / -34 lines
- UniswapX fillers (bot_docs) https://docs.uniswap.org/contracts/uniswapx/overview: +2 / -2 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Hyperliquid fees and maker rebates (mm_program) https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees: +1 / -1 lines
- Paradex docs (mm_program) https://docs.paradex.trade/: +3 / -3 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -0 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: +2 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +13 / -13 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 9

### Extreme funding (1)
- CC: funding -127%/yr, open interest $3,631,628 https://app.hyperliquid.xyz/trade/CC

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (7)
- CoW solver rewards (docs source): changed: description: "See how performance, consistency and price estimation rewards are calculated for solvers." / The protocol accounts for solver rewards weekly and pays them in COW. Performance and consistency rewards share a budget https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md
- CoW solver onboarding (docs source): changed: description: Connect an EVM solver engine to shadow order flow, prepare for staging settlements and coordinate productio / # Join the EVM solver competition https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md
- UniswapX fillers: changed: To trade using UniswapX, swappers create orders that define their auction parameters and price tolerance. Every supporte / The graphic below illustrates the Dutch auction. In this auction, the order starts at a maximum price and de https://docs.uniswap.org/contracts/uniswapx/overview
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Hyperliquid fees and maker rebates: changed: Last updated 4 months ago https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees
- Paradex docs: changed: Home Overview $DIME Trading Risk & Liquidations VTFs Paradex Chain Ecosystem Builders REST API WebSocket API Agentic AI  / Python SDK REST API WebSocket API CLI MCP Builder Codes https://docs.paradex.trade/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 492
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 899 transfers, COW price 0.0875908135, $1,229,208 to 85 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $44711.81791075
- N10 wick paper (#389 S2c): 197 fills since 2026-12-01; mean net -3.19%; paper P&L $-332; new today 0
- N10b wick paper (#520 S2c): 165 fills since 2026-12-01; mean net -1.43%
- N10c minute check: 362 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 10 fills since 2026-12-01; mean net -4.73%
- N14 hourly cascade paper (#569 S2c): 258 trades since 2026-12-01; mean net -1.37%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 18 days logged (today already done)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1100 fills since 2026-12-01; mean net -3.78%; by venue {'aster': 620, 'extended': 288, 'backpack': 78, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 55189, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 526
- N22 DEX new-pool bids (NF42): pools known 2484, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
