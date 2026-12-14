# Radar summary 2026-12-14

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9243
- S1 reward pools: 1438
- S3 Merkl live: 771
- S4 governance hits: 62
- pages fetched ok: 1960
- pages total: 2010
- candidates surviving to ranking: 81
- of which all five filter parts verified: 19
- near-miss rows total: 32318

## Near-miss by stage/reason (top)

- first_pass / below threshold: 30904
- quality / DefiLlama outlier flag: 441
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 338
- filter / F4 price exposure, needs hedge: 197
- filter / F5 TVL < $1,000,000: 144
- deep / F2 not long-lived: 67
- deep / F1 reward not persistent: 64
- quality / implausible APR > 1000%: 45
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 17
- gone / disappeared from source (last seen 2026-12-13): 8
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,729 | 9,631,969 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 946 | 2,085,424 | 16.6 | unverified | unverified | True | True | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDT CL1 - dynamic fee reward tokens ['0x9e14 | 1,582 | 4,153,823 | 13.9 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 641 | 1,722,601 | 13.6 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDG-USDC CL1 - dynamic fee reward tokens ['0x436a | 425 | 1,223,604 | 12.7 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 4,993 | 17,023,092 | 10.7 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 273 | 1,023,869 | 9.7 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 679 | 2,835,441 | 8.7 | pass | unverified | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 324 | 1,358,866 | 8.7 | pass | fail | True | False | unverified-onchain |
| aero-slipstream | Arbitrum | USDC-USD₮0 CL10 - dynamic fee reward tokens ['0x43 | 406 | 1,727,446 | 8.6 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 233 | 1,031,336 | 8.2 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 494 | 2,210,566 | 8.1 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 677 | 3,035,340 | 8.1 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,988 | 50,134,889 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 16,648 | 75,957,843 | 8.0 | unverified | pass | True | False | unverified-onchain |
| aero-slipstream | Ethereum | USDC-USDG CL1 - dynamic fee reward tokens ['0x9e14 | 435 | 1,987,803 | 8.0 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 704 | 3,377,703 | 7.6 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 519 | 2,686,184 | 7.0 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 22,397 | 116,783,179 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 915 | 5,058,672 | 6.6 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 533 | 3,036,205 | 6.4 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 456 | 2,685,566 | 6.2 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | USDC-RLUSD nan reward tokens ['0xd533a949740bb3306 | 2,165 | 13,036,485 | 6.1 | pass | unverified | True | True | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 944 | 5,754,587 | 6.0 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,159 | 7,178,352 | 5.9 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.79%/yr over 90 d, TVL $1,031,336, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.51%/yr over 90 d, TVL $8,599,602, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.04%/yr over 90 d, TVL $2,210,566, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- lido-snapshot.eth: [active] 2027 Ecosystem Grant Request (EGG): Executing GOOSE-4 https://snapshot.org/#/lido-snapshot.eth/proposal/0x6b5edfbf6fc7ce76d202a755fa67ffda951ac9079d73a36fb4df89ac5c76c86d
- 1inch.eth: [active] [1IP-108] Aqua Incubator: Reallocate Uncommitted Grant Funds to a Security Audit Pool https://snapshot.org/#/1inch.eth/proposal/0x9fbab1aa2746e4df48678cfb22d51715fb1fa287d1dfe5658e6a57a4e707947e
- snapshot.dcl.eth: [active] Add the location -30,-24 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0x0e9aeb84487520eec76cb176b9b2b1fade3951a8940e790ba7b8ca3c2338e1e5
- concentratordao.eth: [active] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/concentratordao.eth/proposal/0xce9f67d0506c1899ed1ed8d2f6690604087b001e9d574587b06635764aff7329
- sdcrv-gov.eth: [active] Add a gauge for the following pool: fxUSD/crvUSD gauge https://snapshot.org/#/sdcrv-gov.eth/proposal/0x4d1c86c65be31be6932ebbb78630e11d585db68094d25add861e4c514d3ca35a
- plantswap.eth: [active] Proposal to sell Foundation PLANT rewards at a fixed price https://snapshot.org/#/plantswap.eth/proposal/0x02525d8ab67902a0abdf1b71714d1cf1abea4c77923bc519e00a4b42efaea91c
- plantswap.eth: [active] Reallocate CAKE Garden rewards to the PLANT Garden https://snapshot.org/#/plantswap.eth/proposal/0x39e12a165b54ebc5a5330f40530be025e2ee535cceb7bf4ad7f143c1e41a07b7
- plantswap.eth: [active] Concentrate PLANT farm rewards in the PLANT-BNB pool https://snapshot.org/#/plantswap.eth/proposal/0x980ff17b8cf8eafc71153b7be57fbdb44a7c6091dde72fd8ae8221eaa14f4fbb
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
- sdcrv-gov.eth: [closed] Activate USD3/frxUSD LlamaLend V2 on Ethereum: set a 2,500,000 frxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x58180ee0462779cfe2addf37e96f033f6797c5e00b33a0406f23949d01164598
- pantherprotocol.eth: [closed] PIP-45: Activating Internal Transfers, Updating the Token Whitelist and Rewards for the Polygon Zone, https://snapshot.org/#/pantherprotocol.eth/proposal/0x5af096b01a8703c292569e564a17e800c54315b0b2ce1900e6c01ca0d506ef72
- sdcrv-gov.eth: [closed] Add a gauge for the following FXSwap pool on Ethereum mainnet: fynd-pilot wethusdc https://snapshot.org/#/sdcrv-gov.eth/proposal/0xbb27d57f03759035c305a479580c30500d4d3a1c983d675044ce600a1081b28f

## Prop-firm rule/price changes today: 453 pages

- **Topstep** https://www.topstep.com/: $3,034 / $4,500 / $1,629
- **MyFundedFutures** https://myfundedfutures.com/: Christmas promo Get paid up to $100K No daily profit cap on Signature until Dec 31 (ET). Get Signature / Profit cap removed Get paid up to $100K · until Dec 31 / Profit cap removed Get paid up to $100K · until Dec 31
- **Alpha Futures** https://alpha-futures.com/: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **The5ers** https://the5ers.com/: 16י Avg Payout Time
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,378+ traders
- **Audacity Capital** https://audacitycapital.co.uk/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 28 Offers 0 Announcements 3 Payouts New Discussions 0
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 14 Reviews 29 Offers 1 Announcements 2 Payouts New Discussions 0 / Goat Funded Futures - Flex - 1-Step 150K $260.10 / $578.00
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: BrightFunded Futures - BrightCore - 1 Step 150K $253.00 / BrightFunded Futures - BrightCore - 1 Step 100K $187.00 / BrightFunded Futures - BrightCore - 1 Step 50K $104.50
- **Traders Launch** https://traderslaunch.com/: $1,440.30 / $902.02 / $560
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Christmas promo Get paid up to $100K No daily profit cap on Signature until Dec 31 (ET). / Profit cap removed $62.50 $125 / Profit cap removed $62.50 $125
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,487.86 / $463.28
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,740.80 / $450.00 / $1,414.76
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / $6,690.67
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Blue Guardian** https://www.blueguardian.com/payouts: $236.68 / $102.03 / $218.25
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: Earn2Trade provides a pathway to Live funded accounts for traders who demonstrate consistent performance and prudent risk management. Perfor / Copy trading is prohibited on Earn2Trade Evaluations, LiveSim® accounts, and Live accounts. Traders who violate this rule may lose their Eva / Such conduct includes, but is not limited to, the repeated or excessive acquisition or use of Complimentary Accounts through one or more use
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,145 per payout. We provide top-notch support and superb trading conditions. Tr / 36m ago $10,000 Classic Markets +$528 / 1h ago $25,000 Classic Markets +$224
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $1,863 / $2,400 / $1,279
- **HyroTrader** https://hyrotrader.com/transparency/: $10,053,948 / $1,932,393 / $515,338
- **Crypto Fund Trader** https://cryptofundtrader.com/privacy-policy/: �>6Y���F�\�6�U%�uZd�����\�u҃t�=ȰG�0R� ŭf{��z5]�}� �y�B����~�f���.*'f�R$7%�
- **DayTraders** https://daytraders.com/payouts: $500 / $700
- **Traders Launch** https://traderslaunch.com/results: $1,440.30 / $902.02 / $560
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2F Payouts
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: S2F Payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com: Christmas promo Get paid up to $100K No daily profit cap on Signature until Dec 31 (ET). Get Signature / Profit cap removed Get paid up to $100K · until Dec 31 / Profit cap removed Get paid up to $100K · until Dec 31
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $6,690.67
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/13286746-rapid-plan-reserve-program-performance-bonus-structure: –$1,500. The $1,500 deficit is deducted from the Reserve to offset the Live account negative balance. The remaining $3,500 is re-deposited i
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Christmas promo Get paid up to $100K No daily profit cap on Signature until Dec 31 (ET). / Profit cap removed $62.50 $125 / Profit cap removed $62.50 $125
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://help.alpha-futures.com/en/articles/9508585-prohibited-trading-practices: Consistently just opening and closing positions less than 2 minutes to make profits is tick scalping. This is only an issue when it is a cle
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 003 Static is open: static drawdown, no daily loss guard Static is open · STATIC 50% off, from $35 From $35
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426782-1-step-standard-rules: How payouts affect your drawdown: your maximum drawdown does not reset after a payout. It stays at its current level, or at your starting ba
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/8420429-alpha-pro-8-10: The maximum allocation is $400,000, which is shared across all plans.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/11378706-alpha-pro-6: The maximum allocation is $400,000, which is shared across all plans.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/9789907-alpha-swing: The maximum allocation is $400,000, which is shared across all plans.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/10097421-alpha-one-6-10-12: The maximum allocation is $400,000, which is shared across all plans.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/16003693-alpha-direct: The maximum allocation is $400,000, which is shared across all plans.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/10192958-alpha-three: The maximum allocation is $400,000, which is shared across all plans.
- **BrightFunded** https://brightfunded.com/futures: Starting at $71.50 / Starting at $66 / Starting at $71.50
- **Audacity Capital** https://audacitycapital.co.uk/de/terms-and-conditions/: Frühes Weihnachtsangebot — 20% Rabatt Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt
- **Audacity Capital** https://audacitycapital.co.uk/de/prohibited-trading-practices/: Frühes Weihnachtsangebot — 20% Rabatt Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt
- **Audacity Capital** https://audacitycapital.co.uk/de/whistleblower-policy/: Frühes Weihnachtsangebot — 20% Rabatt Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt
- **Audacity Capital** https://audacitycapital.co.uk/de/fake-review-policy/: Frühes Weihnachtsangebot — 20% Rabatt Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $2,400 / $2,400 / $2,400
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $1.863 / $2.400 / $1.279
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: Frühes Weihnachtsangebot — 20% Rabatt Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt / Kode: EARLY Frühes Weihnachtsangebot — 20% Rabatt
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $1,863 / $2,400 / $1,279
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $1,279 / $1,057 / $1,279
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $1,863 / $2,400 / $1,279
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $5K アカウント 20 % OFF / $39 （通常$49） / $10K アカウント 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: $5K 20 % OFF / $39 $49 / $10K 20 % OFF
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921219-accelerated-account-specs-rules-targets: How much does an Account Reset cost? (Evaluation & Funded)
- **Finotive Futures** https://help.finotivefutures.com/en/articles/12-how-long-does-it-take-to-get-my-funded-account: 1-Step Challenge: There is no time limit on the 1-Step Challenge. You move to a Funded Account as soon as you hit the profit target. There i / Flex Challenge: There is no time limit on the Flex Challenge. You move to a Flex Funded Account once you hit the profit target and meet the  / For both challenges, your account must place at least one trade every 15 days to stay active.
- **Finotive Futures** https://help.finotivefutures.com/en/articles/3-how-many-types-of-accounts-do-you-offer: Flex Challenge: pass a single evaluation stage with no daily loss limit, then get funded with no consistency rule and no profit buffer.
- **Finotive Futures** https://help.finotivefutures.com/en/articles/13-maximum-number-of-accounts: You can hold as many evaluation accounts as you like. Funded accounts are limited as follows: / Evaluation accounts: unlimited. There is no cap on the number of 1-Step Challenge or Flex Challenge evaluation accounts you can hold while y / Funded accounts: capped by allocation. Across all funded accounts combined (1-Step Funded, Flex Funded and Instant), your total funded capit
- **FuturesElite** https://faq.futureselite.com/en/articles/17584947-consistency-rules-explained: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17583611-how-futureselite-works: A separate invitation to Live. The usual point at which the Risk Team may invite you is after your fourth consecutive Programme Payment. Whe
- **FuturesElite** https://faq.futureselite.com/en/articles/17585620-live-account-rules-and-costs: Every trader moved to Live goes straight to Express Live (see “ Moving to Live: Express Live, then Real Live on Plus500 ”). The rules below 
- **FuturesElite** https://faq.futureselite.com/en/articles/18571067-express-live-rules-and-faqs: Every trader moved to Live starts on Express Live: rules, payouts, Reserve and the move to Real Live. / Express Live is a demo account and the first step for every trader moved to Live. Trading is simulated. Payouts are real money. For the full / You move to Real Live on Plus500. After at least 4 consecutive payouts on the same Express Live account and at least 15 profitable trading d
- **FuturesElite** https://faq.futureselite.com/en/articles/17585527-the-live-trading-program: Our Risk team decides who moves to Live. It usually happens after the 4th consecutive payout, but it can happen earlier depending on our ris / Every trader moved to Live goes straight to Express Live , a demo account: trading is simulated and payouts are real money. See “ Express Li / After at least 4 consecutive payouts on the same Express Live account and at least 15 profitable trading days , you are moved to a Real Live
- **FuturesElite** https://faq.futureselite.com/en/articles/17585561-live-accounts-loss-floor-cushion-and-reserve: These rules apply to Real Live accounts on Plus500 (with GFF Brokers). Every trader moved to Live goes straight to Express Live and moves to / On Plus500, unlocks begin after 15 profitable live days and $5,000 of total live profit.
- **Goat Funded Futures** https://help.goatfundedfutures.com/drawdown.html: Static accounts don't use a trailing drawdown. Their floor is the starting balance minus the maximum drawdown, and it does not move up with  / It applies in both phases and is a soft breach. On the 25K you can remove it at checkout for 15% more on the price. / 5K: 3%, which is $150
- **Goat Funded Futures** https://help.goatfundedfutures.com/trading-rules.html: All positions must be closed before the end of the trading session. This applies to every account type: EOD, 1-Day-Pass (archived), Instant,
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: For Static accounts, you can request your first payout once you have at least 1 profitable trading day on the funded account. / There are no payout windows. Payouts are daily, and you need at least 1 profitable trading day before you request a payout. / You keep 90% of your profits from your first payout. There is no add-on to buy.
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: 6. Static. One-phase evaluation with a static drawdown that does not trail your profit. 5K / 10K / 25K. / 10% profit target with at least 1 trading day, no time limit and no consistency rule / Daily payouts once funded, after at least 1 profitable trading day. 90% profit split from the first payout, $100 minimum
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Learn how prop futures trading works, from passing an evaluation to receiving a funded account, following trading rules and earning profit p / This guide breaks down exactly how futures prop firms operate. You will get to understand every common prop firm evaluation format, earning  / Split between trader and firm, typically 50-100%
- **Traders Launch** https://traderslaunch.com/crypto: 5x leverage on BTC, ETH, SOL, XRP . At least 1 trade in any 7 days; holding an open position does not count. Drawdown resets daily at 4:00pm / 5x leverage on BTC, ETH, SOL, XRP . At least 1 trade in any 7 days; holding an open position does not count. Drawdown resets daily at 4:00pm / 5x leverage on BTC, ETH, SOL, XRP . At least 1 trade in any 7 days; holding an open position does not count. Drawdown resets daily at 4:00pm

## Page changes today: 259 with real text changes (204 navigation-only)

- Topstep (firm) https://www.topstep.com/: +108 / -108 lines
- MyFundedFutures (firm) https://myfundedfutures.com/: +21 / -0 lines
- Tradeify (firm) https://tradeify.co/: +3 / -2 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Alpha Futures (firm) https://help.alpha-futures.com/: +1 / -1 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +1 / -0 lines
- FundedNext (firm) https://fundednext.com/: +5 / -4 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +3 / -3 lines
- The5ers (firm) https://the5ers.com/: +34 / -34 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +8 / -13 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +29 / -25 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +145 / -146 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +0 / -1 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +0 / -1 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +8 / -9 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +17 / -18 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +0 / -1 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +5 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -3 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -4 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +12 / -16 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +4 / -5 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -3 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -3 lines
- FuturesElite (firm) https://faq.futureselite.com/: +1 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +68 / -80 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +6 / -6 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684752-s2f-payouts: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +0 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +17 / -17 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Extreme funding (1)
- ATOM: funding -102%/yr, open interest $2,457,563 https://app.hyperliquid.xyz/trade/ATOM

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- lido: Sandgrain retroactive grant — Lido Lend vault-health & withdrawal-freeze public monitor (already live) https://research.lido.fi/t/sandgrain-retroactive-grant-lido-lend-vault-health-withdrawal-freeze-public-monitor-already-live/12306
- lido: LEGO Grant Proposal: tz-eth-signer, an Arm TrustZone / OP-TEE + eMMC RPMB Ethereum validator signer https://research.lido.fi/t/lego-grant-proposal-tz-eth-signer-an-arm-trustzone-op-tee-emmc-rpmb-ethereum-validator-signer/12304

### Malaysia access / bot-role docs / market-maker programme changes (2)
- 1inch Fusion resolvers: changed: Updated over 2 weeks ago https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 659 transfers, COW price 0.0809433, $1,231,361 to 45 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 145, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $46515.24
- N10 wick paper (#389 S2c): 193 fills since 2026-12-01; mean net -3.22%; paper P&L $-226; new today 0
- N10b wick paper (#520 S2c): 162 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 355 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 7 fills since 2026-12-01; mean net -5.30%
- N14 hourly cascade paper (#569 S2c): 245 trades since 2026-12-01; mean net -1.52%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 14 days logged; 139 subnets today (block 9722282)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1027 fills since 2026-12-01; mean net -3.71%; by venue {'aster': 569, 'extended': 269, 'backpack': 77, 'pacifica': 69, 'dydx': 43}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 44604, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 423
- N22 DEX new-pool bids (NF42): pools known 2001, scored today 10, fills today 0
- N23 SC alert watch: 2 watch-term matches; new this check 0
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 10 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
