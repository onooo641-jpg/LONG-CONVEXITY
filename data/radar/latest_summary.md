# Radar summary 2027-01-02

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9423
- S1 reward pools: 1395
- S3 Merkl live: 798
- S4 governance hits: 57
- pages fetched ok: 2464
- pages total: 2538
- candidates surviving to ranking: 81
- of which all five filter parts verified: 18
- near-miss rows total: 47842

## Near-miss by stage/reason (top)

- first_pass / below threshold: 46142
- quality / DefiLlama outlier flag: 498
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 398
- filter / F4 price exposure, needs hedge: 217
- filter / F5 TVL < $1,000,000: 176
- deep / F1 reward not persistent: 74
- deep / F2 not long-lived: 73
- quality / implausible APR > 1000%: 66
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 19
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-14): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 8,277 | 11,846,945 | 25.5 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 644 | 1,809,066 | 13.0 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,661 | 5,158,512 | 11.8 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 923 | 3,129,840 | 10.8 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,807 | 16,461,870 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,550 | 47,520,949 | 10.4 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 881 | 3,402,841 | 9.5 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,564,006 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 856 | 3,744,942 | 8.3 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 424 | 1,907,152 | 8.1 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 21,808 | 99,497,731 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 21,332 | 97,328,487 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 651 | 2,976,458 | 8.0 | pass | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 388 | 1,907,827 | 7.4 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 589 | 3,026,230 | 7.1 | pass | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,396 | 132,424,017 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 329 | 1,844,583 | 6.5 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfE6019Ed1A7D | 4,337 | 24,353,292 | 6.5 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 1,041 | 5,848,742 | 6.5 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xA12CC123ba206d4031 | 2,082 | 11,737,679 | 6.5 | fail | fail | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 13,526 | 79,353,565 | 6.2 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 186 | 1,154,138 | 5.9 | pass | pass | True | True | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 630 | 19,486,088 | 5.9 | unverified | unverified | True | False | unverified-onchain |
| gami-labs | Stellar | EARNUSDC Gami earnUSDC reward tokens ['CCW67TSZV3S | 6,087 | 38,110,448 | 5.8 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 294 | 1,846,484 | 5.8 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.45%/yr over 90 d, TVL $12,926,707, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.10%/yr over 90 d, TVL $3,744,942, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- superform (Ethereum) SUPERUSDC SuperVault reward tokens ['0x2c71f70e2ec720ae061ae: 7.94%/yr over 90 d, TVL $1,571,211, pool fbd2a90a-f18f-412f-9f75-cc75432efd3f

## Governance proposals mentioning incentives (last 45d, newest 25)

- snapshot.dcl.eth: [active] Add the location -140,97 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xdf93f34ed9737433ba59df2b943eb66c5cca5313c4f5b0bd93b5f30e89d53428
- sdfxn.eth: [active] Gauge vote FXN - 7/1/2027 - 20/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0xe55d2b504ce8eef76ec3e35dc72d22a5d1947b062617e60451d7aa87c1513361
- sd-yieldbasis.eth: [active] Gauge vote YB - 7/1/2027 - 20/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x97dbd6ab78c8548447a176f3a4f2a8403220811e3e19a866588a3d314ebd2e7e
- sdfxs.eth: [active] Gauge vote FXS - 7/1/2027 - 20/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0x763a7aac95889ef81a938cf0af6106bfc95ab8e172e6bc723ef5fbb7f563f225
- sdcrv.eth: [active] Gauge vote CRV - 7/1/2027 - 20/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x45193742cab6ff02511ed849d6c73dfa408f1514bdfeb614fbc27e64daa3acdc
- snapshot.dcl.eth: [active] Add the location -38,-108 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x58840ec0393fc065425bacd0e7237310bcfd32ad0b4e73dff564352fbf830852
- concentratordao.eth: [active] [sdCRV] Disable boosting on deprecated legacy child gauge factories on Optimism, Arbitrum, Base, and  https://snapshot.org/#/concentratordao.eth/proposal/0x9ec35ce8b8347b572bec2b6d9f970403d5b87fc469fb62e65145b2ed81a110c5
- sdcrv-gov.eth: [active] Disable boosting on deprecated legacy child gauge factories on Optimism, Arbitrum, Base, and Fraxtal https://snapshot.org/#/sdcrv-gov.eth/proposal/0x6e2ab56c19679c77065a3fd7e624396290c5e6da75f87964c6b447f026ca72b9
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 52) https://snapshot.org/#/beets-gauges.eth/proposal/0xdeb93d49b558cad29e78691907a311ecf8a6a0918228d59c576e62cc884fcc4b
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

## Prop-firm rule/price changes today: 226 pages

- **Funded Futures Family** https://www.fundedfuturesfamily.com/: One December discount on both plans. / $107.40 / $123.40
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 44,033+ traders
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 17 Reviews 30 Offers 1 Announcements 2 Payouts New Discussions 0 / Goat Funded Futures - Goat Daily - 1-Step 150K $228.60 / $508.00
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Overview Challenges 8 Reviews 11 Offers 0 Payouts New Discussions 0 / Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 3.3 from 11 rev
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Overview Challenges 24 Reviews 89 Offers 0 Announcements 4 Payouts New Discussions 0 / AquaFunded Futures - Instant - Instant 150K $1,041.00 / AquaFunded Futures - Instant - Instant 25K $284.00
- **Traders Launch** https://traderslaunch.com/: $2,454.88 / $2,153.27 / $2,051.32
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $420.00 / $835.20 / $796.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $664.09 / $1,765.14
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $1,767.20 / $4,615.36
- **TradeDay** https://www.tradeday.com/faq: Yes. TradeDay has operated since 2020, is rated 4.5 on Trustpilot, and has paid out more than $18M to funded traders.
- **TradeDay** https://www.tradeday.com/rules-and-fees: Traders rate TradeDay 4.5 on Trustpilot, and TradeDay has paid out more than $18M to funded traders. Common questions are answered on the Tr
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,918.76 / $218.25 / $121.25
- **Earn2Trade** https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: How Funded Trading Accounts Work (2027 Rules & Payouts) / TL;DR: A funded futures trading account lets you pass a rules-based evaluation and withdraw a share of profits without risking personal brok / How it works at Earn2Trade®: Stages, rules and payouts Approved trading times
- **FundedNext Futures** https://fundednext.com/cfds: or get $1,000 extra
- **FundedNext Futures** https://fundednext.com/terms-of-service: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,067 per payout. We provide top-notch support and superb trading conditions. Tr / 9h ago $50,000 Perpetual +$1,692 / 9h ago $50,000 Perpetual +$637
- **HyroTrader** https://hyrotrader.com/transparency/: $10,359,033 / $2,108,913 / $1,447
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: P��>�8�H�^#u��v|��$0>�E�ă�BxRF��o�[7�$-�־#`en��1%���w�bZ=�1=g"y����;�]yo��
- **Crypto Fund Trader** https://cryptofundtrader.com/privacy-policy/: ���$3r��U[u��!��f�lx��eS>TFHR���_�0����Җ;�$
- **City Traders Imperium** https://citytradersimperium.com/balance-based-drawdown-explained/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/what-is-a-funded-trader-program-all-you-need-to-know/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **Traders Launch** https://traderslaunch.com/results: $2,454.88 / $2,153.27 / $2,051.32
- **Trade The Pool** https://tradethepool.com/copy-trading/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **Trade The Pool** https://tradethepool.com/cookie-policy/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: S2F Payouts
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,163.20 / $191.90 / $480.00
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **TradeDay** https://www.tradeday.com/pt/faq: Sim. A TradeDay opera desde 2020, possui nota 4,5 no Trustpilot e já pagou mais de US$ 18 milhões a traders financiados.
- **TradeDay** https://www.tradeday.com/pt/rules-and-fees: Os traders avaliam a TradeDay com nota 4,5 no Trustpilot, e a TradeDay já pagou mais de US$ 18 milhões a traders financiados. As perguntas f
- **Earn2Trade** https://www.earn2trade.com/blog/trailing-drawdown-explained/: Trailing Drawdown Explained: Prop Firm Rules (2027) / TL;DR: A trailing drawdown caps how much a funded or evaluation account can lose as equity grows: EOD drawdown updates only at market close, / The drawdown is among the most important rules determining whether one can keep trading or their attempt ends. In fact, Earn2Trade ® interna
- **FundedNext** https://help.fundednext.com/en/articles/8020351-what-are-the-restricted-prohibited-trading-strategies: Professional traders typically risk no more than 1% at a given time and maintain margin usage within 20%-30%, ensuring sustainable and consi / The Quick Strike Method is an ultra-fast trading strategy where traders exploit the financial market by capitalizing on brief market movemen / While the allure of quick profits is enticing, the Quick Strike Method can exacerbate market volatility and contribute to artificial price m
- **City Traders Imperium** https://citytradersimperium.com/ea-trading-rules/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/what-is-drawdown-in-prop-trading/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/optimizing-payouts-scaling/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/how-to-pass-a-funded-account-challenge/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/trading-the-2026-midterm-elections/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/vip-program-payout/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/category/prop-trading/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and rules. Funding traders s
- **City Traders Imperium** https://citytradersimperium.com/funded-trader-tax/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/funded-account-payouts/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15030237-friends-program: Right now, you receive a $5 credit once your identity verification is approved. / Your friend's first order must be $50 or more after any discount. You receive the $50 credit once they start trading on the account. / On your friend's later orders, you earn 5% of the price they pay as credit.
- **Finotive Futures** https://help.finotivefutures.com/en/articles/21-what-is-daily-drawdown: Daily Drawdown is the maximum amount your account can lose in a single Trading Day. A Trading Day runs from 5:00 PM CT to 3:55 PM CT the nex / If your equity reaches or falls below the Daily Drawdown level at any time, all open positions are closed automatically and trading is pause
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts

## Page changes today: 196 with real text changes (40 navigation-only)

- TradeDay (firm) https://www.tradeday.com/: +4 / -4 lines
- Phidias (firm) https://phidiaspropfirm.com/: +1 / -0 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +22 / -23 lines
- FundedNext (firm) https://fundednext.com/: +1 / -1 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +15 / -15 lines
- HyroTrader (firm) https://hyrotrader.com/: +2 / -1 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +6 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +33 / -55 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -3 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Hyperliquid (docs) https://hyperliquid.gitbook.io/hyperliquid-docs: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +24 / -10 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +6 / -6 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +4 / -4 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +5 / -5 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +13 / -31 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +1 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +42 / -36 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +5 / -5 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +5 / -5 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +1 / -0 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717214-can-i-do-copy-trading: +1 / -0 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8772868-what-strategies-are-not-allowed: +1 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +17 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +14 / -14 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +8 / -8 lines
- TradeDay (firm_sub) https://www.tradeday.com/faq: +3 / -3 lines
- TradeDay (firm_sub) https://www.tradeday.com/rules-and-fees: +3 / -3 lines
- TradeDay (firm_sub) https://www.tradeday.com/terms-and-conditions: +2 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Extreme funding (2)
- WLD: funding -112%/yr, open interest $24,987,958 https://app.hyperliquid.xyz/trade/WLD
- ADA: funding -109%/yr, open interest $17,059,454 https://app.hyperliquid.xyz/trade/ADA

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- compound: [RFC] Grant Executor Role on the TMC Timelock to zeroShadow https://www.comp.xyz/t/rfc-grant-executor-role-on-the-tmc-timelock-to-zeroshadow/8389

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1246 transfers, COW price 0.12805382125, $477,766 to 91 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47027.18
- N10 wick paper (#389 S2c): 215 fills since 2026-12-01; mean net -2.45%; paper P&L $957; new today 0
- N10b wick paper (#520 S2c): 173 fills since 2026-12-01; mean net -0.80%
- N10c minute check: 388 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 8 trades; mean net 12.39%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 18 fills since 2026-12-01; mean net -1.24%
- N14 hourly cascade paper (#569 S2c): 296 trades since 2026-12-01; mean net -1.10%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 33 days logged; 148 subnets today (block 9855424)
- N17 new-listing hourly bids (#682/#683): 2 fills since 2026-12-01; #682 mean -4.85%
- N18 #529 other venues (NF35): 1280 fills since 2026-12-01; mean net -2.85%; by venue {'aster': 752, 'extended': 331, 'backpack': 82, 'pacifica': 71, 'dydx': 44}
- N19 #529 on Luno MY (D5): 81 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 899
- N22 DEX new-pool bids (NF42): pools known 4123, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 15 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 16 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
