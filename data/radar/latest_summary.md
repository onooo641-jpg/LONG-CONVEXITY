# Radar summary 2026-12-19

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9304
- S1 reward pools: 1459
- S3 Merkl live: 799
- S4 governance hits: 70
- pages fetched ok: 2345
- pages total: 2420
- candidates surviving to ranking: 85
- of which all five filter parts verified: 19
- near-miss rows total: 37481

## Near-miss by stage/reason (top)

- first_pass / below threshold: 35950
- quality / DefiLlama outlier flag: 472
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 356
- filter / F4 price exposure, needs hedge: 203
- filter / F5 TVL < $1,000,000: 163
- deep / F2 not long-lived: 68
- deep / F1 reward not persistent: 66
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-12-17): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,746 | 9,656,349 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,626 | 6,850,171 | 19.3 | unverified | unverified | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 640 | 1,745,996 | 13.4 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,758 | 4,800,893 | 13.4 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 448 | 1,394,115 | 11.7 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,908 | 16,621,203 | 10.8 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 852 | 2,902,608 | 10.7 | pass | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 12,879 | 44,769,459 | 10.5 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,177 | 4,261,359 | 10.1 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 251 | 1,012,813 | 9.1 | pass | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 308 | 1,245,753 | 9.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 726 | 2,982,034 | 8.9 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 613 | 2,664,126 | 8.4 | pass | pass | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 248 | 1,089,393 | 8.3 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 784 | 3,450,115 | 8.3 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,241 | 10,001,594 | 8.2 | fail | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 230 | 1,038,295 | 8.1 | fail | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 16,978 | 77,460,841 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,544 | 102,855,784 | 8.0 | unverified | pass | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 432 | 2,075,245 | 7.6 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,413 | 6,838,853 | 7.5 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 572 | 2,782,060 | 7.5 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xa12cc123ba206d4031d | 1,120 | 5,674,237 | 7.2 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 585 | 3,022,557 | 7.1 | pass | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 23,830 | 124,258,493 | 7.0 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.34%/yr over 90 d, TVL $1,089,393, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.49%/yr over 90 d, TVL $8,606,246, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.09%/yr over 90 d, TVL $2,664,126, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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
- snapshot.dcl.eth: [closed] Add the location -22,25 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x2d410eeb2d538ec30aaae044dfc78bae0735c3ad5adc86bd32e035371008c0e3
- sdcrv-gov.eth: [closed] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
- sparkfi.eth: [closed] SAEP-27: Update SubProxy Management to Fund stSPK Staking Rewards from SPK Buybacks https://snapshot.org/#/sparkfi.eth/proposal/0xb061c43bda4dcef0fc170b6f9f94d246d3bb24bf811b197d2daf009c86d18664
- grants.ssvnetwork.eth: [closed] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [closed] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [closed] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [closed] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [closed] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7

## Prop-firm rule/price changes today: 450 pages

- **Blue Guardian** https://www.blueguardian.com/: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: Up to 90% off, with sale prices on all platforms. / $98.45 / $114.45
- **E8 Markets** https://e8markets.com/: 35% OFF $5K $48 $32 35% OFF $10K $88 $58 35% OFF $25K $188 $123 35% OFF $50K $288 $188 35% OFF $100K Recommended $488 $318 35% OFF $200K $79 / $488 $318 / Save $170 with code SANTA
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: 90% (100% option at checkout, +25% on price) / 90% split (100% option at checkout), no consistency rule.
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Overview Challenges 8 Reviews 9 Offers 0 Payouts New Discussions 0 / Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 2.9 from 9 revi
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Overview Challenges 19 Reviews 9 Offers 4 Payouts New Discussions 0 / Ylos Trading - Static Prime - 1-step - 25K $396.00 / $990.00
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Overview Challenges 5 Reviews 11 Offers 0 Payouts New Discussions 0 / The Trading Pit - Futures Instant - Instant 100K $699.00 / The Trading Pit - Futures Instant - Instant 50K $499.00
- **Traders Launch** https://traderslaunch.com/: $2,785.27 / $2,153.27 / $1,391.67
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 2 Signature 10K 10 payouts / 3 Signature 20K 9 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,038.40 / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $636.73 / $1,007.17
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $636.73 / $1,007.17 / $1,446.12
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: 2 6% 3-4% 50k = 5 contracts/50 micros, 100k =10 contracts/100 micros, 150k = 15 contracts/150 micros None starting at $129 None 50% — One tr
- **Blue Guardian** https://www.blueguardian.com/faq: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/payouts: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / $530.01
- **Blue Guardian** https://www.blueguardian.com/terms-and-conditions: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/privacy-policy: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/refund-policy: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **FundedNext Futures** https://fundednext.com/usa/cfds: $49.99
- **FundedNext** https://fundednext.com/cfds: $59.99
- **FundedNext** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **Breakout** https://www.breakoutprop.com/article/mastering-drawdown-a-guide-to-equity-limits-at-breakout/: Stocks bounced off their broadest selloff since April 2025, Bitcoin lagged near $45,000, and Breakout's December leaderboard is running hot.
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,116 per payout. We provide top-notch support and superb trading conditions. Tr / 10h ago $10,000 Classic Markets +$100 / 11h ago $50,000 Classic Markets +$182
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: 35% OFF $5K $48 $32 35% OFF $10K $88 $58 35% OFF $25K $188 $123 35% OFF $50K $288 $188 35% OFF $100K Recommended $488 $318 35% OFF $200K $79 / $488 $318 / Save $170 with code SANTA
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $7,980 / $4,420 / $5,800
- **HyroTrader** https://hyrotrader.com/transparency/: $10,148,356 / $1,974,891 / $1,480
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: b. YOU AUTOMATICALLY LOSE YOUR RIGHT TO WITHDRAW FROM
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/836375-stocks-rules: Profit Target (6%) / Reach the Profit Target for your account size — 6% ($1,750 on $25K, $3,500 on $50K) — without breaking any rules. There is no time limit.
- **DayTraders** https://daytraders.com/payouts: $500 / $500 / $3,000
- **Traders Launch** https://traderslaunch.com/results: $2,785.27 / $2,153.27 / $1,391.67
- **Topstep** https://help.topstep.com/en/articles/8284225-how-to-ensure-i-am-not-trading-within-2-of-a-price-limit: CME Equity Futures: How Price Limits Work / Price Limits and Circuit Breakers keep markets orderly when prices move too far or too fast. The CME uses price limits and circuit breakers  / The most a contract can move from the prior day’s settlement price. The market stays open, but no trades happen beyond the limit.
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $7,861.50 / $7,765.00 / $1,065.03
- **Topstep** https://help.topstep.com/en/articles/8284207-what-is-the-daily-loss-limit-and-what-happens-if-i-exceed-it: ☝️ A DLL lock is a session lock, not a rule violation. No Reset is needed. Account stays eligible for funding. / Example: $150K Trading Combine® with a $3,000 DLL. Net P&L hits -$3,000 → auto-liquidated. Monday to Thursday, trading resumes at 5 PM CT to
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: ⚠️ Please note: Choosing Option 2 (Final Payout to Brokerage) or Option 3 (Final Payout to Cash Out) forfeits your move to the Live Funded A / * Except the $25K Live Funded Account, which has a minimum starting balance of $5,000 / A Live Funded Account is final once you confirm it. A Final Payout (to Cash Out or Brokerage) is final once you submit your Payout request— 
- **Topstep** https://help.topstep.com/en/articles/8284120: Topstep covers Level 1 market data (Top of Book) for all 4 exchanges on Trading Combine® and Express Funded Account® (XFA) accounts at no co / $44/month + tax / ⚠️ Starting with your December 31, 2026 renewal, your Level 2 subscription will renew at $44 per month (excl. tax) because CME Group is incr
- **Topstep** https://help.topstep.com/en/articles/10490293-daily-loss-limit-in-the-trading-combine-and-express-funded-account: ☝️ A DLL lock is a session lock, not a rule violation. No Reset is needed. Account stays eligible for funding. / Example: $150K Trading Combine® with a $3,000 DLL. Net P&L hits -$3,000 → auto-liquidated. Monday to Thursday, trading resumes at 5 PM CT to
- **Topstep** https://help.topstep.com/en/articles/8284116-eligibility-faq: *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Don't trade while there. Trading from an ineligible country — even briefly — may trigger a review by the Trust team. Similarly, if you initi
- **Topstep** https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep: *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Don't trade while there. Trading from an ineligible country — even briefly — may trigger a review by the Trust team. Similarly, if you initi
- **Topstep** https://help.topstep.com/en/articles/8284120-level-1-and-level-2-market-data: Topstep covers Level 1 market data (Top of Book) for all 4 exchanges on Trading Combine® and Express Funded Account® (XFA) accounts at no co / $44/month + tax / ⚠️ Starting with your December 31, 2026 renewal, your Level 2 subscription will renew at $44 per month (excl. tax) because CME Group is incr
- **Topstep** https://help.topstep.com/en/articles/8284225-staying-outside-the-2-price-limit-zone: CME Equity Futures: How Price Limits Work / Price Limits and Circuit Breakers keep markets orderly when prices move too far or too fast. The CME uses price limits and circuit breakers  / The most a contract can move from the prior day’s settlement price. The market stays open, but no trades happen beyond the limit.
- **Topstep** https://help.topstep.com/en/articles/13545889-cme-velocity-logic: Staying Outside the 2% Price Limit Zone
- **Topstep** https://help.topstep.com/en/articles/16948328-topstepx-price-alerts: Staying Outside the 2% Price Limit Zone
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,920.00 / $1,710.40 / $3,108.00
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8528346-keys-to-managing-your-funded-account: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Guide to Your First Payout: Quick and Easy Process
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: From $89 a month (Zero, 25K simulated); Standard from $149 and Advanced from $209 a month (50K simulated)
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: Update – 12. Juli 2026: Alpha Futures und NinjaTrader (einschließlich Tradovate und TradingView, die über Tradovate angebunden waren) haben 
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: Regla de consistencia — limita qué parte de la ganancia total puede venir de una sola sesión: 50% en las evaluaciones Standard, 40% en las e / «Challenge de futures prop» es la jerga del sector para el mismo paso de evaluación. La diferencia es de terminología, no de mecánica. Alpha
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: Mise à jour du 12 juillet 2026 : Alpha Futures et NinjaTrader (y compris Tradovate et TradingView, qui se connectaient via Tradovate) ont mi
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: Aggiornamento — 12 luglio 2026: Alpha Futures e NinjaTrader (inclusi Tradovate e TradingView, che si collegavano tramite Tradovate) hanno in / Regola di consistenza — limita quanta parte del profitto totale può arrivare da una sola sessione: 50% nelle valutazioni Standard, 40% nelle
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: Standard $149/month for 50K 50% 40% between performance fee requests
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: Forma parte de nuestra serie sobre futures prop. Empieza por ¿Qué es una futures prop firm? , y luego explora: Reglas de la comisión de rend / Los Qualified Traders deben seguir cumpliendo los requisitos de su tipo de cuenta. Las revisiones de cuenta, los límites de pago, las reglas
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: Fa parte della nostra serie sulle futures prop. Parti da Cos'è una futures prop firm? , poi approfondisci: Regole sulle commissioni di perfo
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: Alpha Futures One-step evaluation (Zero, Standard, Advanced, and Static while the OPS 003 limited release is open); Direct skips the evaluat
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810136-payouts: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810138-trading-rules: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426756-reserve-account-rules: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810134-getting-started: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810137-billing-and-accounts: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810139-platforms-and-instruments: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810142-affiliates-and-competitions: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426598-kyc-verification-what-you-need-and-when: Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45 / Day 6 | Skip the eval, funded today: $319.92 Code: DIRECT45
- **Earn2Trade** https://help.earn2trade.com/en/articles/3224526-are-there-any-restrictions-on-when-i-can-trade-in-my-evaluation-account: Earn2Trade® Access: Access follows the same approved CME trading hours, with approved trading times automatically enforced before market clo
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: A single one-time payment gives you 60 calendar days to reach your profit target while keeping your best day at 40% or less of total profit 
- **Breakout** https://www.breakoutprop.com/article/single-stocks-on-breakout/: Stocks bounced off their broadest selloff since April 2025, Bitcoin lagged near $45,000, and Breakout's December leaderboard is running hot.
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $7.980 / $5,800 / $720
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $7.980 / $4.420 / $5.800
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $7,980 / $4,420 / $5,800
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $7,980 / $4,420 / $5,800
- **City Traders Imperium** https://citytradersimperium.com/terms-conditions-of-service: Skill assessment programs and simulated demo trading services are provided exclusively by City Traders Imperium Limited, a company incorpora / Legal Disclosure: City Traders Imperium Limited provides access to simulated trading skill assessment programs designed solely for the evalu / No Client Funds / No Live Trading: Neither CTI FZCO nor City Traders Imperium Limited is a broker, dealer, exchange, or investment adviser, 
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $7,861.50 / $7,765.00 / $1,065.03
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $7,861.50 / $7,765.00 / $1,065.03
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $7,861.50 / $7,765.00 / $1,065.03

## Page changes today: 252 with real text changes (211 navigation-only)

- Take Profit Trader (firm) https://www.takeprofittrader.com/: +1 / -45 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +4 / -4 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +1 / -1 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +18 / -18 lines
- FXIFY (firm) https://fxify.com/: +2 / -9 lines
- The5ers (firm) https://the5ers.com/: +6 / -6 lines
- E8 Markets (firm) https://e8markets.com/: +51 / -52 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +1 / -1 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +1 / -1 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +49 / -46 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +6 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +6 / -6 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +20 / -11 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +8 / -24 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +76 / -78 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +6 / -6 lines
- CoW solver rewards (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md: +33 / -7 lines
- Chainlink Automation (bot_docs) https://docs.chain.link/chainlink-automation: +1 / -1 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- edgeX docs (mm_program) https://edgex-1.gitbook.io/edgeX-documentation: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +3 / -3 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284197-trading-combine-parameters: +2 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +3 / -3 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +13 / -13 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 11

### Stablecoin depegs (1)
- LUSD: Liquity USD at $1.0169, circulating $23,890,213 https://defillama.com/stablecoin/liquity%20usd

### Extreme funding (1)
- XTEN: funding +165%/yr, open interest $8,983,809 https://app.hyperliquid.xyz/trade/XTEN

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- lido: Request for DAO consideration: compensation for 2,038.29 ETH received by the EL Rewards Vault during a whitehat rescue of a compromised validator withdrawal https://research.lido.fi/t/request-for-dao-consideration-compensation-for-2-038-29-eth-received-by-the-el-rewards-vault-during-a-whitehat-rescue-of-a-compromised-validator-withdrawal/12323

### Perp-venue volume surges (1)
- IO Trader: 24h volume $322,612,032, 2.2x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (6)
- CoW solver rewards (docs source): changed: The quote budget is distributed at the end of each accounting period according to a quote metric: solver $$i$$ receives / \frac{m_i}{\sum_j m_j}\cdot B, https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md
- UniswapX fillers: changed:  https://docs.uniswap.org/contracts/uniswapx/overview
- Chainlink Automation: changed: Chainlink Automation v1.x was deprecated on June 30, 2026, and v2.1 was deprecated on July 31, 2026 (testnet: June 24, 2 https://docs.chain.link/chainlink-automation
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home
- edgeX docs: changed: Last updated 9 months ago https://edgex-1.gitbook.io/edgeX-documentation

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 450 transfers, COW price 0.095524954, $148,212 to 80 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47105.105229
- N10 wick paper (#389 S2c): 199 fills since 2026-12-01; mean net -3.03%; paper P&L $39; new today 2
- N10b wick paper (#520 S2c): 166 fills since 2026-12-01; mean net -1.35%
- N10c minute check: 365 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 10 fills since 2026-12-01; mean net -4.73%
- N14 hourly cascade paper (#569 S2c): 261 trades since 2026-12-01; mean net -1.37%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 19 days logged; 141 subnets today (block 9755462)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1113 fills since 2026-12-01; mean net -3.71%; by venue {'aster': 630, 'extended': 290, 'backpack': 79, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 57362, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 24 today, rows 550
- N22 DEX new-pool bids (NF42): pools known 2546, scored today 7, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
