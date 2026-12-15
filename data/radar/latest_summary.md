# Radar summary 2026-12-15

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9270
- S1 reward pools: 1442
- S3 Merkl live: 766
- S4 governance hits: 65
- pages fetched ok: 1893
- pages total: 1956
- candidates surviving to ranking: 78
- of which all five filter parts verified: 19
- near-miss rows total: 33174

## Near-miss by stage/reason (top)

- first_pass / below threshold: 31736
- quality / DefiLlama outlier flag: 453
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 340
- filter / F4 price exposure, needs hedge: 197
- filter / F5 TVL < $1,000,000: 146
- deep / F2 not long-lived: 67
- deep / F1 reward not persistent: 64
- quality / implausible APR > 1000%: 47
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 17
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,731 | 9,634,763 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,243 | 5,918,043 | 20.0 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,708 | 4,215,200 | 14.8 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 640 | 1,708,963 | 13.7 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 414 | 1,359,405 | 11.1 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,920 | 16,729,020 | 10.7 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 267 | 1,014,678 | 9.6 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 687 | 2,815,281 | 8.9 | pass | unverified | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 325 | 1,358,965 | 8.7 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDC-USD₮0 CL10 - dynamic fee reward tokens ['0x43 | 396 | 1,745,281 | 8.3 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 514 | 2,286,088 | 8.2 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 674 | 3,036,726 | 8.1 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,986 | 50,125,765 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,168 | 92,016,837 | 8.0 | unverified | pass | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 221 | 1,054,236 | 7.6 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 701 | 3,361,922 | 7.6 | pass | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 388 | 1,975,909 | 7.2 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 516 | 2,684,869 | 7.0 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 22,583 | 117,754,937 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 904 | 5,003,151 | 6.6 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 537 | 3,037,591 | 6.4 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,256 | 7,185,248 | 6.4 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 460 | 2,684,696 | 6.3 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | USDC-RLUSD nan reward tokens ['0xd533a949740bb3306 | 2,165 | 13,040,981 | 6.1 | pass | unverified | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 224 | 1,404,554 | 5.8 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.73%/yr over 90 d, TVL $1,054,236, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.50%/yr over 90 d, TVL $8,600,535, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.05%/yr over 90 d, TVL $2,286,088, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- 1inch.eth: [active] [1IP-109] 1inch Public Policy & Regulatory Engagement Grant Proposal 2027 https://snapshot.org/#/1inch.eth/proposal/0x19a12ee0563fb4e38635b472170d183c1ddcef0224fa273d4f2cc7d0015da6e8
- tokenlon.eth: [active] TIP 44: Tokenlon Core Contributors Grant（Tokenlon 核心贡献者资助计划） https://snapshot.org/#/tokenlon.eth/proposal/0x2eb6df3a76a86d06fb6f9fa1aa06455aa48ddc469579ccbf19865187b89ca2a5
- plantswap.eth: [active] Proposal to move most PLANT rewards from the CAKE Vertical Garden to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x05248efcfc107aba0d21e072e7edb9e516d1ac36b23839dc8342a5292269131c
- lido-snapshot.eth: [active] 2027 Ecosystem Grant Request (EGG): Executing GOOSE-4 https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d
- 1inch.eth: [active] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [active] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
- concentratordao.eth: [active] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/concentratordao.eth/proposal/0xce9f67d0506c1899ed1ed8d2f6690604087b001e9d574587b06635764aff7329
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
- beets-gauges.eth: [closed] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
- sdcrv-gov.eth: [closed] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xf4be48fa2db26bd0c656c46ffa1bbf9dc016375d450e2ebfb03958a19b38aca0
- sdcrv-gov.eth: [closed] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xac477220192616147c2bf87b66e023e407887753147ad4fe077ec1a548e1c2d1
- sdcrv-gov.eth: [closed] Kill emissions for the following pools on Ethereum mainnet: sDUSDfrxUSD (0x6cfD300bF4e3F879ba0C33c800 https://snapshot.org/#/sdcrv-gov.eth/proposal/0x90ee86ed0a94c31616b81867433ff7fd5f8de8300aaecc992fd29222ddd1d46f
- sdcrv-gov.eth: [closed] Activate fxSAVE/fxUSD LlamaLend V2 on Ethereum: set a 3,000,000 fxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3ee038ea3b9cf25d29c1e0c8562dc5d891ae5e68800dec97bb8221360ecf81be

## Prop-firm rule/price changes today: 571 pages

- **Topstep** https://www.topstep.com/: $6,000 / $430 / $31,079
- **Earn2Trade** https://www.earn2trade.com/: What fees does Earn2Trade® charge? Your initial cost is a monthly subscription fee with the Trader Career Path® and The Gauntlet Mini™, or a / Earn2Trade® exam participants are permitted to trade Futures products only, listed on the following exchanges: CME, COMEX, NYMEX & CBOT. Tra
- **Elite Trader Funding** https://elitetraderfunding.com/: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **E8 Markets** https://e8markets.com/: Average First Payout $5,859 / $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,437+ traders
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.7 from 29 re
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **AquaFunded Futures** https://aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **Purdia Capital** https://purdia.com/: Purdia Capital — Transparent Proprietary Trading Purdia Capital Instant Funding Evaluations Payouts Pilot EN English / Established 2022 · Futures Trading · Up to 90% Profit Split / 90 % Maximum profit split
- **Traders Launch** https://traderslaunch.com/: $909.77 / $338.88 / $330
- **FuturesElite** https://futureselite.com/: $14.5M+ / $14.5M+ paid out · every certificate public · shared by traders on Discord
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: S2F Payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 3 Signature 20K 7 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $1,555.20 / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $493.20 / $990.00 / $1,829.70
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $2,666.42 / $2,666.42
- **Blue Guardian** https://www.blueguardian.com/payouts: $72,118 / $72,118 / $72,118
- **Blue Guardian** https://help.blueguardian.com/en/articles/18446026-zero-account-rules: How fast can I get paid? Once your balance is above the buffer, you can request a payout every day. Requests are processed within 24 busines
- **Earn2Trade** https://www.earn2trade.com/access: Who funds me after I pass? Earn2Trade® is a futures prop firm. Funded trading accounts are provided through our funding partners. After you  / Earn2Trade® exam participants are permitted to trade Futures products only, listed on the following exchanges: CME, COMEX, NYMEX & CBOT. Tra
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: If you are a user from a country that has recently been added to the sanctioned list, you will not be able to continue or reset your evaluat / When a subscription is purchased using a promotional discount, the price displayed at checkout applies to the initial subscription period on
- **Earn2Trade** https://www.earn2trade.com/customer-support-policy: Inquiries submitted via live chat, electronic mail, or messaging platforms may be initially processed or responded to by automated artificia / Earn2Trade® exam participants are permitted to trade Futures products only, listed on the following exchanges: CME, COMEX, NYMEX & CBOT. Tra
- **FundedNext Futures** https://fundednext.com/cfds: $59.99
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **FXIFY** https://trader.fxify.com/purchasechallenge: $5 Plan - Pay later
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/elite: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/active-trade-days: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/blog/is-elite-trader-funding-sim-funded-the-truth-about-our-funding-model: Elite Trader Funding uses sim-funded accounts as a structured progression path to real market capital. After passing an evaluation with no t / This is where Elite Trader Funding stands apart from most competitors. Traders are considered for LIVE ELITE once they meet any one of: 1 Re / No cap on LIVE ELITE withdrawals. The $25,000 cap applies only to Elite Sim-Funded Rewards.
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **The5ers** https://the5ers.com/faqs/: Bootcamp 6 Articles FAQ 29 Articles General 17 Articles High Stakes 13 Articles Hyper Growth 8 Articles New Program: ProGrowth 5 Articles NE
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,137 per payout. We provide top-notch support and superb trading conditions. Tr / 4h ago $25,000 Classic Markets +$438 / 4h ago $200,000 Classic Markets +$6,664
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,859
- **HyroTrader** https://hyrotrader.com/transparency/: $10,081,631 / $1,947,686 / $1,486
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/: 3 How Do I Request a Payout?
- **City Traders Imperium** https://citytradersimperium.com/affiliates-terms-and-conditions/: After your acceptance into the Affiliate Program, you must keep your City Traders Imperium dashboard account complete and up to date, includ / Are not clicks sent by a bot or other automated web program.
- **DayTraders** https://daytraders.com/payouts: $1,950 / $2,000 / $2,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,443,679 / Dec 26 $5,443,679 paid to date / Requested $1,800
- **Traders Launch** https://traderslaunch.com/results: $909.77 / $338.88 / $330
- **Topstep** https://help.topstep.com/en/articles/13620045-what-is-the-responsible-trading-program: Under the Focused Trader Program, Traders are limited to one Express Funded Account at a time. Under the Responsible Trading Program, Trader / Each one will automatically have a Daily Loss Limit. For Express Funded Accounts, there's an additional restriction: once you pass a Trading
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $2,666.42
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: How fast can I get paid? Once your balance is above the buffer, you can request a payout every day. Requests are processed within 24 busines
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: Applies to: Futures Reserve account rules Reserve Futures plan: profit target, consistency, optional daily loss limit, EOD trailing drawdown
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Eligible payout requests are processed within 24 business hours. Payouts are processed between 9 AM and 5 PM Dubai time (GMT+4), Monday to F
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: TL;DR: Earn2Trade Access is a 60-calendar-day futures funding evaluation with a single one-time payment ($109–$369 regular, no monthly subsc / How much does Earn2Trade Access cost, and how do resets work? / Account size Regular price (60 days) Regular reset price Profit target EOD drawdown Drawdown stops trailing at Contract limit
- **Top One Futures** https://help.toponefutures.com/en/articles/13904864-elite-daily-v2-maximum-account-rules: Elite Daily V2 – Daily Payout Rules
- **FTMO** https://ftmo.com/en/faq/how-many-accounts-can-i-have/: the €80,000 FTMO Account (2-Step) counts towards the Maximum Allocation as $100,000 FTMO Account / the €10,000 FTMO Account (2-Step) counts towards the Maximum Allocation as $10,000 FTMO Account
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: Quick Payout. Nice that there's still firms out there that honor their commitment Steve / They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/7060909-what-is-alpha-capital-group-s-policy-against-gambling-in-trading: Trades initiated just before and closed right after the restricted high-impact news trading window on Pro/One/Three/Direct/Alpha Ops models,
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/9293522-can-i-trade-news: On our Qualified Analyst Pro / One / Three / Direct / Alpha Ops accounts, you are NOT permitted to execute any new trades or close existing 
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568482-futures-glossary: The other choice. You receive 50% of the MLL of each eligible account, paid in full with no profit split. Your SIM Funded Accounts and your 
- **AquaFunded Futures** https://www.aquafunded.com: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **AquaFunded Futures** https://www.aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **Topstep** https://help.topstep.com/en/articles/13620045-what-is-the-responsible-trader-program: Under the Focused Trader Program, Traders are limited to one Express Funded Account at a time. Under the Responsible Trading Program, Trader / Each one will automatically have a Daily Loss Limit. For Express Funded Accounts, there's an additional restriction: once you pass a Trading

## Page changes today: 465 with real text changes (114 navigation-only)

- Topstep (firm) https://www.topstep.com/: +95 / -95 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +0 / -1 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +9 / -9 lines
- Top One Futures (firm) https://www.toponefutures.com/: +2 / -2 lines
- FTMO (firm) https://ftmo.com/en/: +4 / -6 lines
- FTMO (firm) https://ftmo.com/en/faq/: +2 / -2 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +26 / -24 lines
- The5ers (firm) https://the5ers.com/: +4 / -4 lines
- E8 Markets (firm) https://e8markets.com/: +42 / -42 lines
- BrightFunded (firm) https://brightfunded.com/: +0 / -2 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +47 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +32 / -32 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +11 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +41 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- dYdX v4 (release) https://github.com/dydxprotocol/v4-chain/releases.atom: +5 / -5 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +3 / -3 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +6 / -8 lines
- Purdia Capital (firm) https://purdia.com/: +103 / -0 lines
- Traders Launch (firm) https://traderslaunch.com/: +76 / -64 lines
- FuturesElite (firm) https://futureselite.com/: +2 / -2 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/10296582-prohibited-conduct: +3 / -3 lines
- Lucid Trading (firm) https://support.lucidtrading.com/en/articles/16558826-new-live-structure: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +2 / -0 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +3 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +7 / -7 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 8

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- morpho: [RFC] EquityGuard Grant Request: Open RWA Session-Gap Monitor & Self-Pump-Immune Oracle Reference for Tokenized-Stock Markets on Base https://forum.morpho.org/t/rfc-equityguard-grant-request-open-rwa-session-gap-monitor-self-pump-immune-oracle-reference-for-tokenized-stock-markets-on-base/2572
- dydx: [DRC] Transition of the dYdX Grants Program to the dYdX Foundation and Wind-Down of dYdX Grants Ltd https://dydx.forum/t/drc-transition-of-the-dydx-grants-program-to-the-dydx-foundation-and-wind-down-of-dydx-grants-ltd/5427

### Perp-venue volume surges (2)
- Deribit: 24h volume $5,639,439,202, 2.5x the level 7+ days ago 
- Paradex: 24h volume $21,389,432, 4.4x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (1)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/

### New Korean KRW listings (#395 forward log) (2)
- bithumb: new KRW listing MEME (on Hyperliquid: True) — #395 paper short 
- bithumb: new KRW listing QNT (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 659 transfers, COW price 0.08, $1,217,011 to 45 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $45132.05
- N10 wick paper (#389 S2c): 195 fills since 2026-12-01; mean net -3.07%; paper P&L $102; new today 2
- N10b wick paper (#520 S2c): 163 fills since 2026-12-01; mean net -1.42%
- N10c minute check: 358 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 8 fills since 2026-12-01; mean net -4.49%
- N14 hourly cascade paper (#569 S2c): 249 trades since 2026-12-01; mean net -1.48%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 15 days logged; 140 subnets today (block 9730729)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1050 fills since 2026-12-01; mean net -3.59%; by venue {'aster': 585, 'extended': 274, 'backpack': 78, 'pacifica': 69, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 47084, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 26 today, rows 449
- N22 DEX new-pool bids (NF42): pools known 2123, scored today 18, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 10 logged since start, 1 on Hyperliquid; new today 2
- N12b Upbit frenzy signals (#551): 10 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
