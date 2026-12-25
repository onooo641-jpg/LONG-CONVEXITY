# Radar summary 2026-12-25

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9352
- S1 reward pools: 1420
- S3 Merkl live: 803
- S4 governance hits: 59
- pages fetched ok: 2324
- pages total: 2390
- candidates surviving to ranking: 81
- of which all five filter parts verified: 20
- near-miss rows total: 41985

## Near-miss by stage/reason (top)

- first_pass / below threshold: 40368
- quality / DefiLlama outlier flag: 486
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 386
- filter / F4 price exposure, needs hedge: 213
- filter / F5 TVL < $1,000,000: 169
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 68
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-17): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 7,589 | 10,863,138 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,872 | 4,564,409 | 15.0 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,813,227 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 5,038 | 17,144,536 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,365 | 46,635,084 | 10.5 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 894 | 3,141,254 | 10.4 | pass | unverified | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 541 | 1,977,588 | 10.0 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 345 | 1,338,554 | 9.4 | pass | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 845 | 3,414,072 | 9.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 735 | 3,000,954 | 8.9 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,769 | 7,545,688 | 8.6 | unverified | unverified | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 244 | 1,050,893 | 8.5 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 441 | 1,935,618 | 8.3 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 767 | 3,407,497 | 8.2 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,548 | 93,750,884 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 19,534 | 89,123,825 | 8.0 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 657 | 3,021,622 | 7.9 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SUSDS nan reward tokens ['0x865377367054516e1 | 281 | 1,340,565 | 7.6 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 221 | 1,148,765 | 7.0 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 365 | 1,903,118 | 7.0 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,926 | 129,970,781 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,071 | 11,601,005 | 6.5 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xA12CC123ba206d4031 | 1,983 | 11,285,327 | 6.4 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 989 | 5,672,959 | 6.4 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 11.50%/yr over 90 d, TVL $1,050,893, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.46%/yr over 90 d, TVL $12,923,260, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.13%/yr over 90 d, TVL $3,407,497, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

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
- sdcrv.eth: [closed] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7

## Prop-firm rule/price changes today: 278 pages

- **Topstep** https://www.topstep.com/: $4,980 / $10,000 / $7,000
- **Phidias** https://phidiaspropfirm.com/: $20M+ / 3 years operating. $20M+ paid. Fully auditable. / $20M+
- **Goat Funded Trader** https://goatfundedtrader.com/: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / $33 Million+ / $33 MILLION
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,872+ traders
- **HyroTrader** https://hyrotrader.com/: $10M+ Paid to Funded Traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: +b��Ciٳ1��߯ S(�{���:�H�6�~��a��{+:Ƚ~�=�ꦮ�ݩ��>�E"5�I�S�����S�Ȫ�=eVToSG�v#_C�ቯ�q�m����6 ��1��f8�8�$9���V�(�T���K���X�n�>�VhNaLF����=�6 / ^�-]k��N�6i��Ϡ�h�t�ef�i��ވțȩ�G2�s�t��-3�o��#,��|�mYp�љ�$4]E����!+�]��]�9˖��K/زG���_�����m�\m`����wpH����BvJv����
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Overview Challenges 27 Reviews 75 Offers 1 Announcements 2 Payouts New Discussions 0 / Traders Launch - TL Drop #2 - 90% Profit Split - 1-Step 25K $83.30 / $119.00
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **Goat Funded Futures** https://goatfundedfutures.com/: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Get Funded Rewards in 2 Days or Extra $500 / $33M+
- **Traders Launch** https://traderslaunch.com/: $907.83 / $500 / $495
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / $640.00 / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,227.60 / $1,155.24 / $744.30
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,227.60 / $1,155.24
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Tradeify** https://tradeify.co/post/funded-trading-account: Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account?
- **Tradeify** https://tradeify.co/post/futures-trading-strategies-pass-prop-evaluations: Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account?
- **TradeDay** https://www.tradeday.com/rules-and-fees: Consistency rule: in the evaluation, no single day can make up more than 30% of your total profit on Quick Pay, or 45% on Fast Pass. A bigge / Daily loss limit and time limit: neither. The maximum drawdown is the only loss limit, and there is no time limit to pass. Accounts that are / Payouts are paid through Riseworks, by bank wire (free in the US, $15 international) or crypto ($2.50 plus gas on L1, free on L2). Funded Si
- **Blue Guardian** https://www.blueguardian.com/payouts: $210.12 / $1,332.39
- **Phidias** https://phidiaspropfirm.com/rules: The fastest, fairest futures prop firm. Static and EOD drawdown, daily uncapped payouts, and $20M+ paid to traders.
- **Phidias** https://phidiaspropfirm.com/tou: The fastest, fairest futures prop firm. Static and EOD drawdown, daily uncapped payouts, and $20M+ paid to traders.
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: License Grant Subject to the terms and conditions of this Agreement, E2T hereby grants you a limited, non-exclusive, non-transferable licens
- **FundedNext Futures** https://fundednext.com/cfds: $59.99 / $119.99 / $199.99
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: A failed Fast Track evaluation cannot be reset. To try again, you buy a new one. / No. If you fail, you buy a new evaluation. Fast Track evaluations can't be reset, but your Elite Sim-Funded account can be reset for a fee.
- **Goat Funded Trader** https://goatfundedtrader.com/legal/funded-account-disclaimer: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/refund-policy: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/complaints-policy: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/terms-and-conditions: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/privacy-policy: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,094 per payout. We provide top-notch support and superb trading conditions. Tr / 10h ago $10,000 Perpetual +$136 / 13h ago $25,000 Classic Markets +$399
- **HyroTrader** https://hyrotrader.com/transparency/: $10,236,014 / $2,023,793 / $1,464
- **Goat Funded Futures** https://goatfundedfutures.com/blog/futures-prop-firm-rules: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Drawdown Rules: Trailing, EOD, and Maximum Loss / Profit Targets: What You Need to Hit to Pass
- **Goat Funded Futures** https://goatfundedfutures.com/refund-policy: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Goat Funded Futures sells access to simulated (demo) trading evaluations only. Its evaluation and instant funding plans offer simulated acco / Goat Funded Futures, a trade name of WITI Limited (Company Number 77146639), a company registered in Hong Kong, with registered office at RM
- **Goat Funded Futures** https://goatfundedfutures.com/terms-and-condition: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Goat Funded Futures sells access to simulated (demo) trading evaluations only. Its evaluation and instant funding plans offer simulated acco / Goat Funded Futures, a trade name of WITI Limited (Company Number 77146639), a company registered in Hong Kong, with registered office at RM
- **Goat Funded Futures** https://goatfundedfutures.com/privacy-policy: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Goat Funded Futures sells access to simulated (demo) trading evaluations only. Its evaluation and instant funding plans offer simulated acco / Goat Funded Futures, a trade name of WITI Limited (Company Number 77146639), a company registered in Hong Kong, with registered office at RM
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Up to 90/10 profit split No consistency rule once funded / 80% profit split 90% with add-on
- **Traders Launch** https://traderslaunch.com/results: $907.83 / $500 / $495
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: S2F Payouts
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: Getting Started: From Sign-Up to First Payout
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $1,617.50 / $3,533.35 / $4,385.01
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,932.66 / $5,345.22 / $4,858.40
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **Tradeify** https://tradeify.co/post/instant-funding-vs-evaluation-prop-firm-challenges: Win a $150k Growth Gauntlet Account? / Win a $150k Growth Gauntlet Account?
- **TradeDay** https://www.tradeday.com/pt/rules-and-fees: Limite diário de perda e limite de tempo: nenhum. O rebaixamento máximo (maximum drawdown) é o único limite de perda, e não há limite de tem / Os pagamentos são realizados por meio da Riseworks, via transferência bancária (gratuita nos EUA, US$ 15 internacional) ou criptomoedas (US$
- **Top One Futures** https://help.toponefutures.com/en/articles/11003130-path-to-trading-live: How many payouts do I need before I can move to Pre-Live / Live? / For most accounts, you need 3 successful payouts. Elite Daily accounts are the exception and require 5 successful payouts. Most traders move / No. If you're selected, your options are to move to Pre-Live / Live or to close your Sim Funded account. You can't voluntarily close your Pr
- **Elite Trader Funding** https://elitetraderfunding.com/help/rise-sign-up-procedure: Receive an Invitation: If you aren't part of the Rise network yet, you'll be invited to join after you request a Reward. Your KYC and Rise v
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: Minimum withdrawal amount: $100 for funded account rewards and affiliate withdrawals. Rise payouts on funded accounts need at least $200 in  / Reward requests can be initiated from your dashboard and will be processed within 2 business days. A minimum withdrawal amount of $100 is re / Rise payouts need at least $200 in your share after the profit split. At an 80% split that means a request of at least $250, and at 60% at l
- **Goat Funded Trader** https://goatfundedtrader.com/privacy-policy/: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now ×
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: No single day above 15% of your total net profit since the account started. It does not reset after a payout / 5 days with a profit of at least 0.5%. Cumulative over the life of the account; they do not reset after a payout / Your biggest losing trade is not larger than your biggest winning trade. Resets after each payout
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $3.429 / $2,400 / $3.429
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $3,429 / $2,131 / $1,194
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: Every payout is capped by account size, and the most you can withdraw from one Static account in total is $5,000. See the Static specificati / Every payout is capped by account size, and the most you can withdraw from one Static account in total is $5,000. The minimum request is $10 / Account size Maximum per payout Maximum total payouts per account
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: Maximum Total Payouts per Account: $5,000 / Account Size Max Contracts (Micro) Max Drawdown Daily Loss Limit (Evaluation / Funded) Max Profit per Day (Funded) Maximum Per Payout
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: GOAT WRAPPED IS HERE: 4 LIMITED OFFERS FROM $1 See it now × / Capital source Trader’s own money Simulated funded account with real payouts / Profit ownership 100% to trader Split between trader and firm, typically 50-100%
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $1,617.50 / $3,533.35 / $4,385.01
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $1,617.50 / $3,533.35 / $4,385.01
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $1,617.50 / $3,533.35 / $4,385.01

## Page changes today: 216 with real text changes (70 navigation-only)

- Topstep (firm) https://www.topstep.com/: +110 / -111 lines
- Take Profit Trader (firm) https://www.takeprofittrader.com/: +0 / -46 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +3 / -3 lines
- Phidias (firm) https://phidiaspropfirm.com/: +9 / -9 lines
- Top One Futures (firm) https://www.toponefutures.com/: +3 / -0 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +5 / -5 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +4 / -4 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +41 / -41 lines
- Alpha Capital Group (firm) https://alphacapitalgroup.uk/: +4 / -0 lines
- HyroTrader (firm) https://hyrotrader.com/: +2 / -8 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +61 / -62 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +35 / -35 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +9 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +1 / -1 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +25 / -10 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +70 / -115 lines
- Traders Launch (firm) https://traderslaunch.com/: +64 / -52 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +4 / -4 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +0 / -3 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -0 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +1 / -2 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717214-can-i-do-copy-trading: +1 / -2 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8772868-what-strategies-are-not-allowed: +1 / -2 lines
- Topstep (firm_sub) https://www.topstep.com/topstep-prop: +0 / -27 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +16 / -17 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +8 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +8 / -8 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 4

### Stablecoin depegs (1)
- suiUSDe: eSui Dollar at $0.9832, circulating $10,560,136 https://defillama.com/stablecoin/esui%20dollar

### New CoW solver recipients (1)
- CoW solver payouts: new recipient 0xe655e39b0af25b217a85871d5921e72421ea6558 paid $1,713 in the last 21 days https://etherscan.io/address/0xe655e39b0af25b217a85871d5921e72421ea6558

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (1)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1062 transfers, COW price 0.112129314, $1,503,277 to 89 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $50073.65
- N10 wick paper (#389 S2c): 209 fills since 2026-12-01; mean net -2.83%; paper P&L $219; new today 0
- N10b wick paper (#520 S2c): 171 fills since 2026-12-01; mean net -1.16%
- N10c minute check: 380 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 6 trades; mean net 13.16%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 14 fills since 2026-12-01; mean net -2.00%
- N14 hourly cascade paper (#569 S2c): 276 trades since 2026-12-01; mean net -1.15%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 25 days logged; 144 subnets today (block 9798944)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1194 fills since 2026-12-01; mean net -3.51%; by venue {'aster': 690, 'extended': 309, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 697
- N22 DEX new-pool bids (NF42): pools known 3194, scored today 4, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
