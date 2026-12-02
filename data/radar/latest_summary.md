# Radar summary 2026-12-02

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9152
- S1 reward pools: 1250
- S3 Merkl live: 668
- S4 governance hits: 58
- pages fetched ok: 1801
- pages total: 1852
- candidates surviving to ranking: 80
- of which all five filter parts verified: 16
- near-miss rows total: 23093

## Near-miss by stage/reason (top)

- first_pass / below threshold: 22057
- quality / DefiLlama outlier flag: 291
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 273
- filter / F4 price exposure, needs hedge: 180
- filter / F5 TVL < $1,000,000: 108
- deep / F2 not long-lived: 51
- deep / F1 reward not persistent: 49
- quality / implausible APR > 1000%: 24
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 12
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-26): 5
- gone / disappeared from source (last seen 2026-11-29): 5
- gone / disappeared from source (last seen 2026-11-22): 5
- filter / F3 single pool/venue on one chain (no reused setup): 4

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 987 | 1,547,847 | 23.3 | fail | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 11,545 | 18,886,654 | 22.3 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,695 | 4,730,003 | 20.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,825 | 14,307,014 | 20.0 | pass | pass | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,631 | 3,964,112 | 15.0 | unverified | unverified | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 827 | 2,273,571 | 13.3 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 834 | 3,108,816 | 9.8 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,009 | 7,698,059 | 9.5 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 450 | 1,768,788 | 9.3 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 925 | 3,686,074 | 9.2 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 946 | 3,833,458 | 9.0 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 272 | 1,230,610 | 8.1 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 4,811 | 21,952,105 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,077 | 59,662,043 | 8.0 | unverified | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 294 | 1,350,353 | 8.0 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 875 | 4,025,814 | 7.9 | pass | fail | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 16,795 | 79,384,251 | 7.7 | fail | fail | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 330 | 1,567,459 | 7.7 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 569 | 2,771,774 | 7.5 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 259 | 1,271,289 | 7.4 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 773 | 3,826,467 | 7.4 | fail | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 333 | 1,675,871 | 7.2 | fail | fail | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,356 | 6,981,484 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,876 | 98,424,061 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 498 | 2,646,608 | 6.9 | fail | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.29%/yr over 90 d, TVL $1,271,289, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.56%/yr over 90 d, TVL $8,361,847, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- curve-dex (Ethereum) PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 6.79%/yr over 90 d, TVL $1,230,610, pool 227d976d-035c-4be3-83a9-70a6135f9c18

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xf4be48fa2db26bd0c656c46ffa1bbf9dc016375d450e2ebfb03958a19b38aca0
- sdcrv-gov.eth: [active] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xac477220192616147c2bf87b66e023e407887753147ad4fe077ec1a548e1c2d1
- sdcrv-gov.eth: [active] Kill emissions for the following pools on Ethereum mainnet: sDUSDfrxUSD (0x6cfD300bF4e3F879ba0C33c800 https://snapshot.org/#/sdcrv-gov.eth/proposal/0x90ee86ed0a94c31616b81867433ff7fd5f8de8300aaecc992fd29222ddd1d46f
- sdcrv-gov.eth: [active] Activate fxSAVE/fxUSD LlamaLend V2 on Ethereum: set a 3,000,000 fxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3ee038ea3b9cf25d29c1e0c8562dc5d891ae5e68800dec97bb8221360ecf81be
- sdcrv-gov.eth: [active] Activate USD3/frxUSD LlamaLend V2 on Ethereum: set a 2,500,000 frxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x58180ee0462779cfe2addf37e96f033f6797c5e00b33a0406f23949d01164598
- pantherprotocol.eth: [closed] PIP-45: Activating Internal Transfers, Updating the Token Whitelist and Rewards for the Polygon Zone, https://snapshot.org/#/pantherprotocol.eth/proposal/0x5af096b01a8703c292569e564a17e800c54315b0b2ce1900e6c01ca0d506ef72
- sdcrv-gov.eth: [closed] Add a gauge for the following FXSwap pool on Ethereum mainnet: fynd-pilot wethusdc https://snapshot.org/#/sdcrv-gov.eth/proposal/0xbb27d57f03759035c305a479580c30500d4d3a1c983d675044ce600a1081b28f
- snapshot.dcl.eth: [active] Add the location 97,56 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xabcc04d620a21e763d4d2a77681aeaf3d16ebfe71cbde875e713c919e447854f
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
- sd-yieldbasis.eth: [closed] Gauge vote YB - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x679ea0bfa594140cce624fc024d59bee527a490cc127fbb5f4f7716c8f69079d
- sdfxs.eth: [closed] Gauge vote FXS - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x0d32c129ceea51c12bacf857463bffd1156e01b90d5a42e1e6348c98744ee92c
- sdcrv.eth: [closed] Gauge vote CRV - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x7e22fd01421f9e4f05cb7ba6242486c1cb236aafa613fddf1cce3c3b7e4e3212
- beets-gauges.eth: [closed] Beets Sonic gauge vote (Round 49) https://snapshot.org/#/beets-gauges.eth/proposal/0xced87b2fc253636be39f3e2fc71e1324fd9b78ee4cb69f833cbc1cc6cd53342f
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswapNG pool: bdUSD/MUSD on Mainnet (Bitcoin Dollar https://snapshot.org/#/sdcrv-gov.eth/proposal/0x778b833a3ff714352912879d80f4b31fc23dcb97bf60aee042621bbdede1b36a
- 1inch.eth: [closed] 1INCH Governance Proposal: Restore Staking Rewards or Eliminate Early Withdrawal Penalties https://snapshot.org/#/1inch.eth/proposal/0x605afa47aecb562f3139738e674f4017ed1ab795c5eac4cadd5ac3376a2dd507
- sdcrv-gov.eth: [closed] Add the MET/WETH pool on Ethereum to the Curve Gauge Controller https://snapshot.org/#/sdcrv-gov.eth/proposal/0xf4b5267569df45f46d2155cea7809cfc27da508d44081fd327cca91c3d01a756

## Prop-firm rule/price changes today: 199 pages

- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $400.00 / $480.80 / Builder Plan — Easiest Path to Live Capital | My Funded Futures Account size $25K & $50K
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / $1,636.20
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,636.20 / $1,973.70 / $1,773.90
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,746.00 / $1,746.00 / $1,746.00
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/blog/is-elite-trader-funding-sim-funded-the-truth-about-our-funding-model: Elite Trader Funding uses sim-funded accounts as a structured progression path to real market capital. After passing an evaluation with no t
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $25,000 Classic Markets +$282 / 12h ago $50,000 Classic Markets +$480 / 13h ago $2,000 Perpetual +$100
- **HyroTrader** https://hyrotrader.com/transparency/: $9,804,047 / $1,805,941 / $1,514
- **Topstep** https://help.topstep.com/en/articles/18515544-topstep-limited-products: Just like regular Trading Combines, you can purchase the $500K Trading Combine, but you cannot activate an Express Funded Account if you hav
- **MyFundedFutures** https://myfundedfutures.com/coupons: $806.35 / $2,752.18 / $2,624.00
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: Applies to: CFD Instant Standard account rules CFD Instant Standard: no evaluation, 3% daily loss, 6% trailing drawdown, Guardian Shield, 20
- **FundedNext Futures** https://fundednext.com/usa/cfds: $34.99 $49.99 / $34.99 / $34.99
- **FuturesElite** https://faq.futureselite.com/en/articles/17586011-credits-and-pack-rules: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17585756-using-cards: Elite drawdown, daily loss limit and contracts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures Legal
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: Account size $25K & $50K
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,746.00 / $1,746.00 / $1,746.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 13h ago $25,000 Classic Markets +$282 / 13h ago $50,000 Classic Markets +$480 / 14h ago $100,000 Classic Markets +$1,550
- **HyroTrader** https://hyrotrader.com/transparency/: 5 hours ago Solana 4WsQ2i…ve5K1m $34.00 Solscan / 5 hours ago Solana P49tzU…ZQ3emU $52.79 Solscan / 5 hours ago Solana 4TVVfq…GDfsQw $220.00 Solscan
- **DayTraders** https://daytraders.com/payouts: $3,000 / $3,000 / $3,000
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / Signature: Payouts Anytime | MyFundedFutures
- **E8 Markets** https://e8markets.com/: Average First Payout $5,834
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / $1,280.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,538.93 / $450.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on).
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / No DLL. No consistency rule. No ceiling. / $5,248.00
- **Blue Guardian** https://www.blueguardian.com/payouts: $156.75 / $104.56 / $146.76
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,194 per payout. We provide top-notch support and superb trading conditions. Tr / 2h ago $25,000 Classic Markets +$990 / 8h ago $2,000 Perpetual +$127
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,834
- **HyroTrader** https://hyrotrader.com/transparency/: 8 hours ago Solana 3S4Ax9…fZgMXF $1,397.18 Solscan / 8 hours ago Solana 3d1Kfx…z5vhWr $1,084.05 Solscan / 8 hours ago Solana 3djcjE…8ikktB $1,488.97 Solscan
- **Topstep** https://help.topstep.com/en/articles/8284211-economic-releases: Rapid price movement and low liquidity make it hard to fill orders at your expected price. The bigger the release, the more pronounced the s
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $5,248.00
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/16596406-understanding-the-difference-between-account-resets-and-renewals: Flex Plan - $25,000 / A Comprehensive Guide / Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12011241-hedging-what-you-should-know: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $25,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / Signature: Payouts Anytime | MyFundedFutures
- **FundedNext Futures** https://fundednext.com/usa/cfds: $34.99 $49.99 / $34.99 / $34.99

## Page changes today: 116 with real text changes (101 navigation-only)

- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +1 / -1 lines
- E8 Markets (firm) https://e8markets.com/: +42 / -42 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +1 / -1 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +9 / -9 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +8 / -1 lines
- Ethena (docs) https://docs.ethena.fi/: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +4 / -3 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +9 / -9 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +13 / -13 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +1 / -1 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +26 / -26 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +4 / -0 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +44 / -40 lines
- Elite Trader Funding (firm_sub) https://elitetraderfunding.com/blog/is-elite-trader-funding-sim-funded-the-truth-about-our-funding-model: +1 / -1 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +54 / -54 lines
- HyroTrader (firm_sub) https://hyrotrader.com/transparency/: +17 / -17 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17684729-eod-evaluation: +0 / -1 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17704092-contract-limits: +1 / -0 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17684709-static-evaluation: +1 / -0 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17684724-static-drawdown: +0 / -1 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17704079-supported-platforms: +0 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/18515544-topstep-limited-products: +3 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/coupons: +6 / -6 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/faq/collections/19810140-cfd-plans: +1 / -1 lines
- FundedNext Futures (firm_sub) https://fundednext.com/usa/cfds: +6 / -1 lines
- FuturesElite (firm_sub) https://faq.futureselite.com/en/articles/17586011-credits-and-pack-rules: +1 / -0 lines
- FuturesElite (firm_sub) https://faq.futureselite.com/en/articles/17585756-using-cards: +1 / -0 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/17704132-plan-comparison-overview: +1 / -0 lines
- DayTraders (firm_sub) https://daytraders.com/help/articles/9859743-how-to-navigate-the-affiliate-page: +1 / -0 lines
- DayTraders (firm_sub) https://help.daytraders.com/help/articles/17704079-supported-platforms: +0 / -1 lines
- E8 Markets (firm) https://e8markets.com/: +40 / -40 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +3 / -3 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Stablecoin depegs (1)
- USDPT: Western Union USDPT at $0.9771, circulating $19,136,776 https://defillama.com/stablecoin/western%20union%20usdpt

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- lido: LEGO Grant Proposal: DVTEE https://research.lido.fi/t/lego-grant-proposal-dvtee/12251

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/

### New Korean KRW listings (#395 forward log) (1)
- bithumb: new KRW listing BLESS (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 475
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 571 transfers, COW price 0.0997, $749,124 to 50 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $60032.294696
- N10 wick paper (#389 S2c): 1 fills since 2026-12-01; mean net 17.10%; paper P&L $101; new today 0
- N10b wick paper (#520 S2c): 1 fills since 2026-12-01; mean net 14.92%
- N10c minute check: 2 fills checked; minute-confirmed with >= 10x size below bid: 100% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 3 trades since 2026-12-01; mean net 3.75%
- N15 Paradex wick paper (#636): 0 fills since 2026-12-01 (66 Paradex perps)
- N16 dTAO snapshots (#627/#626): 2 days logged (today already done)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 18 fills since 2026-12-01; mean net 11.55%; by venue {'aster': 11, 'extended': 7}
- N19 #529 on Luno MY (D5): 0 fills since 2026-12-01 (53 MYR pairs)
- N20 HyperEVM gaps (NF29 S2): trades logged 15166, HL minutes 7802 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 112
- N22 DEX new-pool bids (NF42): pools known 995, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 2 logged since start, 0 on Hyperliquid; new today 1
- N12b Upbit frenzy signals (#551): 4 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 9 on pages today, 4 new
- NEW Funded Futures Network: 70% off code NEXUS  https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 70% off code NEXUS  https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 70% off   https://fundedfuturesnetwork.com/
- NEW Funded Futures Network: 70% off   https://fundedfuturesnetwork.com/
