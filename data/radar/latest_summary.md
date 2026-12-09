# Radar summary 2026-12-09

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9209
- S1 reward pools: 1222
- S3 Merkl live: 697
- S4 governance hits: 59
- pages fetched ok: 1885
- pages total: 1932
- candidates surviving to ranking: 72
- of which all five filter parts verified: 17
- near-miss rows total: 28240

## Near-miss by stage/reason (top)

- first_pass / below threshold: 27093
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 297
- quality / DefiLlama outlier flag: 297
- filter / F4 price exposure, needs hedge: 191
- filter / F5 TVL < $1,000,000: 124
- deep / F2 not long-lived: 58
- deep / F1 reward not persistent: 56
- quality / implausible APR > 1000%: 29
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-05): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,714 | 9,609,924 | 25.5 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 6,116 | 16,220,858 | 13.8 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 647 | 1,816,848 | 13.0 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 917 | 3,029,990 | 11.1 | pass | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDC on USD3l/USDC 86% | 1,701 | 5,803,729 | 10.7 | unverified | unverified | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 718 | 2,713,310 | 9.7 | pass | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 533 | 2,151,159 | 9.0 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 331 | 1,370,257 | 8.8 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 455 | 1,960,564 | 8.5 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,571 | 6,917,681 | 8.3 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,311 | 5,856,801 | 8.2 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 9,638 | 43,975,187 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 5,868 | 26,771,652 | 8.0 | unverified | pass | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 241 | 1,150,653 | 7.7 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 432 | 2,073,031 | 7.6 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 229 | 1,125,568 | 7.4 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 654 | 3,228,367 | 7.4 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 205 | 1,022,392 | 7.3 | pass | pass | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 19,338 | 100,832,277 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,096 | 5,767,082 | 6.9 | fail | fail | True | False | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,399 | 12,643,905 | 6.9 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Xlayer | GTUSDCE nan reward tokens ['0xb6ceceab302e2e494895 | 1,782 | 9,495,969 | 6.8 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 382 | 2,073,123 | 6.7 | fail | fail | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 234 | 1,348,085 | 6.3 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 17,721 | 103,515,309 | 6.2 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.29%/yr over 90 d, TVL $1,150,653, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.54%/yr over 90 d, TVL $8,496,679, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.97%/yr over 90 d, TVL $1,960,564, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
- sparkfi.eth: [active] SAEP-27: Update SubProxy Management to Fund stSPK Staking Rewards from SPK Buybacks https://snapshot.org/#/sparkfi.eth/proposal/0xb061c43bda4dcef0fc170b6f9f94d246d3bb24bf811b197d2daf009c86d18664
- grants.ssvnetwork.eth: [active] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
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
- snapshot.dcl.eth: [closed] Add the location 97,56 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xabcc04d620a21e763d4d2a77681aeaf3d16ebfe71cbde875e713c919e447854f
- shapeshiftdao.eth: [closed] SCP-228: Accept and distribute the Zcash retroactive grant for ShapeShift's Zcash work https://snapshot.org/#/shapeshiftdao.eth/proposal/0x8c5cc561d880b798dc82ebd451690237c671d64252f91b0ca2506c393577bec9
- sdcrv-gov.eth: [closed] Kill emissions for ETH+/ETH pool(0x7fb53345f1B21aB5d9510ADB38F7d3590BE6364b) on Ethereum mainnet. https://snapshot.org/#/sdcrv-gov.eth/proposal/0x6f429476abe8eb8b50b082cf22505e3f6be34b917b52d81d53f5d6b363e5be15
- sdcrv-gov.eth: [closed] Add a gauge for the following pool: MET/WETH on Mainnet (Metronome DAO) REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0xc96d84e7a7a9c2ea4ea8659b4ce7b509d3b271577734665dbd6f8aa2fca1e2fd
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswapNG pool: bdUSD/MUSD on Mainnet (Bitcoin Dollar  REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0x531139312e5b87db43061bbcea2b66cb060b7dcae076a35289d26a475373725c
- cowgrants.eth: [closed] Grant Application: CoW BYOS Security Audit https://snapshot.org/#/cowgrants.eth/proposal/0x3357a1a4f928a337883e7fbbe01d2235067c3e7a2a2e4a2696bb9aaebfce9038
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswap-NG pool: DOLA/sinvUSD [ https://snapshot.org/#/sdcrv-gov.eth/proposal/0xb6192d05068cf9ebecb2c52057c267e3f3817a1dda8f89e2db623122c68de76e
- sdcrv-gov.eth: [closed] Update gauge implementations on the stableswap-ng, twocrypto-ng and tricrypto-ng factories and on the https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3c0e84ef6ae492abe2b54aede41e4555ca7907f364aad46f0f613540ecfe7410
- sd-yieldbasis.eth: [closed] 63# Move 2.5M YB to a multisig managing incentives for the YB/crvUSD pair https://snapshot.org/#/sd-yieldbasis.eth/proposal/0xefe4c53029244c091751001b65b884cefc6199cb0ec6a7a2dddb64c5a9f0f97f

## Prop-firm rule/price changes today: 283 pages

- **Topstep** https://www.topstep.com/: $7,500 / $1,629 / $3,000
- **Alpha Futures** https://alpha-futures.com/: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30 / Please tick both boxes to continue.
- **Blue Guardian** https://www.blueguardian.com/: Saving $290.73 Max $937.60
- **Phidias** https://phidiaspropfirm.com/: Yes, with Premium accounts. Most prop firms force you to close all positions before market close. At Phidias, Premium accounts (50K, 100K, 1 / Start Getting Consistent Results.
- **Top One Futures** https://www.toponefutures.com/: Unlimited resets at $35 on Elite Access / Unlimited at $35 / Unlimited at $35
- **Elite Trader Funding** https://elitetraderfunding.com/: 86.6% of graded JINGLE accounts that traded hit $1,000 in our one-day prop trading challenge, and the median winner got there 5.3 minutes af
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,060+ traders
- **The Trading Pit** https://thetradingpit.com/: More than $19 Million Paid to Our Traders. / $19M+
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: $25K Account: Up to 2 Minis or 20 Micros / AquaFunded Futures - Daily Intraday - 1-Step 150K $124.20 / $207.00
- **Goat Funded Futures** https://goatfundedfutures.com/: Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **Funded Futures Network** https://fundedfuturesnetwork.com/: $45.90 / $54.90 / $105.90
- **Traders Launch** https://traderslaunch.com/: $2,942.40 / $1,120 / $603
- **Lucid Trading** https://support.lucidtrading.com/en/articles/16558826-new-live-structure: A trader may be eligible to earn a repeatable bonus based on their Live performance. The Live Bonus is subject to a 90/10 profit split.
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 2 Signature 10K 7 payouts / 3 Signature 20K 7 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $943.20 / $2,400.00 / Account size $25K & $50K
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $464.15 / $464.15 / $464.15
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $464.15 / $464.15 / $464.15
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / No DLL. No consistency rule. No ceiling. / $1,000.00
- **Alpha Futures** https://alpha-futures.com/posts/what-is-a-futures-prop-evaluation: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/terms-and-conditions: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/privacy-policy: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/resources/eod-trailing-drawdown-vs-intraday-drawdown-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firm-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/terms-of-use: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/return-policy: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Blue Guardian** https://www.blueguardian.com/payouts: $46,859 / $46,859 / $46,859
- **FundedNext Futures** https://fundednext.com/terms-of-service: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FundedNext** https://fundednext.com/usa/cfds: $34.99 $49.99 / $34.99 / $34.99
- **Goat Funded Trader** https://goatfundedtrader.com/legal/terms-and-conditions: 4.4  You are prohibited from using any trading strategy or practice that violates the Program Rules established by the Company or the applic / Market prices and other financial data displayed through the Services are used solely for simulation purposes.
- **Goat Funded Trader** https://goatfundedtrader.com/legal/privacy-policy: Welcome to Goat Funded Trader, a trade name of Wishes Tower International Limited (76428795) (the “Company,” “we,” “us,” or “our”). We have 
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,173 per payout. We provide top-notch support and superb trading conditions. Tr / 6h ago $2,000 Perpetual +$160 / 6h ago $200,000 Futures +$7,000
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $4,511 / $3,279 / $988
- **HyroTrader** https://hyrotrader.com/transparency/: $9,981,926 / $1,891,691 / $7,551
- **Goat Funded Futures** https://goatfundedfutures.com/blog/futures-prop-firm-rules: Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **Goat Funded Futures** https://goatfundedfutures.com/refund-policy: Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **Goat Funded Futures** https://goatfundedfutures.com/terms-and-condition: GoatFundedFutures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong publish and distribute content that should be r / These Terms of Use govern access to and the use of the Sites or Services of GoatFundedFutures, a trade name of WITI LIMITED, a company regis
- **Goat Funded Futures** https://goatfundedfutures.com/privacy-policy: To exercise these rights, email [email protected] . We may need to verify your identity first and will respond within one month (or the peri / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **DayTraders** https://daytraders.com/payouts: $800 / $1,500 / $3,500
- **Funded Futures Network** https://fundedfuturesnetwork.com/faq: Max on Nexus: a 50K comes to $54.90. The 250K, our largest, is $198.90. / Steady on Nexus: a 50K comes to $70.20. / Rather run two? Max is 50% off + Buy 1, Get 1 Free on Rithmic, Onyx or DeepCharts: two 50K Max accounts for $91.50. 1 free active account at
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $45.90 / $54.90 / $105.90
- **Traders Launch** https://traderslaunch.com/results: $2,942.40 / $1,120 / $603
- **Topstep** https://help.topstep.com/en/articles/8284108-how-to-identify-the-futures-front-month-contract: Staying Outside the 2% Price Limit Zone
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,000.00 / $825.60 / $2,656.40
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/9558251-permitted-times-to-trade: 2% Price Limit Rule
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 2 Signature 10K 7 payouts / 3 Signature 20K 7 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/15072271-flex-plan-50-000-a-comprehensive-guide: $0 to $1,000: 1 minis or 10 micros / $1,000 to $1,999: 2 minis or 20 micros
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-performance-fee-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/resources/fastest-payout-futures-prop-firms-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/resources/how-do-funded-futures-accounts-work-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/what-is-the-consistency-rule-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/de/posts/what-is-a-futures-prop-evaluation: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/es/posts/what-is-a-futures-prop-evaluation: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/fr/posts/what-is-a-futures-prop-evaluation: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/it/posts/what-is-a-futures-prop-evaluation: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/resources/futures-prop-firm-buffer-vs-drawdown-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/intraday-trailing-drawdown-50k-zero-example: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/futures-prop-firms-with-no-consistency-rule-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/de/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/es/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/fr/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/it/posts/alpha-futures-payout-update-five-business-days-or-less: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/posts/best-futures-prop-firms-2026-a-traders-guide: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/de/posts/futures-prop-firm-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/es/posts/futures-prop-firm-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/fr/posts/futures-prop-firm-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Alpha Futures** https://alpha-futures.com/it/posts/futures-prop-firm-rules-explained-2026: OPS 002 Alpha Daily is open: daily performance fee requests Alpha Daily is open · DAILY $230.30 one-time $230.30
- **Earn2Trade** https://www.earn2trade.com/blog/category/funded-trader-guide/: Quick Answer: The Gauntlet Mini™ is Earn2Trade’s single-step intraday futures evaluation for CME/CBOT/NYMEX/COMEX contracts with no…
- **Elite Trader Funding** https://elitetraderfunding.com/help/what-are-the-elite-funded-account-fees: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/blog/static-drawdown-prop-firms-what-it-means-and-which-offer-it-2026: Ready to trade a static drawdown account? See the Static Drawdown evaluation for sizes, rules, and pricing.
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-dtf-plan-works: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/safety-net-requirements: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/mandatory-30-day-login-policy-for-account-maintenance: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/max-active-elite-sim-funded-accounts: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/elite-account-reset-procedure: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/etf-payout-amounts-by-account-type: Rise Sign Up: Create Your Rise Account for Payouts / Ready to get paid? See how ETF payouts work . / Previous KYC Policy and Registering as a Business Next Rise Sign Up: Create Your Rise Account for Payouts
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-end-of-day-plan-works: Rise Sign Up: Create Your Rise Account for Payouts / Rise Sign Up: Create Your Rise Account for Payouts
- **Goat Funded Trader** https://goatfundedtrader.com/privacy-policy/: Welcome to Goat Funded Trader, a trade name of Wishes Tower International Limited (76428795) (the “Company,” “we,” “us,” or “our”). We have 
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $3,279 / $988 / $2,389
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $4.511 / $3.279 / $988
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $4,511 / $3,279 / $988
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $2,389 / $2,200 / $2,389
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $4,511 / $3,279 / $988
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: How much does an Account Reset cost? (Evaluation & Funded)
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15272556-everything-about-payouts-when-how-how-fast: Once you are eligible for a payout, the Request Payout button will light up. If you are unable to click on it, it is most likely due to not  / ​Yes, make sure that all positions are closed before you request payouts; otherwise, you won't be able to request a payout, or your position
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b / Goat Funded Futures, a trade name of WITI LIMITED (77146639) a company registered in Hong Kong, publish and distribute content that should b
- **AquaFunded Futures** https://aquafunded.com/help: App Trade and track your rewards on mobile Welcome back $108,420 +4.2% today Request reward / ✓ Reward paid $2,450 · 12 min / Disclaimer All content published and distributed by AquaFunded FZCO t/a AquaFunded (“AquaFunded”) located at IFZA Business Park, DDP, Premis

## Page changes today: 173 with real text changes (120 navigation-only)

- Topstep (firm) https://www.topstep.com/: +113 / -113 lines
- MyFundedFutures (firm) https://help.myfundedfutures.com/: +1 / -1 lines
- Alpha Futures (firm) https://alpha-futures.com/: +17 / -123 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +2 / -2 lines
- Phidias (firm) https://phidiaspropfirm.com/: +2 / -4 lines
- Top One Futures (firm) https://www.toponefutures.com/: +34 / -1 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +3 / -3 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +2 / -1 lines
- The5ers (firm) https://the5ers.com/: +6 / -6 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +3 / -0 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -4 lines
- The Trading Pit (firm) https://thetradingpit.com/: +2 / -2 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +44 / -44 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +19 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +63 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +7 / -7 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +9 / -9 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +62 / -80 lines
- Blueberry Futures (firm) https://help.blueberryfutures.com/: +1 / -1 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +4 / -2 lines
- Funded Futures Network (firm) https://fundedfuturesnetwork.com/: +18 / -17 lines
- Traders Launch (firm) https://traderslaunch.com/: +86 / -86 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +25 / -22 lines
- Lucid Trading (firm) https://support.lucidtrading.com/en/articles/16558826-new-live-structure: +4 / -4 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +8 / -8 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +8 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +34 / -16 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 11

### Extreme funding (1)
- FET: funding -394%/yr, open interest $2,044,278 https://app.hyperliquid.xyz/trade/FET

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (3)
- aave: Risk Stewards: Liquidation Parameter Changes on Aave V3 / 2026.12.08 https://governance.aave.com/t/risk-stewards-liquidation-parameter-changes-on-aave-v3-2026-12-08/26713
- sky: Request: liquidate the six LSEV2-SKY-A vaults that are below the 120% Liquidation Ratio https://forum.skyeco.com/t/request-liquidate-the-six-lsev2-sky-a-vaults-that-are-below-the-120-liquidation-ratio/28592
- gnosis: Independent stress reading: GnosisDAO's wstETH-backed USDC loans and core-grant coverage (public data, 8 Dec 2026) https://forum.gnosis.io/t/independent-stress-reading-gnosisdaos-wsteth-backed-usdc-loans-and-core-grant-coverage-public-data-8-dec-2026/12862

### Perp-venue volume surges (1)
- Coincall: new derivatives venue in CoinGecko's list, 24h volume $33,143,520 

### Malaysia access / bot-role docs / market-maker programme changes (3)
- BNM financial consumer alert list: changed:  https://www.bnm.gov.my/financial-consumer-alert-list
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: For AI agents: start with the AI & agents overview, then choose a surface. / Reference (read-only): hosted Orderly MCP at https://orderly.network/docs/home

### New Korean KRW listings (#395 forward log) (2)
- upbit: new KRW listing CLEAR (on Hyperliquid: False) — #395 paper short 
- bithumb: new KRW listing STRN (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 794 transfers, COW price 0.08588652935, $775,957 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $50678.9395083
- N10 wick paper (#389 S2c): 187 fills since 2026-12-01; mean net -3.22%; paper P&L $60; new today 0
- N10b wick paper (#520 S2c): 161 fills since 2026-12-01; mean net -1.68%
- N10c minute check: 348 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 2 fills since 2026-12-01; mean net -8.80%
- N14 hourly cascade paper (#569 S2c): 237 trades since 2026-12-01; mean net -1.55%
- N15 Paradex wick paper (#636): 20 fills since 2026-12-01; mean net 3.27%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 9 days logged; 136 subnets today (block 9685549)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 923 fills since 2026-12-01; mean net -4.05%; by venue {'aster': 506, 'extended': 250, 'backpack': 76, 'pacifica': 48, 'dydx': 43}
- N19 #529 on Luno MY (D5): 72 fills since 2026-12-01; mean net 0.97%
- N20 HyperEVM gaps (NF29 S2): trades logged 32582, HL minutes 7804 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 298
- N22 DEX new-pool bids (NF42): pools known 1698, scored today 9, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 2
- N12b Upbit frenzy signals (#551): 7 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 2 new
- NEW Funded Futures Network: 70% off   https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 50% off   https://fundedfuturesnetwork.com/
