# Radar summary 2026-12-07

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9196
- S1 reward pools: 1227
- S3 Merkl live: 698
- S4 governance hits: 59
- pages fetched ok: 1891
- pages total: 1939
- candidates surviving to ranking: 74
- of which all five filter parts verified: 17
- near-miss rows total: 26780

## Near-miss by stage/reason (top)

- first_pass / below threshold: 25660
- quality / DefiLlama outlier flag: 295
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 293
- filter / F4 price exposure, needs hedge: 190
- filter / F5 TVL < $1,000,000: 120
- deep / F2 not long-lived: 55
- deep / F1 reward not persistent: 53
- quality / implausible APR > 1000%: 29
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-05): 5
- gone / disappeared from source (last seen 2026-11-26): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 7,601 | 15,435,000 | 18.0 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 826 | 1,763,470 | 17.1 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 4,470 | 9,600,517 | 17.0 | fail | fail | True | True | unverified-onchain |
| morpho | Ethereum | LEND Supply USDC on USD3l/USDC 86% | 1,352 | 3,289,136 | 15.0 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 917 | 3,023,768 | 11.1 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 708 | 2,763,923 | 9.3 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 483 | 1,889,224 | 9.3 | pass | pass | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 529 | 2,124,589 | 9.1 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,754 | 7,056,248 | 9.1 | fail | fail | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 339 | 1,406,313 | 8.8 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,198 | 4,996,955 | 8.7 | fail | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,132 | 5,037,006 | 8.2 | unverified | unverified | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 10,483 | 47,826,563 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 979 | 4,466,590 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 432 | 2,014,218 | 7.8 | fail | fail | True | True | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,272 | 6,096,690 | 7.6 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,290 | 6,187,441 | 7.6 | pass | pass | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 233 | 1,125,637 | 7.6 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 648 | 3,234,396 | 7.3 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 231 | 1,202,008 | 7.0 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 386 | 2,014,305 | 7.0 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 19,177 | 99,996,510 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 207 | 1,094,406 | 6.9 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 461 | 2,532,736 | 6.6 | unverified | pass | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 232 | 1,309,803 | 6.5 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.93%/yr over 90 d, TVL $1,335,144, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.40%/yr over 90 d, TVL $1,125,637, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.95%/yr over 90 d, TVL $1,889,224, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- grants.ssvnetwork.eth: [active] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [active] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [active] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [active] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [active] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7
- sdcrv-gov.eth: [closed] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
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
- assangedao.eth: [closed] AIP-22: Perpetual Fund grants, paid in $JUSTICE https://snapshot.org/#/assangedao.eth/proposal/0x08acb047d8f67bdfd35ba35df1b501238f8440f2cf2b72a76be2d2d3b42a8fa5
- sdfxn.eth: [closed] Gauge vote FXN - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xe7837bf1209b388558d4e2beed0160f73cde4fad79a7fe4012849c93195614b3

## Prop-firm rule/price changes today: 468 pages

- **Goat Funded Trader** https://goatfundedtrader.com/: $99 / $478.00
- **E8 Markets** https://e8markets.com/: Average First Payout $5,838 / $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,007+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures - Goat Daily - 1-Step 150K $183.20 / $458.00 / Goat Funded Futures - Goat Daily - 1-Step 100K $127.20
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: BrightFunded Futures - BrightCore - 1 Step 150K $276.00 / $460.00 / BrightFunded Futures - BrightCore - 1 Step 100K $204.00
- **Goat Funded Futures** https://goatfundedfutures.com/: Goat Funded Futures gives futures traders access to evaluation and instant funding plans, with up to $750K in simulated funding. / Rewards in 2 Days or Extra $500 / $67
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 5K 4 payouts / 2 Signature 10K 2 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,588.34
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,973.70 / $1,969.20 / $1,973.70
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,973.70 / $1,969.20 / $1,973.70
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $4,310.40 / $5,590.40
- **Blue Guardian** https://www.blueguardian.com/payouts: $970.00 / $970.00 / $194.59
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,180 per payout. We provide top-notch support and superb trading conditions. Tr / 15m ago $10,000 Classic Markets +$180 / 1h ago $200,000 Classic Markets +$8,788
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,838
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $5,760 / $940 / $1,120
- **HyroTrader** https://hyrotrader.com/transparency/: $9,934,445 / $1,868,510 / $1,505
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: b. YOU AUTOMATICALLY LOSE YOUR RIGHT TO WITHDRAW FROM
- **DayTraders** https://daytraders.com/payouts: $2,000 / $2,000 / $2,000
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $4,310.40
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: The rule covers every payment you make to us, including resets, add-ons, Pay Later payments and the GOAT Trade Copier. We check the name on  / We check when you pass your evaluation and again when you request a payout. Instant accounts have no evaluation, so the check happens when y / The account bought with that payment is breached and closed. The fee isn't refunded, and any profit or pending payout on that account isn't 
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $825 / $825 / $2,850
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $5.760 / $940 / $1.120
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $5,760 / $940 / $1,120
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $5,760 / $1,120 / $5,760
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $5,760 / $940 / $1,120
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12921623-max-contracts-by-account-size: Accelerated Account Specs: Rules & Targets
- **FuturesElite** https://faq.futureselite.com/en/articles/17585756-using-cards: Elite drawdown, daily loss limit and contracts
- **Goat Funded Futures** https://help.goatfundedfutures.com/flex-challenge.html: Two resets are available per challenge. You can hold up to 5 funded accounts in total across all plans. If your account has the daily loss l
- **Goat Funded Futures** https://help.goatfundedfutures.com/eod-challenge.html: Two resets are available per challenge. You can hold up to 5 funded accounts in total across all plans. The None consistency option costs ex
- **Goat Funded Futures** https://help.goatfundedfutures.com/1-day-pass.html: Two resets are available per challenge. You can hold up to 5 funded accounts in total across all plans.
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: This includes moving between Flex and GOAT Daily. You can hold both at the same time, within the 5 funded accounts you can hold in total acr
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Leading Futures Prop Firm | Get Funded Up to $750K Today

## Page changes today: 397 with real text changes (78 navigation-only)

- FTMO (firm) https://ftmo.com/en/: +1 / -0 lines
- FTMO (firm) https://ftmo.com/en/faq/: +1 / -0 lines
- FXIFY (firm) https://fxify.com/: +4 / -5 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +19 / -14 lines
- The5ers (firm) https://the5ers.com/: +5 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +88 / -54 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +167 / -160 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +5 / -5 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +7 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +34 / -14 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +27 / -11 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +35 / -33 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +7 / -7 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +9 / -9 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +9 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +21 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +8 / -8 lines
- Tradeify (firm_sub) https://tradeify.co/post/funded-trading-account: +2 / -3 lines
- Tradeify (firm_sub) https://tradeify.co/post/futures-trading-strategies-pass-prop-evaluations: +2 / -2 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +25 / -25 lines
- Earn2Trade (firm_sub) https://www.earn2trade.com/purchase: +1 / -1 lines
- FundedNext Futures (firm_sub) https://fundednext.com/terms-of-service: +45 / -37 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +45 / -40 lines
- FundedNext Futures (firm_sub) https://fundednext.com/aml-policy: +45 / -26 lines
- FTMO (firm_sub) https://ftmo.com/en/trading-objectives/: +1 / -0 lines
- FTMO (firm_sub) https://ftmo.com/en/futures/trading-objectives-and-rules/: +1 / -0 lines
- FTMO (firm_sub) https://ftmo.com/en/terms-and-policies/: +1 / -0 lines
- FTMO (firm_sub) https://ftmo.com/en/privacy-policy/: +1 / -0 lines
- FTMO (firm_sub) https://ftmo.com/en/faq/how-to-start/: +1 / -0 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 5

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- cow: Grant Application - cow-quote-kit: Open-Source Quote Request Builder and Validator for CoW Protocol https://forum.cow.fi/t/grant-application-cow-quote-kit-open-source-quote-request-builder-and-validator-for-cow-protocol/3843
- celo: AbaPay: results from our Prezenti Frontier grant (agents paying real bills on Celo) https://forum.celo.org/t/abapay-results-from-our-prezenti-frontier-grant-agents-paying-real-bills-on-celo/14404

### Perp-venue volume surges (1)
- Gate DEX: 24h volume $24,579,801, 2.2x the level 7+ days ago 

### New Korean KRW listings (#395 forward log) (1)
- bithumb: new KRW listing FHE (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 476
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 624 transfers, COW price 0.084745304, $667,610 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47310.7
- N10 wick paper (#389 S2c): 186 fills since 2026-12-01; mean net -3.28%; paper P&L $-56; new today 1
- N10b wick paper (#520 S2c): 161 fills since 2026-12-01; mean net -1.68%
- N10c minute check: 347 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 2 fills since 2026-12-01; mean net -8.80%
- N14 hourly cascade paper (#569 S2c): 236 trades since 2026-12-01; mean net -1.67%
- N15 Paradex wick paper (#636): 18 fills since 2026-12-01; mean net 2.97%; paper P&L $-104
- N16 dTAO snapshots (#627/#626): 7 days logged; 135 subnets today (block 9670121)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 880 fills since 2026-12-01; mean net -4.16%; by venue {'aster': 482, 'extended': 243, 'backpack': 74, 'dydx': 43, 'pacifica': 38}
- N19 #529 on Luno MY (D5): 68 fills since 2026-12-01; mean net 0.75%
- N20 HyperEVM gaps (NF29 S2): trades logged 27730, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 246
- N22 DEX new-pool bids (NF42): pools known 1338, scored today 27, fills today 1
- N23 SC alert watch: 2 watch-term matches; new this check 0
- N12 Korea listings (#395): 6 logged since start, 0 on Hyperliquid; new today 1
- N12b Upbit frenzy signals (#551): 5 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 10 on pages today, 5 new
- NEW Funded Futures Network: 50% off   https://fundedfuturesnetwork.com/
- NEW Topstep: 50% off  until December 31, 2026 https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions
- NEW Funded Futures Network: 60% off code NEXUS  https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 60% off   https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 60% off   https://fundedfuturesnetwork.com/
