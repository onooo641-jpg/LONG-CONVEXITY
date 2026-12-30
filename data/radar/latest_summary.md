# Radar summary 2026-12-30

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9400
- S1 reward pools: 1427
- S3 Merkl live: 780
- S4 governance hits: 54
- pages fetched ok: 2376
- pages total: 2449
- candidates surviving to ranking: 81
- of which all five filter parts verified: 18
- near-miss rows total: 45532

## Near-miss by stage/reason (top)

- first_pass / below threshold: 43867
- quality / DefiLlama outlier flag: 493
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 394
- filter / F4 price exposure, needs hedge: 216
- filter / F5 TVL < $1,000,000: 173
- deep / F1 reward not persistent: 72
- deep / F2 not long-lived: 71
- quality / implausible APR > 1000%: 64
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
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 7,774 | 11,127,063 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,789 | 4,344,956 | 15.0 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 650 | 1,816,735 | 13.1 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,910 | 16,710,873 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,430 | 46,884,721 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 1,017 | 3,677,600 | 10.1 | pass | unverified | True | False | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 346 | 1,345,140 | 9.4 | pass | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 716 | 2,971,225 | 8.8 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 821 | 3,409,359 | 8.8 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,561,113 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 813 | 3,572,572 | 8.3 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 569 | 2,541,652 | 8.2 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 21,310 | 97,225,441 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,626 | 94,108,289 | 8.0 | unverified | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 647 | 3,021,630 | 7.8 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 362 | 1,701,612 | 7.8 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 1,032 | 4,976,444 | 7.6 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 399 | 2,035,836 | 7.1 | unverified | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,407 | 132,479,343 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 323 | 1,701,497 | 6.9 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 208 | 1,147,396 | 6.6 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xA12CC123ba206d4031 | 2,064 | 12,099,750 | 6.2 | fail | fail | True | False | unverified-onchain |
| usual-usd0 | Ethereum | BUSD0 nan reward tokens ['0xC4441c2BE5d8fA8126822B | 77,693 | 465,236,456 | 6.1 | pass | pass | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 234 | 1,427,239 | 6.0 | fail | fail | True | True | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 786 | 19,858,138 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.46%/yr over 90 d, TVL $12,620,892, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.14%/yr over 90 d, TVL $3,572,572, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- curve-dex (Ethereum) FRXUSD-MSUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 5.68%/yr over 90 d, TVL $5,933,555, pool 54a73b0a-d1f0-4a82-9e9f-2a6520351527

## Governance proposals mentioning incentives (last 45d, newest 25)

- beets-gauges.eth: [pending] Beets Sonic gauge vote (Round 52) https://snapshot.org/#/beets-gauges.eth/proposal/0xdeb93d49b558cad29e78691907a311ecf8a6a0918228d59c576e62cc884fcc4b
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

## Prop-firm rule/price changes today: 334 pages

- **Topstep** https://www.topstep.com/: $2,210 / $3,000 / $2,400
- **Blue Guardian** https://www.blueguardian.com/: Saving $290.73 Max $1,308.29
- **Legends Trading** https://legendstrading.com/: Legends Trading | Legend Capital Funded Accounts to $200K / Compare accounts Review Is it legit? Rules Payouts App review Hyperliquid prop firms Referral code How to start FAQ Risk Privacy Terms © Leg
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,977+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **City Traders Imperium** https://citytradersimperium.com/: Your drawdown limit is set from your closed balance, so it never trails your open profits. / balance-based drawdown, no time limits, up to 100% profit share and CTI Academy. You can scale up to $4M with Instant Funding and Direct Fun
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: AquaFunded Futures - Instant - Instant 150K $676.65 / $1,041.00 / AquaFunded Futures - Instant - Instant 25K $184.60
- **Goat Funded Futures** https://goatfundedfutures.com/: The evaluation fee depends on your plan and account size. For example, a $50K GOAT Daily evaluation is listed at $220 (pre-discount), with n
- **Traders Launch** https://traderslaunch.com/: $590.69 / $360.90 / $300
- **Topstep** https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: Please note: Starting December 28, 2026, Traders called up to a Pro Account choose between the Pro Account and a Final Payout to Cash Out. Y
- **Topstep** https://help.topstep.com/en/articles/8284233-topstep-payout-policy: $50K Static / $8,000 / $8,000
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 1 Signature 10K 7 payouts / 2 Signature 5K 7 payouts / 3 Signature 5K 6 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / $1,188.00
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $2,077.17 / $1,407.39
- **Tradeify** https://tradeify.co/post/funded-trading-account: A funded trading account gives you access to a larger account under a firm's rules. In most modern prop firm programs , you first trade an e
- **Tradeify** https://tradeify.co/post/futures-trading-strategies-pass-prop-evaluations: After that, divide the personal stop by the number of planned losing trades you can tolerate and size each trade below that number. For exam
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: EOD (end-of-day) trailing drawdown moves your loss limit once a day, from your closing balance. Intraday trailing drawdown moves it in real  / Alpha Futures drawdown type EOD trailing Maximum Loss Limit (MLL) on every plan except Static, where the limit is fixed; none use intraday t / Static drawdown is a fixed floor that never trails up. At Alpha Futures, only the Static plan, a limited release, works this way. See Future
- **Blue Guardian** https://www.blueguardian.com/payouts: $82.45 / $164.90 / $327.37
- **FundedNext Futures** https://fundednext.com/usa/privacy-policy: sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.title / sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.title / sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.body
- **FundedNext** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext** https://fundednext.com/privacy-policy: 10. Do We Use Automated Processing, Profiling or Make Significant Decisions? / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **Legends Trading** https://legendstrading.com/legend-capital-rules: Legend.trade payouts and withdrawals Minimums, caps, what you keep, and what can delay a payout. / Legend.trade payouts and withdrawals
- **Legends Trading** https://legendstrading.com/faq: Legend.trade FAQ: Funded Accounts, Payouts, US Access / Is Legend Capital legit? + It's a real program run by Many Labs Inc., which has raised more than $5 million, and it publishes its payouts an / Legend.trade payouts and withdrawals
- **Legends Trading** https://legendstrading.com/terms: Legend.trade payouts and withdrawals
- **Legends Trading** https://legendstrading.com/funded-accounts: Legend.trade Funded Accounts: Every Price Compared / Legend.trade payouts and withdrawals
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,081 per payout. We provide top-notch support and superb trading conditions. Tr / 12h ago $10,000 Classic Markets +$177 / 15h ago $50,000 Classic Markets +$109
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17666633-futures-vs-cfd-which-one-is-for-me: Note: The 2x Payout Cap and 3 Day Payout Cycle addons are no longer sold for new purchases. Active accounts that already have the removed ad
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $642 / $4,040 / $1,160
- **HyroTrader** https://hyrotrader.com/transparency/: $10,308,006 / $2,074,608 / $1,455
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: b. YOU AUTOMATICALLY LOSE YOUR RIGHT TO WITHDRAW FROM
- **City Traders Imperium** https://citytradersimperium.com/1-step-challenge/: 1-Step Prop Firm Challenge: One Phase, 8% Target | CTI / One step. One target. No daily drawdown. / It’s a one-step challenge with a single 8% profit target. Hit it and you’re funded. There’s no second phase, no daily drawdown and no time l
- **City Traders Imperium** https://citytradersimperium.com/cti-payout-proof/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how long it takes, how we compare  / Payout: your profit moves from your trading account to your Wallet in the dashboard. Before we approve it, we check that the account followe / We approve your payout Up to 24 hours on business days
- **City Traders Imperium** https://citytradersimperium.com/balance-based-drawdown-explained/: Here’s where our approach shines: your limit stays in the same place while your trade is open, even when it shows a temporary $3,000 floatin / Our 2-Step Challenge : 5% daily drawdown ($5,000). / We publish the drawdown numbers for every program. Here’s exactly how each works:
- **City Traders Imperium** https://citytradersimperium.com/what-is-a-funded-trader-program-all-you-need-to-know/: CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: 95% of the price you paid / 95% of the price you paid / 95% of the price you paid
- **DayTraders** https://daytraders.com/payouts: $1,450 / $2,000
- **Traders Launch** https://traderslaunch.com/results: $590.69 / $360.90 / $300
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/11755943-e8-signature: $3,990 EOD - $150,000 account / $3,990 - $150,000 account
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $4,820.27 / $1,563.87 / $1,076.38
- **Topstep** https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions: Most Challenges don’t offer Resets. The Starter and Launchpad Challenges are the exception. The Starter Challenge has 2 free Resets in the C / $44/month
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: *** Choosing Final Payout to Brokerage or Final Payout to Cash Out pays out a portion of your eligible LFA starting balance. Once issued, yo / Traders who are not eligible for an LFA due to location restrictions will see the option to select a Pro Account in place of a Live Funded A / Yes. Starting December 28, 2026, Traders called up to a Pro Account can choose a Final Payout to Cash Out instead. Both options close your E
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $2,077.17 / $1,407.39 / $1,800.00
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **FTMO** https://ftmo.com/en/futures/faq/how-do-i-withdraw-my-payout-from-a-live-funded-account/: When you are moved to a Live Funded Account, we will inform you how to submit your Payout requests. Each Payout request is subject to FTMO’s / Payouts from a Live Funded Account are paid out in USD by default, and the minimum payout amount is $20 . For bank wire payouts, clients res / Available payout methods are: Wise , Revolut bank wire , and instant withdrawal via Visa Direct and Mastercard Send (Mastercard Send is not 
- **FTMO** https://ftmo.com/en/futures/faq/how-do-i-withdraw-my-payout-from-a-sim-funded-account/: Payouts from a Sim-Funded Account are paid out in USD by default, and the minimum payout amount is $20 . For bank wire payouts, clients resi / Available payout methods are: Wise , Revolut bank wire , and instant withdrawal via Visa Direct and Mastercard Send (Mastercard Send is not  / Additionally, all US-based clients must submit the appropriate IRS Form (W-9) before the first Payout request (or if the form has expired) a
- **Legends Trading** https://legendstrading.com/hyperliquid-funded-account: Legend.trade funded account review Prices, rules, payouts, and who it suits, with the downsides up front. / Legend.trade payouts and withdrawals
- **Legends Trading** https://legendstrading.com/crypto-prop-firm-no-evaluation: Legend.trade funded account review Prices, rules, payouts, and who it suits, with the downsides up front. / Legend.trade payouts and withdrawals
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: We process rewards via Rise, Crypto and Bank transfer . Skrill is no longer available as a payout method. The name on your Goat Funded Trade / Rise payouts need at least $200 in your share after the profit split. At an 80% split that means a request of at least $250, and at 60% at l / Rise runs its own identity check on top of ours, and it doesn't replace ours. If you choose Rise , the payout page shows that additional KYC
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/16003693-alpha-direct: $1k = Max 0.5 lots
- **BrightFunded** https://brightfunded.com/futures: BrightPlus pays daily once your balance is above the buffer; BrightCore pays after every 5 winning days. The minimum request is $250 and the / BrightPlus pays daily once your balance is above the buffer; BrightCore pays after every 5 winning days. The minimum request is $250 and the
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568582-what-changes-between-evaluation-and-sim-funded: Note: The 2x Payout Cap and 3 Day Payout Cycle addons are no longer sold for new purchases. Active accounts that already have the removed ad
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17507316-brightplus-vs-brightcore-which-plan-is-right-for-me: Note: The 2x Payout Cap and 3 Day Payout Cycle addons are no longer sold for new purchases. Active accounts that already have the removed ad / 100% Profit Split. 2x Payout Cap is no longer sold for new purchases / 100% Profit Split. 2x Payout Cap and 3 Day Payout Cycle are no longer sold for new purchases
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568482-futures-glossary: Note: The 2x Payout Cap and 3 Day Payout Cycle addons are no longer sold for new purchases. Active accounts that already have the removed ad
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $642 / $4,040 / $1,160
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $642 / $4,040 / $1,160
- **City Traders Imperium** https://citytradersimperium.com/ea-trading-rules/: CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **City Traders Imperium** https://citytradersimperium.com/what-is-drawdown-in-prop-trading/: A Balance-Based drawdown is calculated using your account’s closed trade results only . Floating (unrealised) profits never move your limit  / Because it’s balance-based, your limit never moves up with your open profits. That’s why CTI is a prop firm with balance-based drawdown acro / Some prop firms reset the drawdown limit based on your new, post-withdrawal balance or equity, while others keep it tied to your original fu
- **City Traders Imperium** https://citytradersimperium.com/optimizing-payouts-scaling/: Balance-based trailing drawdown stays consistent. Your 5% MTD is set from your highest closed balance, so open profits never move it. Open l / Many firms use equity-based trailing drawdowns that move with open positions, making payouts riskier over time. CTI’s balance-based trailing / CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **City Traders Imperium** https://citytradersimperium.com/how-to-pass-a-funded-account-challenge/: What if you could eliminate that pressure? Some prop firms (such as City Traders Imperium ) offer unlimited time to pass their challenges ,  / CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/articles/12879000-how-do-i-request-a-payout/: Move your profits from your trading account to your Wallet first (up to 24 hours on business days while our risk team reviews it), then with / We approve payouts within 24 hours on business days . Our risk team checks each request against our terms and conditions first. If we need m
- **City Traders Imperium** https://citytradersimperium.com/trading-the-2026-midterm-elections/: CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **City Traders Imperium** https://citytradersimperium.com/funded-trader-tax/: CTI Direct Funding and the Vest Markets Instant account both skip the challenge. Here is how they compare…
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15030237-friends-program: Credits have no cash value. You can't withdraw them, transfer them to someone else or exchange them for a Payout. / When you join through a friend's invitation or connect with a friend, they can see your payouts, number of active accounts and other trading / Using bots, scripts, or bought or collected email lists
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: The day a payout is approved doesn't count as a Qualifying Day. Payouts approved before the daily reports load (5:00–6:00 PM ET) are reflect / If you're called to live: moving to live is at the firm's discretion. All payout requests you submit that day are added together, and you ch
- **FuturesElite** https://futureselite.com/faq/nitro-rules-at-a-glance: $26,350 / $250 / $500
- **FuturesElite** https://futureselite.com/faq/instant-rules-at-a-glance: $800 / $1,200 / $3,500
- **FuturesElite** https://futureselite.com/faq/instant-payouts-and-cushion: You can request $1,200 / After a payout the balance must stay above the starting balance plus the cushion. $2,500 is available above the cushion, but the 1st payout  / 2nd payout cap
- **Topstep** https://help.topstep.com/en/articles/13747178-live-account-call-up-call-down-process: *** Choosing Final Payout to Brokerage or Final Payout to Cash Out pays out a portion of your eligible LFA starting balance. Once issued, yo / Traders who are not eligible for an LFA due to location restrictions will see the option to select a Pro Account in place of a Live Funded A / Yes. Starting December 28, 2026, Traders called up to a Pro Account can choose a Final Payout to Cash Out instead. Both options close your E
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $4,820.27 / $1,563.87 / $1,076.38
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $4,820.27 / $1,563.87 / $1,076.38
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $4,820.27 / $1,563.87 / $1,076.38

## Page changes today: 248 with real text changes (97 navigation-only)

- Topstep (firm) https://www.topstep.com/: +111 / -111 lines
- MyFundedFutures (firm) https://help.myfundedfutures.com/: +1 / -1 lines
- Tradeify (firm) https://tradeify.co/: +0 / -45 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +9 / -8 lines
- FXIFY (firm) https://fxify.com/: +4 / -2 lines
- Legends Trading (firm) https://legendstrading.com/: +4 / -3 lines
- The5ers (firm) https://the5ers.com/: +3 / -2 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +88 / -57 lines
- City Traders Imperium (firm) https://citytradersimperium.com/: +29 / -39 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +44 / -44 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +17 / -5 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +3 / -3 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +21 / -21 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +1 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +50 / -80 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +1 / -0 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +5 / -5 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +1 / -1 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +2 / -2 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: +1 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284233-topstep-payout-policy: +25 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +7 / -7 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +5 / -5 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (3)
- cow: Uvsolver is looking for an external bonding pool for mainnet https://forum.cow.fi/t/uvsolver-is-looking-for-an-external-bonding-pool-for-mainnet/3925
- lido: LEGO Grant Proposal: leafcheck, an offline check of PQ key registrations for CSM and CMv2 operators https://research.lido.fi/t/lego-grant-proposal-leafcheck-an-offline-check-of-pq-key-registrations-for-csm-and-cmv2-operators/12357
- lido: LEGO Grant Proposal: eth-hw-signer, a leanXMSS validator signer on an open microcontroller board https://research.lido.fi/t/lego-grant-proposal-eth-hw-signer-a-leanxmss-validator-signer-on-an-open-microcontroller-board/12354

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1188 transfers, COW price 0.12210286214999999, $1,638,209 to 90 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $48639.63
- N10 wick paper (#389 S2c): 212 fills since 2026-12-01; mean net -2.59%; paper P&L $859; new today 0
- N10b wick paper (#520 S2c): 173 fills since 2026-12-01; mean net -0.80%
- N10c minute check: 385 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 7 trades; mean net 13.55%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 16 fills since 2026-12-01; mean net -1.32%
- N14 hourly cascade paper (#569 S2c): 285 trades since 2026-12-01; mean net -1.12%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 30 days logged; 147 subnets today (block 9833943)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1232 fills since 2026-12-01; mean net -3.01%; by venue {'aster': 720, 'extended': 317, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 26 today, rows 825
- N22 DEX new-pool bids (NF42): pools known 3742, scored today 5, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 14 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
