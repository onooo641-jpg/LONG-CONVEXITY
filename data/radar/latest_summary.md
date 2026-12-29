# Radar summary 2026-12-29

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9385
- S1 reward pools: 1416
- S3 Merkl live: 771
- S4 governance hits: 53
- pages fetched ok: 2281
- pages total: 2355
- candidates surviving to ranking: 83
- of which all five filter parts verified: 17
- near-miss rows total: 44821

## Near-miss by stage/reason (top)

- first_pass / below threshold: 43164
- quality / DefiLlama outlier flag: 493
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 393
- filter / F4 price exposure, needs hedge: 216
- filter / F5 TVL < $1,000,000: 172
- deep / F1 reward not persistent: 71
- deep / F2 not long-lived: 71
- quality / implausible APR > 1000%: 62
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-14): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 7,402 | 10,594,649 | 25.5 | fail | fail | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,755 | 4,342,120 | 14.8 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 644 | 1,819,180 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,892 | 16,561,084 | 10.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,364 | 46,692,398 | 10.4 | pass | pass | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 577 | 2,070,419 | 10.2 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 345 | 1,345,103 | 9.4 | pass | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 704 | 2,972,162 | 8.6 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 807 | 3,407,455 | 8.6 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 867 | 3,677,998 | 8.6 | pass | unverified | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,557,943 | 8.5 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 803 | 3,534,695 | 8.3 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 21,304 | 97,197,773 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 20,637 | 94,157,793 | 8.0 | unverified | pass | True | False | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 945 | 4,372,915 | 7.9 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 356 | 1,701,542 | 7.6 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 632 | 3,022,825 | 7.6 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 395 | 1,998,353 | 7.2 | unverified | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 25,732 | 134,171,534 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 316 | 1,701,408 | 6.8 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | FRAX-USDC nan reward tokens ['0xD533a949740bb3306d | 203 | 1,147,842 | 6.5 | pass | pass | True | True | unverified-onchain |
| usual-usd0 | Ethereum | BUSD0 nan reward tokens ['0xC4441c2BE5d8fA8126822B | 77,099 | 464,997,046 | 6.1 | pass | pass | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 240 | 1,462,722 | 6.0 | fail | fail | True | True | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,161 | 13,414,967 | 5.9 | pass | unverified | True | False | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 804 | 20,158,383 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.45%/yr over 90 d, TVL $12,933,448, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.15%/yr over 90 d, TVL $3,534,695, pool 0fce1c82-7429-451f-a41f-301fb9b28075
- curve-dex (Ethereum) FRXUSD-MSUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 5.69%/yr over 90 d, TVL $5,934,197, pool 54a73b0a-d1f0-4a82-9e9f-2a6520351527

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

## Prop-firm rule/price changes today: 258 pages

- **Topstep** https://www.topstep.com/: $3,034 / $430 / $2,500
- **Tradeify** https://tradeify.co/: Get your first payout in 4 days, but
- **Earn2Trade** https://www.earn2trade.com/: No Activation Fee Through Dec 31 No Activation Fee – Through Dec 31 Plus Up to 60% OFF and Reset Savings into 2027 Use code GOODBYE2026 Prod / From $150 / From $54.50
- **FTMO** https://ftmo.com/en/: FTMO restricts order execution for 2 minutes before and 2 minutes after selected news releases for all accounts, excluding the exceptions me
- **Legends Trading** https://legendstrading.com/: LegendsTrading.com | Legend Capital Funded Accounts to $200K / Funded accounts up to $200K for a one‑time fee. Keep up to 95% of the profit. / Account $5,000 Classic, $60 fee $10,000 Classic, $110 fee $25,000 Classic, $275 fee $50,000 Classic, $495 fee $100,000 Classic, $1,000 fee $
- **Goat Funded Trader** https://goatfundedtrader.com/: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **E8 Markets** https://e8markets.com/: $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,944+ traders
- **The Trading Pit** https://thetradingpit.com/: More than $19 Million Paid to Our Traders.
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 29 Offers 0 Announcements 3 Payouts New Discussions 0
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Overview Challenges 24 Reviews 89 Offers 1 Announcements 4 Payouts New Discussions 0
- **Goat Funded Futures** https://goatfundedfutures.com/: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now × / $74 / $71
- **Traders Launch** https://traderslaunch.com/: $1,800 / $1,207.20 / $510.48
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: S2F Payouts
- **Topstep** https://www.topstep.com/express-funded-account-rules: If no action is taken within 30 days, the Back2Funded offer expires and will be automatically declined . / Reactivation window You have thirty calendar days from the time your XFA is closed to decide if you want to go Back2Funded. If no action is 
- **Topstep** https://help.topstep.com/en/articles/8284233-topstep-payout-policy: What happens if a Payout is returned due to incorrect bank details? / Please note that a $50 bank fee may apply for returned Payouts, so double-checking your details before submitting helps avoid any unexpected
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 1 Signature 5K 7 payouts / 2 Signature 5K 5 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $689.29 / $799.42
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Hit the profit target across at least two trading days. Stay under the EOD trailing drawdown. / Trade with no daily loss limit and no consistency rule. Payouts unlock 14 days from your first trade, with a $1,000 minimum and up to $100,0 / What's the difference between Pro and Rapid? Rapid is available in four sizes ($25K–$150K) and pays daily on sim with a 90/10 split using in
- **Blue Guardian** https://www.blueguardian.com/payouts: $166.63 / $388.00 / $873.00
- **Earn2Trade** https://www.earn2trade.com/access: No Activation Fee Through Dec 31 No Activation Fee – Through Dec 31 Plus Up to 60% OFF and Reset Savings into 2027 Use code GOODBYE2026 Prod / 25K $109 $54.50 one-time 50K $165 $82.50 one-time 100K $265 $132.50 one-time 150K $369 $184.50 one-time / $109 $54.50 one-time
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: No Activation Fee Through Dec 31 No Activation Fee – Through Dec 31 Plus Up to 60% OFF and Reset Savings into 2027 Use code GOODBYE2026 Prod / Make sure to enter your e-mail address correctly, as it cannot be changed during or after your evaluation process. Legacy Subscription Cance
- **Earn2Trade** https://www.earn2trade.com/customer-support-policy: No Activation Fee Through Dec 31 No Activation Fee – Through Dec 31 Plus Up to 60% OFF and Reset Savings into 2027 Use code GOODBYE2026 Prod
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **Goat Funded Trader** https://goatfundedtrader.com/legal/funded-account-disclaimer: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/refund-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/complaints-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/terms-and-conditions: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Trader** https://goatfundedtrader.com/legal/privacy-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,084 per payout. We provide top-notch support and superb trading conditions. Tr / 10h ago $10,000 Classic Markets +$357 / 14h ago $10,000 Classic Markets +$123
- **HyroTrader** https://hyrotrader.com/transparency/: $10,295,672 / $2,062,784 / $1,457
- **Goat Funded Futures** https://goatfundedfutures.com/blog/futures-prop-firm-rules: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/refund-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/terms-and-condition: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/privacy-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/complaints-policy: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now × / $74 / $99
- **DayTraders** https://daytraders.com/payouts: $550 / $3,500 / $3,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/faq: You can copy trade a maximum of 5 accounts at one time, across all of your accounts and phases. A trade counts as copied when the entry or e / Standard MAX: pass with the profit target plus 5 winning days, 40% consistency, a daily loss limit, and an 80/20 profit split once funded. / STEADY: pass with the profit target plus 2 winning days, 52% consistency, no daily loss limit, and a 90/10 profit split once funded. Payouts
- **Traders Launch** https://traderslaunch.com/results: $1,800 / $1,207.20 / $510.48
- **DayTraders** https://daytraders.com/help/articles/17704089-trading-hours-holidays-and-overnight-positions: Getting Started: From Sign-Up to First Payout
- **Topstep** https://help.topstep.com/en/articles/14645398-what-is-a-pro-account: Yes. Starting on December 28, 2026, you can choose how you take your Call Up. You can decline the Call Up to live, and select a Final Payout
- **Finotive Funding (CFD plan)** https://finotivefunding.com/payouts: $2,221.96 / $9,951.15 / $6,779.38
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: ⚠️ Please note: Choosing Option 2 (Final Payout to Brokerage) or Option 3 (Final Payout to Cash Out) forfeits your move to the Live Funded A
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8694840-balancing-freedom-and-responsibility-consistency-for-sim-funded-pro-accounts-at-mffu: Pro accounts at MyFundedFutures offer traders an unprecedented level of freedom to craft and implement their unique trading strategies. This
- **MyFundedFutures** https://myfundedfutures.com/coupons: $6,523.89 / $3,122.40 / $2,339.06
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: End of Day Drawdown : Draw down limits which trails at conclusion of trading session.
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 1 Signature 5K 7 payouts / 2 Signature 5K 5 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8528335-overview-of-supported-platforms-at-mffu: DeepChart: Recognized for its real-time volume data and market-depth insights, Volsys/Volbook is an essential resource for traders looking t
- **Tradeify** https://tradeify.co: Get your first payout in 4 days, but
- **FundedNext Futures** https://fundednext.com/usa/privacy-policy: sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.title / sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.title / sections.doWeUseAutomatedProcessingProfilingOrSignificantDecisions.body
- **FTMO** https://ftmo.com/en/futures/faq/how-does-the-transfer-to-a-live-funded-account-work/: If you have eligible profit that you haven’t requested, we will automatically process all eligible Payouts across your Sim-Funded Accounts, 
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-static-account-plan-works: You must reach your safety net to meet the first reward requirement. Once you earn realized profits equal to the account max drawdown + $100
- **Goat Funded Trader** https://goatfundedtrader.com/privacy-policy/: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **City Traders Imperium** https://citytradersimperium.com/instant-funding/: $4M / $2,500 to $80,000 account sizes / 6% drawdown static, never trails
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: GOAT WRAPPED IS HERE: LIMITED OFFERS FROM $1 See it now ×
- **Topstep** https://help.topstep.com/en/articles/13747178-live-account-call-up-call-down-process: ⚠️ Please note: Choosing Option 2 (Final Payout to Brokerage) or Option 3 (Final Payout to Cash Out) forfeits your move to the Live Funded A
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ar/payouts: $2,221.96 / $9,951.15 / $6,779.38
- **Finotive Funding (CFD plan)** https://finotivefunding.com/es/payouts: $2,221.96 / $9,951.15 / $6,779.38
- **Finotive Funding (CFD plan)** https://finotivefunding.com/ms/payouts: $2,221.96 / $9,951.15 / $6,779.38

## Page changes today: 169 with real text changes (102 navigation-only)

- Topstep (firm) https://www.topstep.com/: +108 / -108 lines
- MyFundedFutures (firm) https://help.myfundedfutures.com/: +1 / -1 lines
- Tradeify (firm) https://tradeify.co/: +2 / -3 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +5 / -5 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +2 / -2 lines
- FundedNext (firm) https://fundednext.com/: +1 / -1 lines
- FTMO (firm) https://ftmo.com/en/: +1 / -3 lines
- FXIFY (firm) https://fxify.com/: +41 / -39 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +3 / -3 lines
- Legends Trading (firm) https://legendstrading.com/: +16 / -2 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +8 / -9 lines
- The5ers (firm) https://the5ers.com/: +5 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +2 / -15 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +57 / -52 lines
- The Trading Pit (firm) https://thetradingpit.com/: +2 / -5 lines
- City Traders Imperium (firm) https://citytradersimperium.com/: +3 / -0 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +144 / -142 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +19 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +17 / -17 lines
- Jupiter (docs) https://station.jup.ag/docs: +2 / -2 lines
- dYdX v4 (release) https://github.com/dydxprotocol/v4-chain/releases.atom: +5 / -5 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +8 / -8 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +10 / -10 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +20 / -19 lines
- Traders Launch (firm) https://traderslaunch.com/: +72 / -60 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +0 / -2 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +2 / -2 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +2 / -0 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 4

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- celo: Celo Governance Guild | 2026 Retrospective https://forum.celo.org/t/celo-governance-guild-2026-retrospective/14533

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 1062 transfers, COW price 0.11058905999999999, $1,482,627 to 89 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $48607.37301
- N10 wick paper (#389 S2c): 212 fills since 2026-12-01; mean net -2.59%; paper P&L $859; new today 1
- N10b wick paper (#520 S2c): 173 fills since 2026-12-01; mean net -0.80%
- N10c minute check: 385 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 6 trades; mean net 13.16%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 16 fills since 2026-12-01; mean net -1.32%
- N14 hourly cascade paper (#569 S2c): 282 trades since 2026-12-01; mean net -1.11%
- N15 Paradex wick paper (#636): 22 fills since 2026-12-01; mean net 3.82%; paper P&L $-101
- N16 dTAO snapshots (#627/#626): 29 days logged; 146 subnets today (block 9827877)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1219 fills since 2026-12-01; mean net -3.48%; by venue {'aster': 711, 'extended': 313, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 80 fills since 2026-12-01; mean net 1.13%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 25 today, rows 799
- N22 DEX new-pool bids (NF42): pools known 3642, scored today 9, fills today 2
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 14 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
