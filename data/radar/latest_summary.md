# Radar summary 2027-01-01

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9419
- S1 reward pools: 1415
- S3 Merkl live: 793
- S4 governance hits: 60
- pages fetched ok: 2464
- pages total: 2538
- candidates surviving to ranking: 83
- of which all five filter parts verified: 17
- near-miss rows total: 47080

## Near-miss by stage/reason (top)

- first_pass / below threshold: 45384
- quality / DefiLlama outlier flag: 498
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 398
- filter / F4 price exposure, needs hedge: 217
- filter / F5 TVL < $1,000,000: 176
- deep / F1 reward not persistent: 74
- deep / F2 not long-lived: 73
- quality / implausible APR > 1000%: 66
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 19
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 8,253 | 11,813,197 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,806 | 4,995,896 | 13.2 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,807,415 | 13.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,643 | 15,818,564 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,391 | 46,834,340 | 10.4 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 973 | 3,678,276 | 9.7 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 833 | 3,410,449 | 8.9 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,565,049 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 687 | 2,974,508 | 8.4 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 829 | 3,640,180 | 8.3 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 519 | 2,340,090 | 8.1 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 21,325 | 97,294,935 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 21,800 | 99,463,420 | 8.0 | unverified | pass | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xA12CC123ba206d4031 | 2,431 | 11,468,152 | 7.7 | fail | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 412 | 1,968,438 | 7.6 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 1,215 | 5,872,856 | 7.6 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 619 | 3,025,337 | 7.5 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 347 | 1,778,067 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,450 | 132,702,176 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfE6019Ed1A7D | 4,131 | 23,199,090 | 6.5 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 309 | 1,779,043 | 6.3 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 197 | 1,160,245 | 6.2 | pass | pass | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 232 | 1,435,889 | 5.9 | fail | fail | True | True | unverified-onchain |
| pendle-v2 | Xlayer | USDG For LP | Maturity 25FEB2027 reward tokens ['0 | 336 | 2,083,822 | 5.9 | fail | fail | True | True | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 618 | 19,278,581 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.44%/yr over 90 d, TVL $12,917,418, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.12%/yr over 90 d, TVL $3,640,180, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- curve-dex (Ethereum) PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 5.67%/yr over 90 d, TVL $1,080,494, pool 37fb91f9-866e-4fb1-9339-1311c04a8a00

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

## Prop-firm rule/price changes today: 428 pages

- **Topstep** https://www.topstep.com/: $1,350 / $25,000 / $3,000
- **MyFundedFutures** https://myfundedfutures.com/: Limited time promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). Get Signature
- **Alpha Futures** https://alpha-futures.com/: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Legends Trading** https://legendstrading.com/: Top payouts $2,988 · $10K Classic / What are you interested in? $5,000 Classic, $60 fee $10,000 Classic, $110 fee $25,000 Classic, $275 fee $50,000 Classic, $495 fee $100,000 C / Compare accounts Community Review Is it legit? Rules Payouts App review Hyperliquid prop firms Hyperliquid app Copy trading Referral code Ho
- **E8 Markets** https://e8markets.com/: Average First Payout $5,819 / $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 44,020+ traders
- **Audacity Capital** https://audacitycapital.co.uk/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **HyroTrader** https://hyrotrader.com/: Trade a simulated account at live market prices. Pass the test, get funded, and keep up to 90% of what you make in real payouts.
- **daytraders (via saveonpropfirms)** https://saveonpropfirms.com/prop-firms/daytraders/rules: DayTraders Rules (2027): Consistency, News and Overnight
- **iq-capital (via saveonpropfirms)** https://saveonpropfirms.com/prop-firms/iq-capital/rules: IQ Capital Rules (2027): Consistency, News and Overnight
- **purdia-capital (via saveonpropfirms)** https://saveonpropfirms.com/prop-firms/purdia-capital/rules: Purdia Capital Rules (2027): Consistency, News and Overnight
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 17 Reviews 30 Offers 0 Announcements 2 Payouts New Discussions 0 / Goat Funded Futures - Goat Daily - 1-Step 150K $508.00 / Goat Funded Futures - Goat Daily - 1-Step 100K $353.00
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: 30% off all accounts + 15% profit share from Phase 1 & Phase 2 + free account at payout / 30% off all accounts + 15% profit share from Phase 1 & Phase 2 + free account at payout
- **DayTraders** https://daytraders.com/: from $15 / from $50 / from $65
- **Traders Launch** https://traderslaunch.com/: $809.76 / $610.37 / $607.20
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Limited time promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). / 2 Signature 5K 8 payouts / 3 Signature 10K 7 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $843.62
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: STRAIGHT TALK Yes, Rapid uses intraday trailing drawdown. / Intraday trailing drawdown only applies while building your safety buffer. / After building your buffer above the starting balance +$100, the trailing threshold stops moving and becomes static — it stops trailing upwa
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / $613.80
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $3,676.00 / $3,847.33 / $2,200.43
- **Alpha Futures** https://alpha-futures.com/ops-003: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2 / 25K New $160.30 Normally $229 / 50K $230.30 Normally $329
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Blue Guardian** https://www.blueguardian.com/payouts: $2.50 / $10.00 / $2.50
- **FundedNext Futures** https://fundednext.com/cfds: $43.79 $59.99 / $ 15K / $87.59 $119.99
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/help/what-are-the-elite-funded-account-fees: One-time and monthly are alternatives: you pay one or the other, never both. The one-time fee is not charged on top of the $87 monthly fee.  / Fast Track accounts use the monthly plan instead. On a Fast Track account, the first month on the Elite Sim-Funded account is free when you  / Direct To Funded (DTF) accounts have no activation fee. DTF is a one-time purchase that begins as an Elite Sim-Funded account, so there is n
- **Legends Trading** https://legendstrading.com/legend-capital-rules: $10 funded account
- **Legends Trading** https://legendstrading.com/legend-capital-payouts: Yes. Legend's transparency page showed $46,757 paid out in total on December 31, 2026 , and it names the wallet it pays from, so you can loo / These are the 21 payouts of $250 or more that Legend listed for the week to December 31, 2026 . Select an amount to see the transfer on a pu / $ 2,988.46 $10,000 Classic Dec 31
- **Legends Trading** https://legendstrading.com/faq: Is Legend Capital legit? + It's a real program run by Many Labs Inc., which has raised more than $5 million, and it publishes its payouts an / $10 funded account
- **Legends Trading** https://legendstrading.com/terms: $10 funded account
- **Legends Trading** https://legendstrading.com/funded-accounts: in funded accounts now $683K / $10 funded account
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,068 per payout. We provide top-notch support and superb trading conditions. Tr / 13h ago $50,000 Classic Markets +$330 / 13h ago $50,000 Classic Markets +$218
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,819
- **Audacity Capital** https://audacitycapital.co.uk/terms-and-conditions/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/anti-money-laundering/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/prohibited-trading-practices/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/knowledge-center/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/whistleblower-policy/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/fake-review-policy/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **HyroTrader** https://hyrotrader.com/transparency/: $10,345,625 / $2,099,816 / $1,449
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: U�$5��-����hPݮ�7w��N�������V}� I�5 hJ��>6B��̖�MrP�j��5u�L���~%��@�m���l�d[�$��|�Ĳ. +)_ ��|/���z / &���SC8��M{(9�s���xg�3�d4�[�,w�;�L��g��� nve��k/#F�"����#�խzXw�v�n������o�}���"0�]eMt۠��R��o���$1N@�V���K�>����>NÞ�E�;���
- **City Traders Imperium** https://citytradersimperium.com/cti-payout-proof/: Read real City Traders Imperium reviews from Trustpilot and Google. See what traders say about payouts, support and…
- **City Traders Imperium** https://citytradersimperium.com/privacy-policy/: Transaction data: the products you buy or start to buy from us, the coupon you use, your billing address, details of payments, refunds and d / At our checkout, we keep the IP address, device identifier and card details described in section 8 with your order. We also use a bot-detect / Apart from the checkout protections described below, we do not make decisions about you that are based solely on automated processing and th
- **DayTraders** https://daytraders.com/payouts: $3,500 / $2,000 / $500
- **Traders Launch** https://traderslaunch.com/results: $809.76 / $610.37 / $607.20
- **Trade The Pool** https://tradethepool.com/funded-phase/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **Trade The Pool** https://tradethepool.com/copyright-infringement-policy/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **Trade The Pool** https://tradethepool.com/privacy-policy/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **Trade The Pool** https://tradethepool.com/aml-policy/: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **DayTraders** https://daytraders.com/help/articles/17704089-trading-hours-holidays-and-overnight-positions: There's no firm-set liquidation time on Rithmic. Rithmic auto-liquidates only when you hit your drawdown level or Daily Loss Limit, and the 
- **DayTraders** https://daytraders.com/help/articles/17704037-ninjatrader-trade-copier-complete-setup-guide: Automation, AI and Trade Copiers
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $1,355.20 / $1,065.47 / $1,118.22
- **MyFundedFutures** https://myfundedfutures.com: Limited time promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). Get Signature
- **MyFundedFutures** https://myfundedfutures.com/coupons: $0 Activation fee on any MFFU plan / $437.13 / $366.51
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / Limited time promo Get paid up to $100K No daily profit cap on Signature until Jan 7 (ET). / 2 Signature 5K 8 payouts
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firms-with-static-drawdown: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35 · OPS 002 New: Alpha Daily 2
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-dtf-plan-works: One-time fee , with no monthly Elite fee. Your subscription must stay active and renews every 30 days: at $0, or at $45 if the account uses 
- **Legends Trading** https://legendstrading.com/hyperliquid-funded-account: $10 funded account What $10 buys, how much room it gives you, and what a few dollars more gets. / $10 funded account
- **Legends Trading** https://legendstrading.com/crypto-prop-firm-no-evaluation: Looking at the smallest one? The $10 funded account shows how big a trade that $10 of room really allows. / $10 funded account What $10 buys, how much room it gives you, and what a few dollars more gets. / $10 funded account
- **Legends Trading** https://legendstrading.com/legend-capital-review: A young program. It had paid out $46,757 in total by December 31, 2026 , and doesn't guarantee payout times. We cover this in is Legend Capi / Is Legend Capital legit? + Legend Capital is run by Many Labs Inc., the company behind the Legend trading app, and it publishes its prices,  / Does Legend Capital actually pay out? + Yes, though the total is small so far: $46,757 across all traders on December 31, 2026, by Legend's 
- **BrightFunded** https://brightfunded.com/futures: Starting at $91 / Starting at $84 / Starting at $91
- **Audacity Capital** https://audacitycapital.co.uk/de/terms-and-conditions/: Diese Website und alle Dienste werden über unsere einzige Domain unter https://audacity.capital und über unser Dashboard unter https://trade / Die Nutzung dieser Website und die Teilnahme an unseren Programmen unterliegen den lokalen Gesetzen, und unsere Dienste sind in Ländern, in 
- **Audacity Capital** https://audacitycapital.co.uk/ru/terms-and-conditions/: Компания AudaCity International FZCO, зарегистрированная по лицензии DSO-FZCO 38282 по адресу Dubai Silicon Oasis, DDP, здание A1/A2, Дубай,
- **Audacity Capital** https://audacitycapital.co.uk/ar/terms-and-conditions/: شركة Audacity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/de/prohibited-trading-practices/: Diese Website und alle Dienste werden über unsere einzige Domain unter https://audacity.capital und über unser Dashboard unter https://trade / Die Nutzung dieser Website und die Teilnahme an unseren Programmen unterliegen den lokalen Gesetzen, und unsere Dienste sind in Ländern, in 
- **Audacity Capital** https://audacitycapital.co.uk/ru/prohibited-trading-practices/: Компания AudaCity International FZCO, зарегистрированная по лицензии DSO-FZCO 38282 по адресу Dubai Silicon Oasis, DDP, здание A1/A2, Дубай,
- **Audacity Capital** https://audacitycapital.co.uk/ar/prohibited-trading-practices/: شركة Audacity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/de/whistleblower-policy/: Diese Website und alle Dienste werden über unsere einzige Domain unter https://audacity.capital und über unser Dashboard unter https://trade / Die Nutzung dieser Website und die Teilnahme an unseren Programmen unterliegen den lokalen Gesetzen, und unsere Dienste sind in Ländern, in 
- **Audacity Capital** https://audacitycapital.co.uk/ru/whistleblower-policy/: Компания AudaCity International FZCO, зарегистрированная по лицензии DSO-FZCO 38282 по адресу Dubai Silicon Oasis, DDP, здание A1/A2, Дубай,
- **Audacity Capital** https://audacitycapital.co.uk/ar/whistleblower-policy/: شركة Audacity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/de/fake-review-policy/: Diese Website und alle Dienste werden über unsere einzige Domain unter https://audacity.capital und über unser Dashboard unter https://trade / Die Nutzung dieser Website und die Teilnahme an unseren Programmen unterliegen den lokalen Gesetzen, und unsere Dienste sind in Ländern, in 
- **Audacity Capital** https://audacitycapital.co.uk/ru/fake-review-policy/: Компания AudaCity International FZCO, зарегистрированная по лицензии DSO-FZCO 38282 по адресу Dubai Silicon Oasis, DDP, здание A1/A2, Дубай,
- **Audacity Capital** https://audacitycapital.co.uk/ar/fake-review-policy/: شركة Audacity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: Diese Website und alle Dienste werden über unsere einzige Domain unter https://audacity.capital und über unser Dashboard unter https://trade / Die Nutzung dieser Website und die Teilnahme an unseren Programmen unterliegen den lokalen Gesetzen, und unsere Dienste sind in Ländern, in 
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: Компания AudaCity International FZCO, зарегистрированная по лицензии DSO-FZCO 38282 по адресу Dubai Silicon Oasis, DDP, здание A1/A2, Дубай,
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: شركة Audacity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: Use of this website and participation in our programs is subject to local laws, and our services are not available in jurisdictions where su
- **Finotive Futures** https://help.finotivefutures.com/en/articles/36-instant-account-complete-guide: Instant Accounts have no evaluation phase. You can start trading a funded account right after purchase. You only need to complete KYC before / Max Drawdown trails on an intraday basis: the floor follows your highest equity point reached during the trading day, including open unreali / The Consistency Rule on Instant Accounts is 20%, which means no single day's profit can be more than 20% of your profit in the current payou
- **FuturesElite** https://faq.futureselite.com/en/articles/17585620-live-account-rules-and-costs: Trading hours and the 2% price-limit rule
- **Trade The Pool** https://tradethepool.com/privacy-policy: Reveal the new logo within 30 moves and win $10 Hub Credits! / Send my $10 credits
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: Getting Started: From Sign-Up to First Payout
- **Finotive Funding (CFD plan)** https://help.finotivefunding.com/en/articles/918-what-is-daily-drawdown: Daily Drawdown is the maximum permitted loss within a Trading Day. A Trading Day runs from 17:00:00 New York Time to 16:59:59 New York Time 
- **Finotive Funding (CFD plan)** https://help.finotivefunding.com/en/articles/923-how-does-floating-drawdown-work-on-instant-funding: Only one Strike may be issued per trade or instrument event. Continued drawdown on the same open position does not create additional Strikes
- **Finotive Funding (CFD plan)** https://help.finotivefunding.com/en/articles/973-what-is-the-pro-quarterly-profitability-rule: Pro Accounts are subject to Pro-specific consistency and profitability rules from the 31st funded day. / The calculation includes Reward Payments already made and unrealised profit or loss. Breach results in Account Downgrade to the equivalent s
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $1,355.20 / $1,065.47 / $1,118.22
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $1,355.20 / $1,065.47 / $1,118.22
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $1,355.20 / $1,065.47 / $1,118.22

## Page changes today: 349 with real text changes (92 navigation-only)

- Topstep (firm) https://www.topstep.com/: +104 / -102 lines
- MyFundedFutures (firm) https://myfundedfutures.com/: +2 / -2 lines
- Tradeify (firm) https://tradeify.co/: +2 / -2 lines
- TradeDay (firm) https://www.tradeday.com/: +1 / -1 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +1 / -1 lines
- FundedNext (firm) https://fundednext.com/: +1 / -0 lines
- Breakout (firm) https://breakoutprop.com/: +1 / -1 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +1 / -1 lines
- Legends Trading (firm) https://legendstrading.com/: +5 / -6 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +4 / -5 lines
- The5ers (firm) https://the5ers.com/: +2 / -2 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +2 / -4 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +4 / -4 lines
- HyroTrader (firm) https://hyrotrader.com/: +1 / -1 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -6 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +45 / -48 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +2 / -2 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +3 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +5 / -1 lines
- Ethena (docs) https://docs.ethena.fi/: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +6 / -7 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blusky-trading-company (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/blusky-trading-company/rules: +2 / -2 lines
- daytraders (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/daytraders/rules: +2 / -2 lines
- funded-futures-network (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/funded-futures-network/rules: +2 / -2 lines
- iq-capital (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/iq-capital/rules: +2 / -2 lines
- nexgen-protrader-funding (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/nexgen-protrader-funding/rules: +2 / -2 lines
- purdia-capital (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/purdia-capital/rules: +2 / -2 lines
- legends-trading (via saveonpropfirms) (directory_firm) https://saveonpropfirms.com/prop-firms/legends-trading/rules: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +10 / -24 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +4 / -4 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 4

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $250,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- lido: LEGO Grant Proposal: Web3Signer https://research.lido.fi/t/lego-grant-proposal-web3signer/12366

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1246 transfers, COW price 0.14175483, $528,884 to 91 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $49495.9
- N10 wick paper (#389 S2c): 215 fills since 2026-12-01; mean net -2.45%; paper P&L $957; new today 2
- N10b wick paper (#520 S2c): 173 fills since 2026-12-01; mean net -0.80%
- N10c minute check: 388 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 8 trades; mean net 12.39%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 18 fills since 2026-12-01; mean net -1.24%
- N14 hourly cascade paper (#569 S2c): 294 trades since 2026-12-01; mean net -1.10%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 32 days logged; 147 subnets today (block 9848412)
- N17 new-listing hourly bids (#682/#683): 1 fills since 2026-12-01; #682 mean -4.09%
- N18 #529 other venues (NF35): 1271 fills since 2026-12-01; mean net -2.96%; by venue {'aster': 746, 'extended': 329, 'backpack': 82, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 81 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 24 today, rows 874
- N22 DEX new-pool bids (NF42): pools known 3963, scored today 22, fills today 2
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 15 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 16 signals since 2026-12-01; new today 2

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
