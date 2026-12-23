# Radar summary 2026-12-23

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9335
- S1 reward pools: 1457
- S3 Merkl live: 804
- S4 governance hits: 63
- pages fetched ok: 2352
- pages total: 2425
- candidates surviving to ranking: 87
- of which all five filter parts verified: 22
- near-miss rows total: 40458

## Near-miss by stage/reason (top)

- first_pass / below threshold: 38864
- quality / DefiLlama outlier flag: 480
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 381
- filter / F4 price exposure, needs hedge: 211
- filter / F5 TVL < $1,000,000: 167
- deep / F2 not long-lived: 69
- deep / F1 reward not persistent: 68
- quality / implausible APR > 1000%: 61
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 18
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-21): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-04): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddC6a198cea0e0591d9 | 6,756 | 9,669,786 | 25.5 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | DOLA-SUSDS nan reward tokens ['0xd533a949740bb3306 | 776 | 1,309,197 | 21.6 | pass | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,724 | 4,354,834 | 14.4 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,815,105 | 12.9 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5d29949f8e64f | 4,822 | 16,382,822 | 10.7 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PYUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 13,105 | 45,685,487 | 10.5 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SUSDS nan reward tokens ['0x865377367054516e1 | 323 | 1,311,185 | 9.0 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 269 | 1,122,177 | 8.8 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 706 | 2,999,300 | 8.6 | pass | fail | True | False | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 1,770 | 7,539,546 | 8.6 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 429 | 1,858,574 | 8.4 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | ROXCUSDC nan reward tokens ['0xa0b86991c6218b36c1d | 1,056 | 4,583,489 | 8.4 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 816 | 3,563,761 | 8.4 | pass | unverified | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 233 | 1,028,341 | 8.3 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 768 | 3,414,209 | 8.2 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 669 | 3,043,320 | 8.0 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 23,138 | 105,566,964 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 18,359 | 83,763,072 | 8.0 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xA12CC123ba206d4031D | 946 | 4,372,296 | 7.9 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 547 | 2,643,066 | 7.6 | fail | fail | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 295 | 1,478,672 | 7.3 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 24,793 | 129,276,261 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 221 | 1,180,733 | 6.8 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 564 | 3,020,805 | 6.8 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 487 | 2,641,718 | 6.7 | fail | fail | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 12.07%/yr over 90 d, TVL $1,028,341, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.48%/yr over 90 d, TVL $9,292,941, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.12%/yr over 90 d, TVL $3,043,320, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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

## Prop-firm rule/price changes today: 353 pages

- **Topstep** https://www.topstep.com/: $2,400 / $1,500 / $1,500
- **Take Profit Trader** https://www.takeprofittrader.com/: New: 3 Plans Including An EOD Drawdown Plan! SEE DETAILS . Get 40% Off + No Activation Fee On Any Plan. Use Code: NOFEE40 / Reach a profit target while proving you can follow a set of risk rules. You become a PRO trader as soon as your skills are verified. / Money is nothing until it is in your pocket. We know how important it is. Withdraw your profits with our automated system. You keep 80%.
- **Earn2Trade** https://www.earn2trade.com/: From $75 / From $85 / From $65.40
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: One December discount on both plans, plus a Fast Pass deal on Premier+. / $80.55 / $96.55
- **Elite Trader Funding** https://elitetraderfunding.com/: Elite Trader Funding is a futures prop firm. Pass an evaluation with no time limit on most plans, trade a sim-funded account up to $150K, an / $ 13 M+ Paid out / Pick one of six plan types and an account size from $10,000 to $150,000. Each plan handles drawdown differently, so choose the one that fits
- **Legends Trading** https://legendstrading.com/: Account size and one-time fee $10K $110 $25K $275 Best value $50K $495 $100K $1,000 $200K $2,000 / Get funded for $495 / Classic from $60 Flex from $13 Instant from $10
- **E8 Markets** https://e8markets.com/: Average First Payout $5,833 / $83M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,750+ traders
- **Audacity Capital** https://audacitycapital.co.uk/: Founded in 2012. Active in 140+ countries. Over $250M paid out. 500K+ traders strong. / $5K 14 % OFF / $42 $49
- **City Traders Imperium** https://citytradersimperium.com/: 2018. Payouts are paid within 24 hours of approval. We pay via bank transfer or Direct
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.6 from 30 re
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 2.9 from 9 revi
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the5ers-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the5ers-futures: 40% Consistency Rule Per Day / Profit on any single trading day cannot exceed 40% of total accumulated profit at payout request (only for sim funded stage) / HFT, Hedging and Algo Trading: not allowed
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Overview Challenges 5 Reviews 12 Offers 1 Payouts New Discussions 0 / The Trading Pit Futures is based in Liechtenstein and was established in February 2022. It offers futures programs in 1 Step and 2 Steps for
- **Traders Launch** https://traderslaunch.com/: Get Premium from $69.30 / Get Static from $83.30 / Get Rapid from $51.63
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/15520357-topstep-labs: ​ 👉 All Payouts, whether earned through Labs accounts or not, are subject to a Profit Split. Learn more here: Payout Policy / Yes. The Launchpad Challenge includes the option to purchase 1 Reset at $10. The Reset applies to the Challenge Round only. There are no Res
- **Topstep** https://help.topstep.com/en/articles/8284117-topstep-refund-policies: Depth of Market Data activates immediately upon purchase and rebills monthly on the last day of the month for $44. Nonrefundable. Cancel any
- **Topstep** https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: Real capital. Real markets. The Live Funded Account® (LFA) is the big leagues — Topstep's money behind you, no Payout caps, and unlimited gr / You can decline the call up to live, but your Express Funded Account will close regardless. Starting December 17, 2026, you choose how to ta
- **Topstep** https://help.topstep.com/en/articles/8284233-topstep-payout-policy: Note: ACH payouts are available exclusively to U.S. traders with U.S.-based bank accounts. Non-U.S. traders cannot use ACH even if they have / W-9 for US persons, W-8BEN for non-US persons. Submitted as part of the Payout request process. Forms must be completed using English charac / What happens if a payout is returned due to incorrect bank details?
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / 1 Signature 5K 10 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $624.00 / $1,600.00 / $1,291.71
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $678.78 / $678.78
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $678.78 / $678.78
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU No DLL. No consistency rule. No ceiling.
- **Blue Guardian** https://www.blueguardian.com/payouts: $52M+ / $52M+ / $52M+
- **Earn2Trade** https://www.earn2trade.com/purchase: Start any Trader Career Path® evaluation at half price – one payment, 60 days to pass.
- **Earn2Trade** https://www.earn2trade.com/access: How long does Access last, and is there an activation fee? Access is a one-time payment of $109 for 25K, $165 for 50K, $265 for 100K or $369 / How is Access different from TCP? Access offers four account sizes ($25K, $50K, $100K, and $150K), simpler trading rules, no daily loss limi / The Trader Career Path® offers three starting account sizes ($25K, $50K, and $100K), simpler withdrawal rules with no profit buffer requirem
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: Direct to Funded is Elite Trader Funding's no-evaluation futures account. You pay once, start in a simulated funded account, and trade towar / monthly or activation fees $ 0 / Active Trade Days to a payout (10K) 5
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: drawdown at 50K $ 2,000 / target at 50K $ 4,000 / Drawdown Static, never moves
- **Elite Trader Funding** https://elitetraderfunding.com/elite: Elite Sim-Funded Rules, Fees, Payouts | Elite Trader Funding / The Elite Sim-Funded account is Elite Trader Funding's simulated funded futures account, unlocked by passing an evaluation or buying Direct  / of sim payouts kept Up to 100%
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: Live trailing drawdown trails your highest unrealized profit, so a spike on an open trade pushes the floor up, and giving that profit back c / On a 100K 1-Step (Live Trailing) account the maximum drawdown is $3,000, so the account opens with a floor at $97,000 that trails your highe / No. The floor only ever ratchets up. Once a new high pushes it higher, it stays there even if your balance falls back. That is the single mo
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Each attempt is treated as an independent pass-or-fail event at the pass rate you enter, which makes the number of attempts until your first / A reset restarts your evaluation account after you have failed it, typically by breaching the drawdown, without buying a brand-new eval. Bec / The eval price is a single attempt; getting funded usually is not. Funded-account evaluations are designed to be challenging, so most trader
- **Elite Trader Funding** https://elitetraderfunding.com/evaluations: Direct to Funded prices in USD Account Price Billing Activation fee Reset fee / Start from how you trade. 1-Step funds experienced day traders fastest. Fast Track is the cheapest entry. End of Day suits traders who scale / Live trailing drawdown follows your highest unrealized profit, including open positions, so it rewards banking profit quickly (used on 1-Ste
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: Payouts: Rules, Caps and Payout Proof | Elite Trader Funding / Elite Trader Funding has paid out over $13 million since February 2022. See recent payouts, how much you can request and when you get paid. / paid out $ 13 M+
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: EOD Drawdown Evaluation: End of Day Trailing Rules | ETF / On Elite Trader Funding's End of Day plan, your drawdown moves up only at the session close, so it suits traders who let winners pull back d / drawdown at 50K $ 2,000
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: Elite Trader Funding's 1 Step evaluation uses a live trailing drawdown that rises with your highest open profit and never moves back down, s / Browse 1 Step evaluations See prices / drawdown at 50K $ 2,000
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: Diamond Hands is Elite Trader Funding's $100K futures evaluation for swing traders. It is our only evaluation that lets you hold positions o / simulated account $ 100,000 / profit target $ 5,000
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: Fast Track Evaluation: $10K Futures Account | Elite Trader Funding / Fast Track is Elite Trader Funding's lowest-priced futures evaluation. Reach a $2,000 target on a simulated $10K account in as few as 3 trad / profit target $ 2,000
- **Legends Trading** https://legendstrading.com/legend-capital-rules: Example: the $2,500 Instant account costs $100 and has a $100 loss allowance, so its floor is $2,400 . The account fails only if equity fall / Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Legends Trading** https://legendstrading.com/faq: Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Legends Trading** https://legendstrading.com/terms: Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Legends Trading** https://legendstrading.com/funded-accounts: Legend offers three programs. Instant starts funded; Flex and Classic are evaluations you pass first. Prices and rules below come from Legen / Account size $500 $2,500 $5,000 $10,000 $25,000 / Starts funded with a 95% split and no daily loss limit. The account fails if equity falls below the starting balance minus the loss allowanc
- **Goat Funded Trader** https://goatfundedtrader.com/legal/privacy-policy: Welcome to Goat Funded Trader, a trade name of Wishes Tower International Limited (76428795) (the “Company,” “we,” “us,” or “our”). We have 
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,102 per payout. We provide top-notch support and superb trading conditions. Tr / 11h ago $2,000 Perpetual +$122 / 11h ago $2,000 Perpetual +$101
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,833
- **Audacity Capital** https://audacitycapital.co.uk/prohibited-trading-practices/: At AudaCity Capital, traders are expected to make independent, informed trading decisions and manage risk responsibly. To promote a fair and / Review how the strategy generates trades, how it manages exposure, whether it depends on another person or third-party automation, and wheth
- **Audacity Capital** https://audacitycapital.co.uk/whistleblower-policy/: At AudaCity Capital , we are fully committed to maintaining a culture of transparency, integrity, and accountability — both internally and e
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: Trade forex, gold, and indices with AudaCity Capital’s funded trading programmes. Choose a direct-to-funded option or prove your skills thro / $3,429 / $2,131
- **HyroTrader** https://hyrotrader.com/transparency/: $10,223,349 / $2,014,694 / $1,470
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: b. YOU AUTOMATICALLY LOSE YOUR RIGHT TO WITHDRAW FROM
- **Crypto Fund Trader** https://cryptofundtrader.com/privacy-policy/: privacy term has the same effect as the Terms of Service and is limited / with your consent and approval. Such information includes but is not limited to, your name, email, contact / 1.2. Automatically collected information. When you use Crypto Fund Trader Services, it may read your
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/: 3 How Do I Request a Payout?
- **City Traders Imperium** https://citytradersimperium.com/cti-payout-proof/: We pay withdrawals within 24 hours of approval, faster than most prop firms. We offer multiple payout methods, including bank transfers and  / We process approved payouts within 24 hours. Crypto and e-wallets are instant. / We’ve had traders use Instant Funding, log five profitable days in a row, and receive their payout within 24 hours of approval.
- **City Traders Imperium** https://citytradersimperium.com/balance-based-drawdown-explained/: From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **City Traders Imperium** https://citytradersimperium.com/what-is-a-funded-trader-program-all-you-need-to-know/: Another crucial factor for any prop firm is guaranteed and timely payouts (within 24 hours of approval). Thanks to stringent financial audit / From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **DayTraders** https://daytraders.com/payouts: $900 / $1,000 / $2,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,460,282 / Dec 26 $5,460,282 paid to date / Requested $800
- **Traders Launch** https://traderslaunch.com/results: $1,800 / $1,722.60 / $500
- **Traders Launch** https://traderslaunch.com/pricing: $111.30 / List price $159 30 % Off / $209.30
- **Topstep** https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep: *If you signed up before December 15, 2026, you're still eligible to purchase Trading Combines and activate Express Funded Accounts. However / Don't trade while there. Trading from an ineligible country — even briefly — may trigger a review by the Trust team. Similarly, if you initi
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2F Payouts
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/18466040-topstep-challenges: *Except the Starter Challenge which includes 2 free Resets. The Launchpad Challenge allows you to purchase 1 Reset for $10. / The Starter Challenge and Launchpad Challenge are the exception. The Launchpad offers 1 Reset for purchase at $10. The Starter Challenge inc
- **Topstep** https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions: Most Challenges don’t offer Resets. The Starter and Launchpad Challenges are the exception. The Starter Challenge has 2 free Resets in the C / $44/month
- **Topstep** https://help.topstep.com/en/articles/18515544-topstep-limited-products: Just like regular Trading Combines, you can purchase the $500K Trading Combine, but you cannot trade or activate an Express Funded Account i
- **Topstep** https://help.topstep.com/en/articles/8284128-what-is-a-reset: Most Challenges do not offer the option to Reset. However, the Starter Challenge and Launchpad Challenges are the only exceptions. The Launc
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $4,192.00 / $3,180.00 / $3,852.93
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8528346-keys-to-managing-your-funded-account: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 1 Signature 5K 10 payouts / 3 Signature 20K 7 payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-dtf-plan-works: Loss limit after +20% profit: if you subsequently lose 35% or more of total profits, ETF will remove the account from Elite Sim; this overri
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: It runs a Monte Carlo simulation: twenty thousand independent sequences of trades. Each trade is a random win or loss weighted by your win r / A trailing (or trailing maximum) drawdown moves up with your highest balance instead of staying at a fixed dollar level. If your $50,000 acc / Because profit is a long-run average and ruin is a short-run event. A system with positive expectancy makes money over hundreds of trades, b
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-end-of-day-plan-works: Once a trader earns 20% profit on their Elite Sim‑Funded account, a new loss limit applies. If you lose 35% or more of total accumulated pro
- **Legends Trading** https://legendstrading.com/hyperliquid-funded-account: Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Legends Trading** https://legendstrading.com/crypto-prop-firm-no-evaluation: $5,000 $200 $200 $4,800 / $10,000 $400 $400 $9,600 / $25,000 $1,000 $1,000 $24,000
- **Legends Trading** https://legendstrading.com/get-started: From our link to your first payout in five steps. Most people finish the first four in under ten minutes. Steps follow Legend's own document / Risk. Trading leveraged products can lose money fast. Legend Capital accounts use simulated balances; the fee you pay is not an investment a
- **Goat Funded Trader** https://goatfundedtrader.com/privacy-policy/: Welcome to Goat Funded Trader, a trade name of Wishes Tower International Limited (76428795) (the “Company,” “we,” “us,” or “our”). We have 
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568582-what-changes-between-evaluation-and-sim-funded: How to request a payout, step by step
- **Audacity Capital** https://audacitycapital.co.uk/tr/terms-and-conditions/: Bu Koşullar, esas olarak aşağıdakiler aracılığıyla sunulan AudaCity Global LTD (Kayıt Numarası: 15850) (“Hizmetler”) tarafından sağlanan hiz
- **Audacity Capital** https://audacitycapital.co.uk/fr/terms-and-conditions/: Lorsque le traitement automatisé aboutit à une décision qui produit des effets juridiques ou similaires importants pour un trader, AudaCity 
- **Audacity Capital** https://audacitycapital.co.uk/pt/terms-and-conditions/: A AudaCity Capital pode usar sistemas automatizados e ferramentas de monitoramento para analisar a atividade de negociação, identificar poss / Quando o processamento automatizado resultar em uma decisão que produz efeitos legais ou similarmente significativos em um comerciante, a Au
- **Audacity Capital** https://audacitycapital.co.uk/es/prohibited-trading-practices/: Revise cómo la estrategia genera operaciones, cómo gestiona la exposición, si depende de la automatización de otra persona o de un tercero y
- **Audacity Capital** https://audacitycapital.co.uk/fr/prohibited-trading-practices/: Examinez comment la stratégie génère des transactions, comment elle gère l'exposition, si elle dépend d'une autre personne ou d'une automati
- **Audacity Capital** https://audacitycapital.co.uk/pt/prohibited-trading-practices/: Na AudaCity Capital, espera-se que os traders tomem decisões comerciais independentes e informadas e gerenciem os riscos com responsabilidad
- **Audacity Capital** https://audacitycapital.co.uk/de/prohibited-trading-practices/: Bei AudaCity Capital wird von Händlern erwartet, dass sie unabhängige, fundierte Handelsentscheidungen treffen und verantwortungsbewusst mit / Was ist erlaubt? Händler können ihre eigenen, persönlich entwickelten EAs verwenden, sofern die EA alle anderen Handelsregeln und verbotenen / Prüfen Sie, wie die Strategie Trades generiert, wie sie mit dem Risiko umgeht, ob sie von einer anderen Person oder der Automatisierung durc
- **Audacity Capital** https://audacitycapital.co.uk/tl/prohibited-trading-practices/: Suriin kung paano bumubuo ng kalakalan ang diskarte, kung paano nito pinamamamahalaan ang pagkakalantad, nakasalalay kung ito sa ibang tao o
- **Audacity Capital** https://audacitycapital.co.uk/ar/prohibited-trading-practices/: شركة AudaCity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/ar/whistleblower-policy/: شركة AudaCity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/ar/fake-review-policy/: شركة AudaCity International FZCO، المسجلة بموجب ترخيص DSO-FZCO 38282 في واحة دبي للسيليكون، DDP، مبنى A1/A2، دبي، الإمارات العربية المتحدة، 
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: Negocie forex, ouro e índices com os programas de negociação financiados pela AudaCity Capital. Escolha uma opção direta ou financiada ou pr / $3.429 / $2.131
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: Ikalakalan ang forex, ginto, at mga index gamit ang pinondohan na mga programa sa pangangalakal ng AudaCity Capital. Pumili ng isang direkta / $3,429 / $2,131
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $3,429 / $2,131 / $1,330
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $5K アカウント 14 % OFF / $42 （通常$49） / $10K アカウント 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: The result has been more than five successful payouts with AudaCity Capital and a trading process built around discipline, confidence, and c / Today, after achieving more than five successful payouts, Wissam describes his experience with AudaCity Capital as professional and positive / basedIt is the fact that he has been able to repeat his process and receive more than five payouts with AudaCity Capital.
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: After experiencing challenges with hidden rules and payout issues elsewhere, he found AudaCity Capital's environment more aligned with his d / Whether your goal is to refine your skills, prove your consistency, or start managing funded capital immediately, AudaCity Capital offers a  / $5K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: From Years of Trial and Error to Six Payouts: How Shahin Built Consistency with AudaCity Capital / Today, the trader from South India has withdrawn more than $7,000 from a single AudaCity Capital funded account , achieved six successful pa / Rather than simply providing a funded account, AudaCity Capital gave him the confidence to focus on trading without worrying about whether p
- **City Traders Imperium** https://citytradersimperium.com/ea-trading-rules/: From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **City Traders Imperium** https://citytradersimperium.com/what-is-drawdown-in-prop-trading/: On the Instant Funding and Direct Funding : we use an Absolute Drawdown of 6% only. This ensures we keep offering simplicity and flexibility / From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **City Traders Imperium** https://citytradersimperium.com/optimizing-payouts-scaling/: Predictable payouts improve cash-flow planning. When you know you can request your first payout after 7 profitable trading days, you can pla / First payout available after 7 PTDs / Payouts are paid within 24 hours of approval, depending on your withdrawal method.
- **City Traders Imperium** https://citytradersimperium.com/how-to-pass-a-funded-account-challenge/: From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/articles/12879000-how-do-i-request-a-payout/: Your first payout on the 1-Step and 2-Step Challenges comes after 7 profitable trading days, with at least 2% net profit or $100, whichever  / Your first payout on a fully funded Instant Funding account comes after 5 profitable trading days, with at least 2% net profit or $100, whic / Request your first payout on demand after 5 profitable trading days, with at least 2% net profit or $100, whichever is higher.
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/articles/16053268-direct-funding/: Start directly at Level 2 (Fully Funded) of the Direct Funding Scaling Plans. You can request your first payout on demand after 5 profitable / First Payout on Demand After 5 profitable trading days
- **City Traders Imperium** https://citytradersimperium.com/funded-account-payouts/: From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **City Traders Imperium** https://citytradersimperium.com/funded-trader-tax/: Direct Funding : a funded account from day one, with your first payout on demand from day 5. / From payout infrastructure to risk controls and trader-support workflows, he shaped the operational backbone that grew CTI from a London sta
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts
- **DayTraders** https://daytraders.com/help/articles/18926073-spark-pro-account: $100 / $200 / $300

## Page changes today: 287 with real text changes (79 navigation-only)

- Topstep (firm) https://www.topstep.com/: +99 / -99 lines
- MyFundedFutures (firm) https://help.myfundedfutures.com/: +2 / -2 lines
- Take Profit Trader (firm) https://www.takeprofittrader.com/: +45 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +3 / -3 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +14 / -11 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +21 / -23 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +31 / -40 lines
- Legends Trading (firm) https://legendstrading.com/: +12 / -2 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +6 / -8 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +34 / -39 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +3 / -3 lines
- City Traders Imperium (firm) https://citytradersimperium.com/: +2 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +40 / -42 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +40 / -5 lines
- Lighter (docs) https://docs.lighter.xyz/: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +1 / -1 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +3 / -3 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +16 / -19 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +11 / -11 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +1 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +83 / -89 lines
- Trade The Pool (firm) https://tradethepool.com/: +1 / -1 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +3 / -0 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +2 / -2 lines
- fundedprogramfinder (directory) https://fundedprogramfinder.com/futures-prop-firms-list/: +5 / -5 lines
- financemagnates (directory) https://www.financemagnates.com/tag/prop-firms/: +2 / -2 lines
- WSFunded (CFD plan) (firm) https://faq.wsfunded.com/en/articles/8717202-can-i-use-eas-cbots-or-indicators: +1 / -1 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 7

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- aave: Quantum readiness of Aave - 5 questions from an independent researcher https://governance.aave.com/t/quantum-readiness-of-aave-5-questions-from-an-independent-researcher/26827

### Malaysia access / bot-role docs / market-maker programme changes (3)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home
- edgeX docs: changed:  https://edgex-1.gitbook.io/edgeX-documentation

### New Korean KRW listings (#395 forward log) (2)
- bithumb: new KRW listing DGAI (on Hyperliquid: False) — #395 paper short 
- upbit: new KRW listing DIA (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 491
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 899 transfers, COW price 0.10117134900000001, $1,419,791 to 85 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47275.232
- N10 wick paper (#389 S2c): 207 fills since 2026-12-01; mean net -2.89%; paper P&L $122; new today 3
- N10b wick paper (#520 S2c): 170 fills since 2026-12-01; mean net -1.16%
- N10c minute check: 377 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 5 trades; mean net 3.90%
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 13 fills since 2026-12-01; mean net -2.27%
- N14 hourly cascade paper (#569 S2c): 272 trades since 2026-12-01; mean net -1.19%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 23 days logged; 143 subnets today (block 9784398)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1177 fills since 2026-12-01; mean net -3.61%; by venue {'aster': 677, 'extended': 305, 'backpack': 81, 'pacifica': 70, 'dydx': 44}
- N19 #529 on Luno MY (D5): 78 fills since 2026-12-01; mean net 1.00%
- N20 HyperEVM gaps (NF29 S2): window ended 2026-12-20
- N21 Akash GPU (NF41 S2): models 24 today, rows 648
- N22 DEX new-pool bids (NF42): pools known 2990, scored today 20, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 14 logged since start, 2 on Hyperliquid; new today 2
- N12b Upbit frenzy signals (#551): 12 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
