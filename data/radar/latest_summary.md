# Radar summary 2026-12-22

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9322
- S1 reward pools: 1452
- S3 Merkl live: 789
- S4 governance hits: 63
- pages fetched ok: 2322
- pages total: 2395
- candidates surviving to ranking: 83
- of which all five filter parts verified: 20
- near-miss rows total: 39727

## Near-miss by stage/reason (top)

- first_pass / below threshold: 38143
- quality / DefiLlama outlier flag: 478
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 378
- filter / F4 price exposure, needs hedge: 210
- filter / F5 TVL < $1,000,000: 166
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 68
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-17): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 6,754 | 9,667,281 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,713 | 4,349,783 | 14.4 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 639 | 1,813,769 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,836 | 16,461,559 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,049 | 45,537,122 | 10.5 | pass | pass | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 301 | 1,244,652 | 8.8 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 815 | 3,422,919 | 8.7 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 265 | 1,121,832 | 8.6 | pass | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 433 | 1,839,193 | 8.6 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,536,559 | 8.6 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 690 | 3,005,225 | 8.4 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 796 | 3,559,681 | 8.2 | pass | unverified | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 22,997 | 104,924,246 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 18,359 | 83,762,249 | 8.0 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 622 | 2,853,083 | 8.0 | pass | pass | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 228 | 1,054,749 | 7.9 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 533 | 2,634,918 | 7.4 | fail | fail | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 280 | 1,425,088 | 7.2 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,593 | 128,235,324 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 210 | 1,102,535 | 7.0 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 549 | 3,025,825 | 6.6 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 474 | 2,635,610 | 6.6 | fail | fail | True | True | unverified-onchain |
| usual-usd0 | Ethereum | BUSD0 nan reward tokens ['0xC4441c2BE5d8fA8126822B | 84,280 | 468,817,596 | 6.6 | pass | pass | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 380 | 2,219,499 | 6.3 | unverified | pass | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 12.41%/yr over 90 d, TVL $1,054,749, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.46%/yr over 90 d, TVL $8,599,887, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.11%/yr over 90 d, TVL $2,853,083, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- comp-vote.eth: [closed] The Release of the First Growth and Incentives Tranche https://snapshot.org/#/comp-vote.eth/proposal/0xbd4b3fa7b0a8dc2428976ed3ce9a3d7450d50f02ca2a67fb89408a50c05f7639
- sdfxn.eth: [active] Gauge vote FXN - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxn.eth/proposal/0x27279a388042af7643402e24138c4770eabc37bea0b30153453a8650ad796ce3
- sd-yieldbasis.eth: [active] Gauge vote YB - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x3bdd1eaf3f8ac240abb4f5b74518a518708a724d76f76d63856d891ac27668aa
- sdfxs.eth: [active] Gauge vote FXS - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdfxs.eth/proposal/0xafb1d39a52449812562625565705560a69948403c7e3277d97a5aa487fe72d14
- sdcrv.eth: [active] Gauge vote CRV - 24/12/2026 - 6/1/2027 https://snapshot.org/#/sdcrv.eth/proposal/0x1493d7c7b7b5c2343aa31880beb7e170327adf16dddc8ff99a2c1181c7f7be47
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

## Prop-firm rule/price changes today: 313 pages

- **Topstep** https://www.topstep.com/: $2,500 / $5,000 / $1,350
- **Tradeify** https://tradeify.co/: Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account?
- **Blue Guardian** https://www.blueguardian.com/: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K / Saving $290.73 Max $937.61
- **Top One Futures** https://www.toponefutures.com/: 🎁 Gift 6: Unlimited FREE Resets on Elite Access for the Rest of the Year. Ends Tue @ Midnight w. code: / 🎁 Gift 6: Unlimited FREE Resets on Elite Access for the Rest of the Year. Ends Tue @ Midnight w. code: / 🎁 Gift 6: Unlimited FREE Resets on Elite Access for the Rest of the Year. Ends Tue @ Midnight w. code:
- **Elite Trader Funding** https://elitetraderfunding.com/: Up to $1,250 / $87 monthly, or first month $47 with 3D / $87 monthly, or first month $47 with 3D
- **Legends Trading** https://legendstrading.com/: Get Funded up to $200K | Legend Capital Funded Accounts / Legend Capital funded account $50,000 / Target 10%
- **The5ers** https://the5ers.com/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **E8 Markets** https://e8markets.com/: Over $83M paid out to traders who trained impulse into discipline / $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,677+ traders
- **BrightFunded** https://brightfunded.com/: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **HyroTrader** https://hyrotrader.com/: Interview with Trader Patrick Total profit $ 41,502 / Interview with Trader Kirill Total profit $ 35,645 / Interview with Trader Klaudia Total profit $ 34,209
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Evaluation: 50% consistency Score | Sim Funded: None / Market manipulation and deception: No fraudulent conduct, price manipulation, spoofing, or anything designed to distort the market or create / Holding time, 1 minute rule (all plans): at each payout request, at least 70% of closed trades and at least 70% of net profit in the cycle m
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: AquaFunded Futures - Instant - Instant 150K $728.65 / AquaFunded Futures - Instant - Instant 25K $198.90 / AquaFunded Futures - Instant - Instant 100K $498.55
- **Goat Funded Futures** https://goatfundedfutures.com/: $122 / $122
- **Traders Launch** https://traderslaunch.com/: $1,206.37 / $585 / $330
- **The5ers Futures** https://the5ers.com/futures/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $652.80 / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $775.80 / $1,996.20 / $1,799.10
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $775.80 / $1,996.20 / $1,799.10
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $6,161.49 / $3,330.40 / $2,661.60
- **Alpha Futures** https://alpha-futures.com/ops-003: Static drawdown in both Evaluation and Qualified, no trailing at all. In Alpha OPS for a limited time only. All places are taken.
- **Blue Guardian** https://www.blueguardian.com/faq: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/payouts: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K / $218.25 / $100.88
- **Blue Guardian** https://www.blueguardian.com/terms-and-conditions: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/privacy-policy: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/refund-policy: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **FundedNext Futures** https://fundednext.com/cfds: $59.99 / $119.99 / $199.99
- **FundedNext Futures** https://fundednext.com/terms-of-service: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FTMO** https://ftmo.com/en/futures/trading-objectives-and-rules/: Upon successfully completing the Evaluation, you will receive access to a Sim-Funded Account. The Sim-Funded Account size mirrors the size o / On a Sim-Funded Account, the Consistency Rule decides when you can request a payout. Your single most profitable trading day (the Best Day ) / P&L per Day (since your last payout):
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/elite: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/active-trade-days: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/privacy-policy: This Privacy Policy outlines what types of information are collected from our account holders, users, and visitors (“you”, “your”, or “User”
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Legends Trading** https://legendstrading.com/legend-capital-rules: Legend Capital Rules: Drawdown, Consistency, Payouts / Turbo and Pro are listed at $5,000 to $50,000 with an 80% split. Legend shows their prices at checkout. Turbo has the smallest target, but o / Get funded up to $200K Keep 80% to 95% of the profit.
- **Legends Trading** https://legendstrading.com/faq: Legend Capital FAQ: Payouts, Fees, Rules, US Access / Is Legend Capital legit? + It's a real program run by Many Labs Inc., which has raised more than $5 million, and it publishes its payouts an / Which countries can't use Legend? + Legend's Terms of Service bar people in sanctioned countries from trading. We also don't send UK visitor
- **Legends Trading** https://legendstrading.com/terms: Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Legends Trading** https://legendstrading.com/funded-accounts: Legend Capital Prices: Every Funded Account Compared / Legend offers three programs. Instant starts funded; Flex and Classic are evaluations you pass first. Prices and rules below come from Legen / traded on Legend $1.17B
- **The5ers** https://the5ers.com/faqs/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/futures-faqs/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/privacy-policy/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/terms-and-conditions/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/cookie-policy/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/copyright-infringement-policy/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/aml-policy/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/prohibited-trading-practices/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **E8 Markets** https://e8markets.com/e8-traders-stories: in earnings paid to E8 traders. Over $83M in earnings paid to E8 traders. / E8 Markets maintains one of the highest average payouts at $3,109 per payout. We provide top-notch support and superb trading conditions. Tr / 15h ago $25,000 Classic Markets +$138
- **BrightFunded** https://brightfunded.com/payouts: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** https://brightfunded.com/terms-and-conditions: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** https://brightfunded.com/privacy-policy: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $1,578 / $1,279 / $1,007
- **HyroTrader** https://hyrotrader.com/transparency/: $10,193,529 / $2,001,509 / $1,473
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: ��f�Q�T&��}�l�WqrQ���>wa�rf��� �0�q]5�9���^ô���$b��7�ض,���Ol�� >�M"� � ��n0��7#�T���ԩ�>� �v�`�6��ʷ�u���m�94EW��ՕL�k������@��
- **DayTraders** https://daytraders.com/payouts: $1,000 / $1,000 / $1,000
- **Traders Launch** https://traderslaunch.com/results: $1,206.37 / $585 / $330
- **Topstep** https://help.topstep.com/en/articles/8284225-how-to-ensure-i-am-not-trading-within-2-of-a-price-limit: ES will not automatically halt when price limits are hit. If in coordination with the NYSE at the limit low, then a 10-minute trading halt b / ES will not automatically halt when price limits are hit. If in coordination with the NYSE at the limit low, then a 10-minute trading halt b
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/8284206-when-and-what-products-can-i-trade: All open positions and pending orders begin to automatically cancel at 3:10 PM CST. Avoid opening new positions after 3:08 PM CT — Risk Mana
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $1,027.73 / $1,052.46 / $1,319.24
- **Topstep** https://help.topstep.com/en/articles/8284225-staying-outside-the-2-price-limit-zone: ES will not automatically halt when price limits are hit. If in coordination with the NYSE at the limit low, then a 10-minute trading halt b / ES will not automatically halt when price limits are hit. If in coordination with the NYSE at the limit low, then a 10-minute trading halt b
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $6,161.49 / $3,330.40 / $2,661.60
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8528331-how-to-cancel-your-subscription: Understanding the Difference Between Account Resets and Renewals
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 1 Signature 20K 7 payouts / 2 Signature 20K 7 payouts / 3 Signature 10K 6 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **Tradeify** https://tradeify.co: Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account?
- **TradeDay** https://www.tradeday.com/pt/cookie-policy: Os cookies funcionais são cookies que permitem que um Website se lembre das escolhas que fez no passado e da forma como utiliza o Website. P
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: Static has its own request rules: 5 winning days of $100 or more per request, a $200 minimum, a maximum of $2,000 / $2,500 / $3,000 on 5K / 
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: Alpha Futures One-step evaluation (Zero, Standard, Advanced, and Static while the OPS 003 limited release is open); Direct skips the evaluat / All current plans carry a 90% performance split from day one, no tiered ladder. Performance fees are requestable up to 4 times per month aft / At Alpha Futures, you can request a performance fee up to 4 times a month, after 5 winning days of $200 or more, for up to 50% of profit per
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18446026-zero-account-rules: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810136-payouts: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810138-trading-rules: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426756-reserve-account-rules: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810134-getting-started: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810137-billing-and-accounts: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810139-platforms-and-instruments: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810142-affiliates-and-competitions: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426598-kyc-verification-what-you-need-and-when: Day 9 | WealthCharts, DLL included: 50% off, from $315.84 Code: RESERVE300K
- **FTMO** https://ftmo.com/en/futures/faq/ftr-how-does-your-consistency-rule-work/: The Consistency Rule applies during the Evaluation and on Sim-Funded Accounts, ensuring that no single trading day may account for too large
- **Elite Trader Funding** https://elitetraderfunding.com/help/what-are-the-elite-funded-account-fees: In the event of account failure, traders have until subscription renewal to decide if they want to reset their active Elite Sim-Funded accou
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-dtf-plan-works: Unlimited paid resets per DTF account. / 7. Unlimited paid resets for DTF accounts. / Direct to Funded accounts can also be reset as many times as you need .
- **Elite Trader Funding** https://elitetraderfunding.com/help/elite-account-reset-procedure: There is no limit on the number of resets per account. / Direct to Funded accounts can also be reset as many times as you need . / Each Elite Sim-Funded and Direct to Funded (DTF) account can be reset as many times as you need, for a fee each time.
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: They had good products and great prices. They have easy rules to understand. Paulino Rodriguez / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-end-of-day-plan-works: All ETF Elite Sim-Funded accounts can be reset as many times as you need , for a fee each time (DTF included).
- **The5ers** https://the5ers.com/faqs/how-do-i-get-my-pro-bootcamp-account-after-completing-all-3-evaluations/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/how-does-the-bootcamp-program-work/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/how-does-the-bootcamp-scaling-plan-work/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/how-many-bootcamp-accounts-can-i-have/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/how-much-does-the-bootcamp-cost-in-total-and-how-much-is-it-to-start/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/faqs/what-is-the-leverage-in-the-bootcamp-program/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/futures-faqs/how-can-i-identify-my-the5ers-evaluation-account-in-blackarrow/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/futures-faqs/how-do-i-switch-from-the-blackarrow-demo-account-to-my-the5ers-account/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/futures-faqs/what-happens-if-i-trade-on-the-blackarrow-demo-account/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **The5ers** https://the5ers.com/futures-faqs/what-is-the-blackarrow-demo-account/: 20% OFF $50K Winter Plan Code WINTER20 Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC / 20% OFF $50K Winter Plan Offer Ends 00 DAYS : 00 HRS : 00 MIN : 00 SEC
- **BrightFunded** https://www.brightfunded.com/: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** https://www.brightfunded.com/payouts: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: How do payouts work on 2-Step Bright?
- **BrightFunded** http://www.brightfunded.com/payouts: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/terms-and-conditions: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **BrightFunded** http://www.brightfunded.com/privacy-policy: 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout / 35% Off + Free Account Upon Payout
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $2.716 / $2.716
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $1.578 / $1.279 / $1.007
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: Weihnachtsangebot — 20 % RABATT auf alle Programme
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $1,578 / $1,279 / $1,007
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $1,578 / $1,279 / $1,578
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $1,578 / $1,279 / $1,007
- **FuturesElite** https://faq.futureselite.com/en/articles/17584881-drawdown-types-explained: Nitro drawdown: End of Day, then intraday
- **Goat Funded Futures** https://help.goatfundedfutures.com/flex-challenge.html: Choose your evaluation consistency rule at checkout: 40% or 50% / Two resets are available per challenge. You can hold up to 5 funded accounts in total across all plans. A reset keeps the options you chose  / Example on a Flex 50K. Your best day is $1,500. With 50%, your total profit needs to reach $3,000. With 40%, it needs to reach $3,750, and y
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: Flex Challenge 40% or 50%, chosen at checkout No consistency percentage
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: 40% or 50% consistency rule during the evaluation (your choice at checkout), none once funded / Consistency, evaluation 50% None N/A 40% or 50% 40% or 50% / Consistency, evaluation 40% or 50% 40% or 50%
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $1,027.73 / $1,052.46 / $1,319.24
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $1,027.73 / $1,052.46 / $1,319.24
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $1,027.73 / $1,052.46 / $1,319.24

## Page changes today: 210 with real text changes (116 navigation-only)

- Topstep (firm) https://www.topstep.com/: +107 / -107 lines
- Tradeify (firm) https://tradeify.co/: +3 / -3 lines
- Take Profit Trader (firm) https://www.takeprofittrader.com/: +1 / -45 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +7 / -7 lines
- Top One Futures (firm) https://www.toponefutures.com/: +17 / -16 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +5 / -5 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +24 / -28 lines
- Legends Trading (firm) https://legendstrading.com/: +12 / -57 lines
- The5ers (firm) https://the5ers.com/: +7 / -4 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- BrightFunded (firm) https://brightfunded.com/: +34 / -32 lines
- HyroTrader (firm) https://hyrotrader.com/: +42 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +2 / -2 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +169 / -167 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +13 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- dYdX v4 (release) https://github.com/dydxprotocol/v4-chain/releases.atom: +5 / -5 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +24 / -45 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +3 / -3 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +17 / -17 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +2 / -3 lines
- Traders Launch (firm) https://traderslaunch.com/: +72 / -72 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +3 / -0 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- CoW solver onboarding (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md: +2 / -2 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Aster docs (mm_program) https://docs.asterdex.com/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684746-eod-drawdown: +1 / -2 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +0 / -3 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +1 / -1 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 7

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- celo: What breaks when calling Celo x402 sellers and ERC-8004 agents today (32 endpoints + 108 agents scanned) https://forum.celo.org/t/what-breaks-when-calling-celo-x402-sellers-and-erc-8004-agents-today-32-endpoints-108-agents-scanned/14481

### Perp-venue volume surges (1)
- Decibel: 24h volume $64,070,814, 2.4x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (4)
- CoW solver onboarding (docs source): changed: As specified in [CIP-94](https://snapshot.org/#/s:cow.eth/proposal/0x4fe01186f69599f031c3bfb33837f2717960fc9be113ae05c04 / - Is any part of your weekly rewards locked or withheld, beyond the 10% service fee (withheld) and the 20% o https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Aster docs: changed: Last updated 9 months ago https://docs.asterdex.com/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 899 transfers, COW price 0.101692601, $1,427,106 to 85 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $45362.7587013
- N10 wick paper (#389 S2c): 204 fills since 2026-12-01; mean net -3.07%; paper P&L $-286; new today 3
- N10b wick paper (#520 S2c): 169 fills since 2026-12-01; mean net -1.43%
- N10c minute check: 373 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 12 fills since 2026-12-01; mean net -2.56%
- N14 hourly cascade paper (#569 S2c): 268 trades since 2026-12-01; mean net -1.36%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 22 days logged; 143 subnets today (block 9777388)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1155 fills since 2026-12-01; mean net -3.90%; by venue {'aster': 659, 'extended': 301, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 78 fills since 2026-12-01; mean net 1.00%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 624
- N22 DEX new-pool bids (NF42): pools known 2849, scored today 8, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 12 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
