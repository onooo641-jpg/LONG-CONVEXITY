# Radar summary 2026-12-16

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9273
- S1 reward pools: 1449
- S3 Merkl live: 778
- S4 governance hits: 66
- pages fetched ok: 1981
- pages total: 2034
- candidates surviving to ranking: 75
- of which all five filter parts verified: 19
- near-miss rows total: 34506

## Near-miss by stage/reason (top)

- first_pass / below threshold: 33059
- quality / DefiLlama outlier flag: 455
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 341
- filter / F4 price exposure, needs hedge: 198
- filter / F5 TVL < $1,000,000: 146
- deep / F2 not long-lived: 67
- deep / F1 reward not persistent: 65
- quality / implausible APR > 1000%: 47
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 17
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,734 | 9,638,835 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 3,343 | 6,100,227 | 20.0 | unverified | unverified | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,713,815 | 13.7 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,703 | 4,622,858 | 13.4 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Arbitrum | USDG-USDC CL1 - dynamic fee reward tokens ['0x436a | 415 | 1,293,545 | 11.7 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 397 | 1,302,409 | 11.1 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 5,184 | 17,728,980 | 10.7 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 754 | 2,812,164 | 9.8 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 252 | 1,013,592 | 9.1 | pass | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 319 | 1,358,966 | 8.6 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 516 | 2,295,541 | 8.2 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Arbitrum | USDC-USD₮0 CL10 - dynamic fee reward tokens ['0x43 | 396 | 1,785,125 | 8.1 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,989 | 50,137,988 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,931 | 95,498,518 | 8.0 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 650 | 2,995,423 | 7.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 689 | 3,358,148 | 7.5 | pass | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 211 | 1,093,573 | 7.0 | pass | pass | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 22,865 | 119,227,055 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 507 | 2,682,081 | 6.9 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 387 | 2,201,833 | 6.4 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 517 | 3,036,129 | 6.2 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 896 | 5,285,398 | 6.2 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 450 | 2,682,406 | 6.1 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | USDC-RLUSD nan reward tokens ['0xd533a949740bb3306 | 2,165 | 13,040,849 | 6.1 | pass | unverified | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 229 | 1,396,737 | 6.0 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.64%/yr over 90 d, TVL $1,093,573, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.50%/yr over 90 d, TVL $8,607,794, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.06%/yr over 90 d, TVL $2,295,541, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- beets-gauges.eth: [pending] Beets Sonic gauge vote (Round 51) https://snapshot.org/#/beets-gauges.eth/proposal/0xa30b4fe347288136ce15847119015ec842a0d8f1b4fcd20288bc54775b5d8895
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

## Prop-firm rule/price changes today: 244 pages

- **Alpha Futures** https://alpha-futures.com/: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Blue Guardian** https://www.blueguardian.com/: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $80.55 / $96.55 / $112.55
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,447+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Fˁ��C�X�?ðz$2⏋Z�8%V� �L]}%�
- **Lux Trading Firm** https://luxtradingfirm.com/: $1,000,000 / $1,000,000
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 1 Signature 5K 12 payouts / 2 Signature 20K 9 payouts / 3 Signature 10K 8 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $528.62 / $1,358.10 / $450.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $6,000.00 / $800.00 / $3,579.20
- **Alpha Futures** https://alpha-futures.com/ops-003: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Blue Guardian** https://www.blueguardian.com/faq: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/payouts: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/terms-and-conditions: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/privacy-policy: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/refund-policy: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Earn2Trade** https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: Trader Career Path® Monthly subscription Yes (by account size) $139 from 1st payout ($0 upfront) 80% (scales up to $400,000*) / The Gauntlet Mini™ Monthly subscription Yes (by account size) $139 from 1st payout ($0 upfront) 80% (accounts up to $200,000*)
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,131 per payout. We provide top-notch support and superb trading conditions. Tr / 2h ago $50,000 Futures +$982 / 2h ago $50,000 Perpetual +$587
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $7,850 / $6,455 / $1,833
- **HyroTrader** https://hyrotrader.com/transparency/: $10,083,881 / $1,949,937 / $499,194
- **City Traders Imperium** https://citytradersimperium.com/affiliates-terms-and-conditions/: 1. Introduction 2. The Agreement 3. Definitions 4. Assent & Acceptance 5. Age Restriction 6. Program Sign-Up 7. Non-Exclusivity 8. Affiliate / We are not obligated to provide you with an explanation for your rejection, but please be advised we may reject partnership applicants for a / The Affiliate must not use paid advertising of any kind to promote the Company or its products and services, or to send users to the Company
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/836375-stocks-rules: Max Drawdown (trailing EOD, 5%)
- **DayTraders** https://daytraders.com/payouts: $1,000
- **MyFundedFutures** https://myfundedfutures.com/coupons: $6,000.00 / $800.00 / $3,579.20
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12011241-hedging-what-you-should-know: 2% Price Limit Rule
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 1 Signature 5K 12 payouts / 2 Signature 20K 9 payouts
- **TradeDay** https://www.tradeday.com/pt/cookie-policy: Os cookies funcionais são cookies que permitem que um Website se lembre das escolhas que fez no passado e da forma como utiliza o Website. P
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · DIRECTBOGO 25K Direct: buy
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810136-payouts: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810138-trading-rules: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426756-reserve-account-rules: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810134-getting-started: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810137-billing-and-accounts: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810139-platforms-and-instruments: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810142-affiliates-and-competitions: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426598-kyc-verification-what-you-need-and-when: RESERVE 50K + FREE FIRST RESET / Day 3 | Reserve 50K at $124 Code: DAY3RESET / RESERVE 50K + FREE FIRST RESET
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $7.850 / $7.850 / $2,900
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $7.850 / $6.455 / $1.833
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $7,850 / $6,455 / $1,833
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $6,455 / $6,455 / $2,350
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $7,850 / $6,455 / $1,833
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15030237-friends-program: How to receive a $50 and 5% credit bonus? / For additional purchases by your friend, you will also receive a 5% credit bonus of the final price of the account your friend pays.
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Overview Challenges 24 Reviews 89 Offers 1 Announcements 4 Payouts New Discussions 0
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,577.42 / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **Blue Guardian** https://www.blueguardian.com/payouts: $496.23
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **E8 Markets** https://e8markets.com/e8-traders-stories: 3h ago $50,000 Futures +$982 / 3h ago $50,000 Perpetual +$587 / 3h ago $50,000 Futures +$968
- **HyroTrader** https://hyrotrader.com/transparency/: $10,084,035 / $1,485 / $499,348
- **Crypto Fund Trader** https://cryptofundtrader.com/privacy-policy/: privacy term has the same effect as the Terms of Service and is limited / with your consent and approval. Such information includes but is not limited to, your name, email, contact / 1.2. Automatically collected information. When you use Crypto Fund Trader Services, it may read your
- **Traders Launch** https://traderslaunch.com/terms: Three documents work together. These Terms carry your rights and ours. The rules page ( /rules ) carries the trading and payout rules, the n / "Plan card" means the description of the plan you bought, as shown at purchase: size, price, profit target, drawdown, profit split, payout l / Arbitration. To the fullest extent permitted by law, and except as stated below, any dispute between you and Traders Launch LLC arising from
- **Traders Launch** https://traderslaunch.com/privacy: Ad matching and customer audiences: where advertising is on for you, we send Meta and X a hashed copy of details from your account: email, p
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide

## Page changes today: 187 with real text changes (70 navigation-only)

- Tradeify (firm) https://tradeify.co/: +3 / -2 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +10 / -9 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +19 / -18 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +65 / -47 lines
- Lux Trading Firm (firm) https://luxtradingfirm.com/: +8 / -0 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +30 / -32 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Morpho (docs) https://docs.morpho.org/: +7 / -6 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +3 / -3 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +24 / -24 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +1 / -1 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +7 / -2 lines
- edgeX docs (mm_program) https://edgex-1.gitbook.io/edgeX-documentation: +1 / -0 lines
- Lucid Trading (firm) https://support.lucidtrading.com/en/articles/11404734-prohibited-hedging: +1 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +16 / -18 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +16 / -22 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +7 / -7 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8229993-restricted-countries-policy: +1 / -0 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/ops-003: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/terms-and-conditions: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/privacy-policy: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: +1 / -1 lines
- Alpha Futures (firm_sub) https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: +1 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Extreme funding (1)
- PURR: funding +339%/yr, open interest $5,542,552 https://app.hyperliquid.xyz/trade/PURR

### Governance: incentives / bot programmes (2)
- morpho: [RFC] DeFiFormalLab Grant Request: OevShieldPreLiqV3Vault & Multi-Chain Morpho Formal Verification Suite (60,000 MORPHO) https://forum.morpho.org/t/rfc-defiformallab-grant-request-oevshieldpreliqv3vault-multi-chain-morpho-formal-verification-suite-60-000-morpho/2575
- celo: Altana on Celo: Prezenti Frontier Grant Completion Report [Project Complete] https://forum.celo.org/t/altana-on-celo-prezenti-frontier-grant-completion-report-project-complete/14446

### Malaysia access / bot-role docs / market-maker programme changes (3)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: install). Also serves 22 keyless live read-only market, / account, and analytics tools. Local install: https://orderly.network/docs/home
- edgeX docs: changed:  https://edgex-1.gitbook.io/edgeX-documentation

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 659 transfers, COW price 0.08100470750000001, $1,232,296 to 45 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $43765.3106036
- N10 wick paper (#389 S2c): 196 fills since 2026-12-01; mean net -3.18%; paper P&L $-257; new today 0
- N10b wick paper (#520 S2c): 164 fills since 2026-12-01; mean net -1.53%
- N10c minute check: 360 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 8 fills since 2026-12-01; mean net -4.49%
- N14 hourly cascade paper (#569 S2c): 255 trades since 2026-12-01; mean net -1.51%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 16 days logged (today already done)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1074 fills since 2026-12-01; mean net -3.76%; by venue {'aster': 601, 'extended': 281, 'backpack': 78, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 49682, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 26 today, rows 475
- N22 DEX new-pool bids (NF42): pools known 2283, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 10 logged since start, 1 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 11 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
