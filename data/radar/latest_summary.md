# Radar summary 2026-12-31

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9412
- S1 reward pools: 1401
- S3 Merkl live: 766
- S4 governance hits: 61
- pages fetched ok: 2389
- pages total: 2463
- candidates surviving to ranking: 82
- of which all five filter parts verified: 18
- near-miss rows total: 46301

## Near-miss by stage/reason (top)

- first_pass / below threshold: 44621
- quality / DefiLlama outlier flag: 496
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 397
- filter / F4 price exposure, needs hedge: 216
- filter / F5 TVL < $1,000,000: 175
- deep / F1 reward not persistent: 72
- deep / F2 not long-lived: 71
- quality / implausible APR > 1000%: 65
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
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 8,303 | 11,884,876 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,993 | 4,541,699 | 16.0 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 647 | 1,816,778 | 13.0 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 1,030 | 3,235,263 | 11.6 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfE6019Ed1A7D | 5,705 | 21,707,834 | 9.6 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 1,321 | 5,044,041 | 9.6 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 881 | 3,406,898 | 9.4 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 634 | 2,498,752 | 9.3 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 727 | 2,975,095 | 8.9 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,562,411 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 822 | 3,608,083 | 8.3 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 21,318 | 97,264,815 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 21,741 | 99,194,548 | 8.0 | unverified | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 656 | 3,020,646 | 7.9 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xA12CC123ba206d4031 | 2,641 | 12,182,443 | 7.9 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 368 | 1,700,245 | 7.9 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 232 | 1,136,648 | 7.4 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 410 | 2,077,863 | 7.2 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 328 | 1,701,567 | 7.0 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,377 | 132,325,262 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xA0b86991c6218b36c1d | 1,424 | 8,424,965 | 6.2 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xD533a949740bb33 | 868 | 5,219,863 | 6.1 | pass | pass | True | False | unverified-onchain |
| pendle-v2 | Xlayer | USDG For LP | Maturity 25FEB2027 reward tokens ['0 | 342 | 2,083,829 | 6.0 | fail | fail | True | True | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,218 | 13,520,637 | 6.0 | pass | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 231 | 1,424,970 | 5.9 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.47%/yr over 90 d, TVL $12,892,834, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.13%/yr over 90 d, TVL $3,608,083, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- superform (Ethereum) SUPERUSDC SuperVault reward tokens ['0x2c71f70e2ec720ae061ae: 7.94%/yr over 90 d, TVL $1,570,453, pool fbd2a90a-f18f-412f-9f75-cc75432efd3f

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

## Prop-firm rule/price changes today: 309 pages

- **Topstep** https://www.topstep.com/: $3,000 / $10,000 / $3,000
- **MyFundedFutures** https://myfundedfutures.com/: Christmas promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). Get Signature / Profit cap removed Get paid up to $100K · until Jan 7 / Profit cap removed Get paid up to $100K · until Jan 7
- **Tradeify** https://tradeify.co/: 5-payout challenge / $50,000 / $10K
- **TradeDay** https://www.tradeday.com/: $18M+ / Over $18 million in Verified Payouts / We publish verified payouts on our site and across social media, and we've processed over $18 million to funded traders since launch. Every 
- **Top One Futures** https://www.toponefutures.com/: $39 / Drawdown: Static / Profit Target: 3%
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $17.90 / $17.90 / Prices include code FFONE. The % off is on the TruTik price; WealthCharts is $16 more per account and Tradovate is $32 more. Velocity and S2
- **FXIFY** https://fxify.com/: Cheapest Prop Firms in 2027: Entry Prices Compared
- **Elite Trader Funding** https://elitetraderfunding.com/: Average payout $1,801
- **Goat Funded Trader** https://goatfundedtrader.com/: $28 / $48 / $107
- **E8 Markets** https://e8markets.com/: 5% OFF $5K $48 $46 5% OFF $10K $88 $84 5% OFF $25K $188 $179 5% OFF $50K $288 $274 5% OFF $100K Recommended $488 $464 5% OFF $200K $798 $759 / $488 $464 / Save $24 with code E8
- **Audacity Capital** https://audacitycapital.co.uk/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **finotive-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/finotive-futures: Overview Challenges 11 Reviews 2 Offers 2 Payouts New Discussions 0
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: FuturesElite - Nitro - 1-Step - 25K $171.00 / FuturesElite - Nitro - 1-Step - 150K $410.00 / FuturesElite - Nitro - 1-Step - 100K $300.00
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures - Goat Daily - 1-Step 150K $228.60 / $508.00 / Goat Funded Futures - Goat Daily - 1-Step 100K $158.85
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Overview Challenges 8 Reviews 10 Offers 0 Payouts New Discussions 0 / Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 3.1 from 10 rev
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **Traders Launch** https://traderslaunch.com/: $3,845.79 / $3,614.03 / $2,942.40
- **Trade The Pool** https://tradethepool.com/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime Legal / Christmas promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). / 1 Signature 10K 9 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,561.82
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $925.92 / $1,485.60 / $4,848.99
- **TradeDay** https://www.tradeday.com/rules-and-fees: Each evaluation is a one-time fee. There is no monthly subscription, and no activation fee when you pass. CoPilot, an optional trading tool  / Maximum payout per cycle No maximum payout 50% of account balance, up to $750 on $25k, $1,500 on $50k, $1,875 on $100k and $2,250 on $150k / The 90/10 split starts in Funded Live. Quick Pay: each Funded Sim account is reviewed when its gross profit (profit plus payouts taken) reac
- **Blue Guardian** https://www.blueguardian.com/payouts: $441.74 / $437.37 / $469.67
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **FXIFY** https://fxify.com/blog/what-is-a-funded-trading-account/: Cheapest Prop Firms in 2027: Entry Prices Compared December 31, 2026
- **FXIFY** https://fxify.com/blog/funded-trader-day-trading-memes/: Cheapest Prop Firms in 2027: Entry Prices Compared December 31, 2026
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,075 per payout. We provide top-notch support and superb trading conditions. Tr / 13h ago $25,000 Classic Markets +$693 / 13h ago $50,000 Perpetual +$843
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: 5% OFF $5K $48 $46 5% OFF $10K $88 $84 5% OFF $25K $188 $179 5% OFF $50K $288 $274 5% OFF $100K Recommended $488 $464 5% OFF $200K $798 $759 / $488 $464 / Save $24 with code E8
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **HyroTrader** https://hyrotrader.com/transparency/: $10,322,724 / $2,088,960 / $1,453
- **Crypto Fund Trader** https://cryptofundtrader.com/faq: Traders who meet the program requirements may qualify for a simulated funded account with up to $300,000 in / size has its own price, rules, and evaluation requirements.
- **City Traders Imperium** https://citytradersimperium.com/cti-payout-proof/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how long it takes, how we compare  / When you keep getting payouts, you can move up to Bronze and Silver in our VIP program . You get paid more often, and your profit share goes / Vil: $8,400 Payout In 2023
- **City Traders Imperium** https://citytradersimperium.com/balance-based-drawdown-explained/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how…
- **DayTraders** https://daytraders.com/payouts: $600 / $650 / $1,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,471,822 / Dec 26 $5,471,822 paid to date / Requested $2,000
- **Traders Launch** https://traderslaunch.com/results: $3,614.03 / $926.59 / $800
- **Traders Launch** https://traderslaunch.com/futures/rules: Payout Eligibility Premium: SimFunded account above +1%. Static: all SimFunded profit. / Premium futures: you can request a payout once your SimFunded account is above +1% profit / End-of-Day Drawdown Explained When the level moves, with a worked example
- **Traders Launch** https://traderslaunch.com/crypto/rules: Profit in one day cannot go above 25% of the profit target / Each account is a one-step evaluation with a one-time fee. A sale can lower the list price; checkout shows the price you pay before you buy. / List Price $20
- **Traders Launch** https://traderslaunch.com/payout-rules: You can request one payout every 24 hours, counted from your last accepted request. The limit is per trader, across all your accounts. Premi / Premium futures: you can request a payout once your SimFunded account is above +1% profit / Static futures: all profit on your SimFunded account is eligible, with a $200 minimum per request, measured before your split
- **Traders Launch** https://traderslaunch.com/faq: No minimum on futures plans: you pass when you reach the target while staying above your drawdown floor. The session profit limit still sets / On Premium futures, you can request a payout once your SimFunded account is above +1% profit from its starting balance. On Static, all SimFu
- **Traders Launch** https://traderslaunch.com/pricing: Choose a 60 % profit split from $99 or an 80% profit split from $159 . These are list prices. Checkout shows the price you pay. / On Premium futures, you can request a payout once your SimFunded account is above +1% profit from its starting balance. On Static, all SimFu
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $2,006.87 / $3,484.56 / $4,001.25
- **Topstep** https://help.topstep.com/en/articles/14434175-topstepx: Reset Layout restores the selected layout's original setup (for example, resetting while in TopstepX Lite restores the default TopstepX Lite
- **MyFundedFutures** https://myfundedfutures.com: Christmas promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). Get Signature / Profit cap removed Get paid up to $100K · until Jan 7 / Profit cap removed Get paid up to $100K · until Jan 7
- **MyFundedFutures** https://myfundedfutures.com/coupons: Most payouts approved in just 11 seconds / Get paid up to $100K / No daily profit cap on Signature $5K, $10K and $20K accounts until Jan 7.
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Tradeify** https://tradeify.co: 5-payout challenge / $50,000 / $10K
- **TradeDay** https://www.tradeday.com/pt/rules-and-fees: Cada avaliação é uma taxa única. Não há assinatura mensal nem taxa de ativação ao ser aprovado. O CoPilot, uma ferramenta de negociação opci / Pagamento máximo por ciclo Sem pagamento máximo 50% do saldo da conta, até US$ 750 para US$ 25 mil, US$ 1.500 para US$ 50 mil, US$ 1.875 par / A divisão de 90/10 começa na conta Funded Live. Quick Pay: cada conta Funded Sim é revisada quando seu lucro bruto (lucro mais pagamentos re
- **Alpha Futures** https://help.alpha-futures.com/en/articles/18783028-alpha-daily-account-overview: $2,000 / $1,000 / $229, one time
- **FTMO** https://ftmo.com/en/futures/faq/how-do-i-withdraw-my-payout-from-a-live-funded-account/: Available payout methods are: Wise , Revolut bank wire , instant withdrawal via Visa Direct and Mastercard Send , and withdrawal via cryptoc / Clients residing in the United States can receive payouts only via bank wire or cryptocurrencies . / FTMO does not charge any additional commissions for payouts. However, the payment provider, bank, or cryptocurrency network may charge a tra
- **FTMO** https://ftmo.com/en/futures/faq/how-do-i-withdraw-my-payout-from-a-sim-funded-account/: Available payout methods are: Wise , Revolut bank wire , instant withdrawal via Visa Direct and Mastercard Send , and withdrawal via cryptoc / Clients residing in the United States can receive payouts only via bank wire or cryptocurrencies . / FTMO does not charge any additional commissions for payouts. However, the payment provider, bank, or cryptocurrency network may charge a tra
- **FXIFY** https://fxify.com/blog/why-most-traders-never-get-a-payout/: Cheapest Prop Firms in 2027: Entry Prices Compared December 31, 2026
- **FXIFY** https://fxify.com/blog/conviction-without-overtrading-funded-trading/: Cheapest Prop Firms in 2027: Entry Prices Compared December 31, 2026
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17507316-brightplus-vs-brightcore-which-plan-is-right-for-me: The 3 Day Payout Cycle addon is no longer sold for new purchases. Accounts that already have it keep it, also on a reset. For a new purchase
- **Audacity Capital** https://audacitycapital.co.uk/de/terms-and-conditions/: 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges
- **Audacity Capital** https://audacitycapital.co.uk/de/prohibited-trading-practices/: 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges
- **Audacity Capital** https://audacitycapital.co.uk/de/whistleblower-policy/: 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges
- **Audacity Capital** https://audacitycapital.co.uk/de/fake-review-policy/: 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges / Kode: NEWYEAR 🌟 Neujahrsangebot — 20 % RABATT auf alle Challenges
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $5K アカウント 20 % OFF / $39 （通常$49） / $10K アカウント 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **City Traders Imperium** https://citytradersimperium.com/ea-trading-rules/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how…
- **City Traders Imperium** https://citytradersimperium.com/how-to-pass-a-funded-account-challenge/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how…
- **City Traders Imperium** https://citytradersimperium.com/trading-the-2026-midterm-elections/: Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how…
- **City Traders Imperium** https://citytradersimperium.com/vip-program-payout/: Instant Funding starts with a 50% profit split . It grows to 70% when your account is fully funded, and to 80% at the next level. The VIP pr / Standard : up to 80% profit split / Standard Instant Funding accounts are paid twice a month (mid-month and end of month), with the first payout available after you reach 10% p
- **City Traders Imperium** https://citytradersimperium.com/category/prop-trading/: March 24, 2026 · 5 Min Read CTI Payout Proof: Real Trader Success Stories & Timeline / Any prop firm can promise a payout. What counts is that the money arrives. Here you can see how CTI pays, how long it…
- **Traders Launch** https://traderslaunch.com/crypto: No minimum on futures plans: you pass when you reach the target while staying above your drawdown floor. The session profit limit still sets / On Premium futures, you can request a payout once your SimFunded account is above +1% profit from its starting balance. On Static, all SimFu
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $2,006.87 / $3,484.56 / $4,001.25
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $2,006.87 / $3,484.56 / $4,001.25
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $2,006.87 / $3,484.56 / $4,001.25

## Page changes today: 214 with real text changes (102 navigation-only)

- Topstep (firm) https://www.topstep.com/: +100 / -100 lines
- MyFundedFutures (firm) https://myfundedfutures.com/: +21 / -21 lines
- Tradeify (firm) https://tradeify.co/: +46 / -1 lines
- TradeDay (firm) https://www.tradeday.com/: +7 / -7 lines
- Top One Futures (firm) https://www.toponefutures.com/: +24 / -2 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +15 / -14 lines
- FXIFY (firm) https://fxify.com/: +7 / -7 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +1 / -1 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +26 / -27 lines
- The5ers (firm) https://the5ers.com/: +6 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +51 / -50 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +29 / -25 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +5 / -3 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +46 / -44 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +14 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +6 / -6 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +4 / -4 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +17 / -17 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +6 / -6 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +81 / -63 lines
- Trade The Pool (firm) https://tradethepool.com/: +3 / -0 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +6 / -6 lines
- 1inch Fusion resolvers (bot_docs) https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work: +1 / -0 lines
- Aster docs (mm_program) https://docs.asterdex.com/: +2 / -0 lines
- The Trading Pit (firm) https://support.thetradingpit.com/en/articles/836071-futures-prime-rules: +1 / -0 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +1 / -1 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +1 / -1 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717214-can-i-do-copy-trading: +1 / -1 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8772868-what-strategies-are-not-allowed: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +40 / -23 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +17 / -17 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +7 / -7 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 7

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- celo: Celo Core Co. Season 3 Retrospective https://forum.celo.org/t/celo-core-co-season-3-retrospective/14560

### Perp-venue volume surges (2)
- GMX Perpetuals V2 (Arbitrum): 24h volume $85,581,681, 2.8x the level 7+ days ago 
- Strike Finance: 24h volume $26,918,275, 5.8x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (2)
- 1inch Fusion resolvers: changed: November 30, 2026 https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Aster docs: changed:  https://docs.asterdex.com/

### New Korean KRW listings (#395 forward log) (1)
- upbit: new KRW listing USDGO (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1323 transfers, COW price 0.1431822336, $1,894,994 to 92 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $50867.9
- N10 wick paper (#389 S2c): 213 fills since 2026-12-01; mean net -2.56%; paper P&L $916; new today 1
- N10b wick paper (#520 S2c): 173 fills since 2026-12-01; mean net -0.80%
- N10c minute check: 386 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 8 trades; mean net 12.39%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 17 fills since 2026-12-01; mean net -1.42%
- N14 hourly cascade paper (#569 S2c): 286 trades since 2026-12-01; mean net -1.11%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 31 days logged; 147 subnets today (block 9841105)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1252 fills since 2026-12-01; mean net -3.00%; by venue {'aster': 733, 'extended': 324, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 81 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 850
- N22 DEX new-pool bids (NF42): pools known 3863, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 15 logged since start, 2 on Hyperliquid; new today 1
- N12b Upbit frenzy signals (#551): 14 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
