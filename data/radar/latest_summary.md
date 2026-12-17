# Radar summary 2026-12-17

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9280
- S1 reward pools: 1418
- S3 Merkl live: 767
- S4 governance hits: 70
- pages fetched ok: 1984
- pages total: 2033
- candidates surviving to ranking: 82
- of which all five filter parts verified: 20
- near-miss rows total: 35237

## Near-miss by stage/reason (top)

- first_pass / below threshold: 33774
- quality / DefiLlama outlier flag: 457
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 347
- filter / F4 price exposure, needs hedge: 200
- filter / F5 TVL < $1,000,000: 147
- deep / F2 not long-lived: 67
- deep / F1 reward not persistent: 65
- quality / implausible APR > 1000%: 49
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,737 | 9,643,105 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,344 | 6,102,094 | 20.0 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,667 | 4,434,726 | 13.7 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 643 | 1,736,554 | 13.5 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 403 | 1,194,049 | 12.3 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 5,141 | 17,524,300 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 12,789 | 44,585,675 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 796 | 2,804,956 | 10.4 | pass | unverified | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDG-USDC CL1 - dynamic fee reward tokens ['0x436a | 435 | 1,552,588 | 10.2 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 313 | 1,275,427 | 9.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 240 | 1,014,726 | 8.6 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 680 | 2,995,417 | 8.3 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 519 | 2,306,730 | 8.2 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,988 | 50,133,651 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,005 | 100,396,696 | 8.0 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 721 | 3,349,533 | 7.9 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 775 | 3,773,060 | 7.5 | pass | unverified | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 221 | 1,099,586 | 7.3 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 531 | 2,682,390 | 7.2 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 23,423 | 122,136,067 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 247 | 1,340,420 | 6.7 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 394 | 2,168,110 | 6.6 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 547 | 3,036,123 | 6.6 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 476 | 2,682,300 | 6.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Arbitrum | USDC-USD₮0 CL10 - dynamic fee reward tokens ['0x43 | 415 | 2,392,552 | 6.3 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.55%/yr over 90 d, TVL $1,099,586, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.51%/yr over 90 d, TVL $8,607,919, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.07%/yr over 90 d, TVL $2,306,730, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdfxn.eth: [active] Gauge vote FXN - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0x27279a388042af7643402e24138c4770eabc37bea0b30153453a8650ad796ce3
- sd-yieldbasis.eth: [active] Gauge vote YB - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x3bdd1eaf3f8ac240abb4f5b74518a518708a724d76f76d63856d891ac27668aa
- sdfxs.eth: [active] Gauge vote FXS - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0xafb1d39a52449812562625565705560a69948403c7e3277d97a5aa487fe72d14
- sdcrv.eth: [active] Gauge vote CRV - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x1493d7c7b7b5c2343aa31880beb7e170327adf16dddc8ff99a2c1181c7f7be47
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 51) https://snapshot.org/#/beets-gauges.eth/proposal/0xa30b4fe347288136ce15847119015ec842a0d8f1b4fcd20288bc54775b5d8895
- 1inch.eth: [active] [1IP-109] 1inch Public Policy & Regulatory Engagement Grant Proposal 2027 https://snapshot.org/#/1inch.eth/proposal/0x19a12ee0563fb4e38635b472170d183c1ddcef0224fa273d4f2cc7d0015da6e8
- tokenlon.eth: [active] TIP 44: Tokenlon Core Contributors Grant（Tokenlon 核心贡献者资助计划） https://snapshot.org/#/tokenlon.eth/proposal/0x2eb6df3a76a86d06fb6f9fa1aa06455aa48ddc469579ccbf19865187b89ca2a5
- plantswap.eth: [active] Proposal to move most PLANT rewards from the CAKE Vertical Garden to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x05248efcfc107aba0d21e072e7edb9e516d1ac36b23839dc8342a5292269131c
- lido-snapshot.eth: [active] 2027 Ecosystem Grant Request (EGG): Executing GOOSE-4 https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d
- 1inch.eth: [active] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [active] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
- concentratordao.eth: [closed] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/concentratordao.eth/proposal/0xce9f67d0506c1899ed1ed8d2f6690604087b001e9d574587b06635764aff7329
- sdcrv-gov.eth: [active] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/sdcrv-gov.eth/proposal/0x4d1c86c65be31be6932ebbb78630e11d585db68094d25add861e4c514d3ca35a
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
- sdcrv-gov.eth: [closed] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263

## Prop-firm rule/price changes today: 678 pages

- **The5ers** https://the5ers.com/: +$100 / Up to $1,500* / 70% in Hub credits from the 3rd payout
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,509+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Fˁ��C�X�?ðz$2⏋Z�8%V� �L]}%�
- **blueberry-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/blueberry-futures: Blueberry Futures is a firm based in the Cayman Islands, established in November 2025. It focuses on futures as its instrument type and list
- **finotive-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/finotive-futures: Overview Challenges 11 Reviews 3 Offers 2 Payouts New Discussions 0 / The Consistency rule is 40%, and it applies to only evaluation stage which means your single day profit can’t be greater than 40% of your ov / Finotive Futures - Flex - 150k $458.15
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 29 Offers 0 Announcements 3 Payouts New Discussions 0
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 14 Reviews 30 Offers 1 Announcements 2 Payouts New Discussions 0 / Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 3.1 from 8 revi
- **trade-the-pool (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/trade-the-pool: Trade The Pool is a proprietary trading firm based in Israel, established in September 2022. It offers stock trading through a 1 Step evalua
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Traders Launch is a proprietary trading firm based in the United States, established in November 2022. The firm offers futures trading and l
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: The Trading Pit Futures is a prop firm based in Liechtenstein, established in February 2022. It offers futures programs in 1 Step and 2 Step
- **Finotive Futures** https://help.finotivefutures.com/: Everything you need to know about Finotive Flex: rules, thresholds, payouts and more.
- **Purdia Capital** https://purdia.com/: Purdia Capital — Transparent Proprietary Trading Purdia Capital Instant Funding Evaluations Payouts Pilot Sign in Get Funded / $359.60 Was $899.00 one-time / $599.60 Was $1,499.00 one-time
- **Traders Launch** https://traderslaunch.com/: $2,767.41 / $1,239.75 / $1,090.08
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12945805-lucidflex-consistency-percentage: LucidFlex Consistency Percentage | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Nam
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12945796-lucidflex-payouts: LucidFlex Payouts | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12945815-lucidflex-drawdown: LucidFlex Drawdown | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/15998336-luciddaily-consistency: LucidDaily Consistency | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17704087-automation-ai-and-trade-copiers: Automation, AI and Trade Copiers | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Na
- **DayTraders** https://daytraders.com/help/articles/17684752-s2f-payouts: S2F Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684746-eod-drawdown: EOD Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Topstep** https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: $1,500 / If your tradable balance drops to lower thresholds, the DLL and Maximum Position Size automatically adjust: / $25K
- **Lucid Trading** https://support.lucidtrading.com/en/collections/16781120-fees-payments-and-payouts: Fees, Payments and Payouts | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Int
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $2,002.50 / $2,002.50
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $2,002.50 / $2,002.50
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $1,968.00 / $2,903.49 / $1,100.83
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $819.75 / $736.94
- **Top One Futures** https://www.toponefutures.com/terms-and-conditions: Using bots, Expert Advisors (EAs), or automated trading systems. Trade copiers used for permitted copy trading are not considered automated  / Example: a trader may copy trades from their own account at another firm to two of their own $50,000 accounts of the same type at Top One Fu
- **Top One Futures** https://help.toponefutures.com/en/articles/10907463-what-is-the-maximum-number-of-accounts-i-can-trade: Separately from the active funded account limits above, the number of purchases you can make within any rolling 30-day period is limited: / The 60 can be any mix of programs: Ignite, Elite, Instant, Launchpad accounts, Elite ACCESS, Elite DAILY and so on. Every purchase counts, i / Example: 30 Ignite + 20 Elite ACCESS + 10 resets = 60 purchases, which is allowed. One more purchase of any kind within the same 30 days wou
- **FundedNext Futures** https://fundednext.com/terms-of-service: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: 10K Static Eval $147 Monthly $87 monthly or $177 once $47 / 25K Static Eval $277 Monthly $87 monthly or $177 once $47 / 50K Static Eval $497 Monthly $87 monthly or $177 once $47
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Educational estimate, not financial advice. It models each attempt as independent at the pass rate you enter and counts the eval once; the E
- **Elite Trader Funding** https://elitetraderfunding.com/evaluations: 50K Live Trailing Eval $207 Monthly $87 monthly or $177 once $47 / 100K Live Trailing Eval $257 Monthly $87 monthly or $247 once $47 / 150K Live Trailing Eval $347 Monthly $87 monthly or $247 once $47
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: 50K Live Trailing Eval $207 Monthly $87 monthly or $177 once $47 / 100K Live Trailing Eval $257 Monthly $87 monthly or $247 once $47 / 150K Live Trailing Eval $347 Monthly $87 monthly or $247 once $47
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: 50K EOD Eval $347 Monthly $87 monthly or $177 once $47 / 100K EOD Eval $487 Monthly $87 monthly or $257 once $47
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: 100K DH Eval $397 Monthly $87 monthly or $307 once $47
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,127 per payout. We provide top-notch support and superb trading conditions. Tr / 11h ago $50,000 Classic Markets +$142 / 12h ago $50,000 Classic Markets +$203
- **BrightFunded** https://help.brightfunded.com/en/articles/18457136: How can I request my payout? | BrightFunded CFD Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name
- **HyroTrader** https://hyrotrader.com/transparency/: $10,106,233 / $1,954,560 / $1,484
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/: 2 How Do I Request a Payout?
- **Blueberry Futures** http://help.blueberryfutures.com/en/collections/16780181-payouts-withdrawals: Payouts & Withdrawals | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Finotive Futures** https://help.finotivefutures.com/en/collections/8-finotive-flex-accounts: Everything you need to know about Finotive Flex: rules, thresholds, payouts and more.
- **DayTraders** https://daytraders.com/payouts: $800 / $3,500 / $850
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,444,779 / Dec 26 $5,444,779 paid to date / Requested $1,100
- **Purdia Capital** https://purdia.com/payouts/: Payouts — Purdia Capital Purdia Capital Instant Funding Evaluations Payouts Pilot Sign in Get Funded
- **Traders Launch** https://traderslaunch.com/results: $2,767.41 / $1,239.75 / $1,090.08
- **DayTraders** https://daytraders.com/help/articles/17684739-eod-payouts: EOD Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684741-eod-consistency: EOD Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/18688023-consistency-rules-for-all-accounts: Consistency Rules for All Accounts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font 
- **DayTraders** https://daytraders.com/help/articles/17684719-static-payouts: Static Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684722-static-consistency: Static Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: Static Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Topstep** https://help.topstep.com/en/articles/12578731-how-kyc-identity-verification-works: Topstep works with third party verification software to verify all Topstep Traders. It's required before your first or second purchase, depe / Depending on your location, you may be asked to verify your identity before your first or second purchase. At that time, you'll receive an e
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2F Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684757-s2f-drawdown: S2F Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17684700-trail-payouts: Trail Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: Payout Rules for All Accounts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name 
- **DayTraders** https://daytraders.com/help/articles/17684704-trail-drawdown: Trail Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17697913-s2l-drawdown: S2L Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17697907-s2l-consistency: S2L Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17697923-live-payouts: Live Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Topstep** https://help.topstep.com/en/articles/8284116-eligibility-faq: Eligibility is based on both citizenship and permanent residency . OFAC sanctions and partner restrictions apply. Some countries can access  / *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Why the change? We continue to see elevated fraud activity tied to accounts from these regions. These limits protect our community and the w
- **Topstep** https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep: Eligibility is based on both citizenship and permanent residency . OFAC sanctions and partner restrictions apply. Some countries can access  / *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Why the change? We continue to see elevated fraud activity tied to accounts from these regions. These limits protect our community and the w
- **Topstep** https://help.topstep.com/en/articles/12578731-how-identity-verification-works: Topstep works with third party verification software to verify all Topstep Traders. It's required before your first or second purchase, depe / Depending on your location, you may be asked to verify your identity before your first or second purchase. At that time, you'll receive an e
- **Topstep** https://help.topstep.com/en/articles/14434175-topstepx: Includes TopstepTV in the bottom left, a Positions & Orders tab, and an Order Book with Position Brackets enabled. / Automatically links your order card to the chart so you don't have to set up color linking manually. / 👉 Important: Exchange rules limit live market data to one device or browser at a time. If you open TopstepX on a second device or in a secon
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890325-payout-methods: Payout Methods | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/15997266-luciddaily-payouts: LucidDaily Payouts | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter". / How do LucidDaily payouts work? Keep 90% of profits, withdraw from $500 any day once you're above the buffer and net positive, paid within 2
- **Lucid Trading** https://support.lucidtrading.com/en/articles/15998425-luciddaily-drawdown: LucidDaily Drawdown | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890092-lucidpro-payouts: LucidPro Payouts | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890109-lucidpro-consistency-percentage: LucidPro Consistency Percentage | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890136-lucidpro-drawdown: LucidPro Drawdown | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890164-luciddirect-payout-objectives: LucidDirect Payout Objectives | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890178-luciddirect-consistency-percentage: LucidDirect Consistency Percentage | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font N
- **Lucid Trading** https://support.lucidtrading.com/en/articles/12890192-luciddirect-drawdown: LucidDirect Drawdown | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Lucid Trading** https://support.lucidtrading.com/en/articles/13424897-lucidblack-payout-objectives: LucidBlack Payout Objectives | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "I
- **Lucid Trading** https://support.lucidtrading.com/en/articles/13424900-lucidblack-consistency-percentage: LucidBlack Consistency Percentage | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Na
- **Lucid Trading** https://support.lucidtrading.com/en/articles/13424906-lucidblack-drawdown: LucidBlack Drawdown | Lucid Trading Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,968.00 / $2,903.49 / $1,100.83
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/9558251-permitted-times-to-trade: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12011241-hedging-what-you-should-know: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **Earn2Trade** https://help.earn2trade.com/en/articles/5372687-how-does-end-of-day-drawdown-work: How Does "End of Day Drawdown" Work? | Earn2Trade Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Na
- **Earn2Trade** https://help.earn2trade.com/en/articles/3849975-what-is-the-maintain-consistency-rule: What is the "Maintain Consistency" Rule? | Earn2Trade Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Fon
- **Earn2Trade** https://help.earn2trade.com/en/articles/11183609-reset-pricing-for-earn2trade-accounts: Reset Pricing for Earn2Trade Accounts | Earn2Trade Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font N
- **Earn2Trade** https://help.earn2trade.com/en/articles/18682478-how-does-drawdown-work-on-an-access-livesim-account: How Does Drawdown Work on an Access LiveSim® Account? | Earn2Trade Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with
- **Top One Futures** https://help.toponefutures.com/en/articles/11532971-what-is-the-limit-for-funded-accounts-per-household: In addition to the household funded account limits above, each trader may make a maximum of 60 purchases within any rolling 30-day period, f / Our checkout does not automatically stop purchases beyond these limits, so it is your responsibility to keep track of them. Accounts purchas
- **Top One Futures** https://help.toponefutures.com/en/articles/13904864-elite-daily-v2-maximum-account-rules: Max 60 purchases across all programs within any rolling 30-day period, including resets and accounts received through a BOGO promotion. Purc
- **Goat Funded Trader** https://help.goatfundedtrader.com/trading-rules.html: Want a 90% profit split? Complete 4 extra minimum profitable days before your payout with Payout Boost. It isn't available on Goat 1$, Insta
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: To get it, complete 4 more minimum profitable days than your model requires before you request the payout. Each extra day needs at least 0.5 / Example : a 1 Step funded account needs 4 minimum profitable days per payout. Complete 8 and that payout is paid at 90%. On a $5,000 profit  / Payout Boost works one payout at a time. Your day count resets after each payout, so you need the 4 extra days again to get 90% on the next 
- **BrightFunded** https://help.brightfunded.com/en/collections/9320037-billing-and-payouts: Billing and Payouts | BrightFunded CFD Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **BrightFunded** https://help.brightfunded.com/en/articles/18450309-how-do-payouts-work-on-1-step-daily: How do payouts work on 1-Step Daily? | BrightFunded CFD Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved F
- **BrightFunded** https://help.brightfunded.com/en/articles/18450312-how-do-payouts-work-on-2-step-bright: How do payouts work on 2-Step Bright? | BrightFunded CFD Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved 
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: How do payouts work on Instant? | BrightFunded CFD Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font N
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: Drawdown Types: EOD vs. Trailing Explained | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font N
- **Blueberry Futures** http://help.blueberryfutures.com/en/collections/16862195-the-ascent-challenge-eod-drawdown: The Ascent Challenge (EOD Drawdown) | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "In
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Ascent Account Specs: Rules & Targets | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "
- **Blueberry Futures** http://help.blueberryfutures.com/en/collections/16867764-the-accelerated-challenge-trailing-drawdown: The Accelerated Challenge (Trailing Drawdown) | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Fon
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921219-accelerated-account-specs-rules-targets: Accelerated Account Specs: Rules & Targets | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font N
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921692-can-i-use-eas-bots-or-copy-trading: Can I use EAs, Bots, or Copy Trading? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921739-what-is-the-consistency-rule: What is the Consistency Rule? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921623-max-contracts-by-account-size: Ascent Account Specs: Rules & Targets
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/11196022-do-you-have-payout-caps: Do you have payout caps? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/11196024-how-is-the-payout-cycle-structured: How is the payout cycle structured? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "In
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12914409-which-payout-methods-are-available: Which payout methods are available? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "In
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12914492-do-i-need-to-be-verified-kyc-to-request-a-payout: Do I need to be verified (KYC) to request a payout? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserv
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12915301-rise-payouts-the-complete-setup-guide: Rise Payouts: The Complete Setup Guide | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name 
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12942617-when-can-i-get-my-first-payout: When can I get my first Payout? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter"
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12942672-how-long-does-my-payout-take-to-arrive: How long does my payout take to arrive? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/17061003-what-is-the-profit-split-at-blueberry-futures: What Is the Profit Split at Blueberry Futures? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Fo
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/11196037-what-are-your-prices-for-evaluations: What are your prices for evaluations? | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12913741-how-much-does-an-account-reset-cost-evaluation-funded: How much does an Account Reset cost? (Evaluation & Funded) | Blueberry Futures Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/836530-commissions-payouts: Commissions & Payouts | The Trading Pit Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Poppins".
- **DayTraders** https://daytraders.com/help/articles/17684702-trail-consistency: Trail Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/18926086-spark-consistency: Spark Consistency | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/17704101-getting-started-from-sign-up-to-first-payout: Getting Started: From Sign-Up to First Payout | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Res
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: How to Request a Payout | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter
- **DayTraders** https://daytraders.com/help/articles/17704123-taxes-and-payout-documents: Taxes and Payout Documents | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "In
- **DayTraders** https://daytraders.com/help/articles/18926079-spark-payouts: Spark Payouts | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".
- **DayTraders** https://daytraders.com/help/articles/18926098-spark-drawdown: Spark Drawdown | DayTraders.com Help Center Copyright (c) 2023, Intercom, Inc. ( legal@intercom.io ) with Reserved Font Name "Inter".

## Page changes today: 512 with real text changes (176 navigation-only)

- Lucid Trading (firm) https://support.lucidtrading.com/: +2 / -2 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +4 / -4 lines
- Top One Futures (firm) https://www.toponefutures.com/: +4 / -4 lines
- FXIFY (firm) https://fxify.com/: +3 / -3 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +1 / -0 lines
- The5ers (firm) https://the5ers.com/: +76 / -50 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +63 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +40 / -47 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +11 / -1 lines
- Aave (docs) https://aave.com/docs: +0 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +1 / -1 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +17 / -7 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +6 / -6 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +9 / -9 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +3 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +3 / -3 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +4 / -4 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -1 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +3 / -3 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +4 / -4 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +1 / -1 lines
- Blueberry Futures (firm) https://help.blueberryfutures.com/: +2 / -2 lines
- Finotive Futures (firm) https://help.finotivefutures.com/: +1 / -0 lines
- The Trading Pit Futures (firm) https://support.thetradingpit.com/: +1 / -1 lines
- Purdia Capital (firm) https://purdia.com/: +8 / -8 lines
- Traders Launch (firm) https://traderslaunch.com/: +76 / -82 lines
- DayTraders (firm) https://daytraders.com/help/collections/19787906-eod-trail-account: +2 / -2 lines
- DayTraders (firm) https://daytraders.com/help/collections/19788884-trading-rules-and-guidelines: +2 / -2 lines
- DayTraders (firm) https://daytraders.com/help/collections/19789820-static-accounts: +2 / -2 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +7 / -7 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- Lucid Trading (firm) https://support.lucidtrading.com/en/articles/12945790-lucidflex-evaluation-account: +2 / -2 lines
- Lucid Trading (firm) https://support.lucidtrading.com/en/articles/12945805-lucidflex-consistency-percentage: +2 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 12

### Stablecoin depegs (1)
- BOLD: Liquity BOLD at $1.0157, circulating $18,710,361 https://defillama.com/stablecoin/liquity%20bold

### New CoW solver recipients (2)
- CoW solver payouts: new recipient 0x9e5143796a99d7379bfe0991cf095748118f1bbe paid $2,015 in the last 21 days https://etherscan.io/address/0x9e5143796a99d7379bfe0991cf095748118f1bbe
- CoW solver payouts: new recipient 0x2341011c8f4e49c2622ad64ae6119ebbaf36d676 paid $1,934 in the last 21 days https://etherscan.io/address/0x2341011c8f4e49c2622ad64ae6119ebbaf36d676

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (4)
- compound: The Release of the First Growth and Incentives Tranche https://www.comp.xyz/t/the-release-of-the-first-growth-and-incentives-tranche/8356
- compound: Compound V3 Upgrades: Service Patch 2 and Partial Liquidations https://www.comp.xyz/t/compound-v3-upgrades-service-patch-2-and-partial-liquidations/8353
- morpho: Vester grants: allocation categories and treatment of vested-but-unclaimed MORPHO in circulating supply https://forum.morpho.org/t/vester-grants-allocation-categories-and-treatment-of-vested-but-unclaimed-morpho-in-circulating-supply/2579
- arbitrum: Rewarding Active Delegates - December 2026 Results https://forum.arbitrum.foundation/t/rewarding-active-delegates-december-2026-results/31812

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### New Korean KRW listings (#395 forward log) (2)
- bithumb: new KRW listing GEN (on Hyperliquid: False) — #395 paper short 
- upbit: new KRW listing NOT (on Hyperliquid: True) — #395 paper short 

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 973 transfers, COW price 0.0848, $1,406,958 to 84 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $45060.76212
- N10 wick paper (#389 S2c): 197 fills since 2026-12-01; mean net -3.19%; paper P&L $-332; new today 1
- N10b wick paper (#520 S2c): 165 fills since 2026-12-01; mean net -1.43%
- N10c minute check: 362 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 9 fills since 2026-12-01; mean net -4.97%
- N14 hourly cascade paper (#569 S2c): 257 trades since 2026-12-01; mean net -1.41%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 17 days logged; 140 subnets today (block 9741191)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1088 fills since 2026-12-01; mean net -3.83%; by venue {'aster': 612, 'extended': 284, 'backpack': 78, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 52131, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 26 today, rows 501
- N22 DEX new-pool bids (NF42): pools known 2343, scored today 6, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 2
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
