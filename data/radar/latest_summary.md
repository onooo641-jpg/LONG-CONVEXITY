# Radar summary 2026-12-13

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9241
- S1 reward pools: 1226
- S3 Merkl live: 767
- S4 governance hits: 58
- pages fetched ok: 1979
- pages total: 2027
- candidates surviving to ranking: 85
- of which all five filter parts verified: 21
- near-miss rows total: 31341

## Near-miss by stage/reason (top)

- first_pass / below threshold: 30118
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 312
- quality / DefiLlama outlier flag: 307
- filter / F4 price exposure, needs hedge: 195
- filter / F5 TVL < $1,000,000: 137
- deep / F2 not long-lived: 63
- deep / F1 reward not persistent: 60
- quality / implausible APR > 1000%: 40
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 16
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-29): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,727 | 9,628,247 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 946 | 2,073,984 | 16.7 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 6,428 | 17,117,598 | 13.7 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 644 | 1,726,951 | 13.6 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 281 | 1,042,542 | 9.9 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 699 | 2,829,311 | 9.0 | pass | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 532 | 2,165,490 | 9.0 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 325 | 1,359,515 | 8.7 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 685 | 3,033,014 | 8.2 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 500 | 2,235,789 | 8.2 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 16,645 | 75,941,254 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,986 | 50,123,916 | 8.0 | unverified | pass | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 236 | 1,103,200 | 7.8 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 714 | 3,370,413 | 7.7 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Xlayer | GTUSDCE nan reward tokens ['0xb6ceceab302e2e494895 | 3,873 | 19,929,706 | 7.1 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 526 | 2,708,200 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 21,413 | 111,653,858 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 234 | 1,264,728 | 6.8 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 932 | 5,098,944 | 6.7 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 545 | 3,033,678 | 6.6 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,393 | 8,046,126 | 6.3 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 467 | 2,708,201 | 6.3 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | USDC-RLUSD nan reward tokens ['0xd533a949740bb3306 | 2,165 | 13,015,501 | 6.1 | pass | unverified | True | True | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 944 | 5,754,532 | 6.0 | fail | fail | True | True | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 447 | 11,320,939 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.88%/yr over 90 d, TVL $1,103,200, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.52%/yr over 90 d, TVL $8,587,760, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.02%/yr over 90 d, TVL $2,235,789, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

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
- snapshot.dcl.eth: [closed] Add the location 97,56 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xabcc04d620a21e763d4d2a77681aeaf3d16ebfe71cbde875e713c919e447854f
- shapeshiftdao.eth: [closed] SCP-228: Accept and distribute the Zcash retroactive grant for ShapeShift's Zcash work https://snapshot.org/#/shapeshiftdao.eth/proposal/0x8c5cc561d880b798dc82ebd451690237c671d64252f91b0ca2506c393577bec9
- sdcrv-gov.eth: [closed] Kill emissions for ETH+/ETH pool(0x7fb53345f1B21aB5d9510ADB38F7d3590BE6364b) on Ethereum mainnet. https://snapshot.org/#/sdcrv-gov.eth/proposal/0x6f429476abe8eb8b50b082cf22505e3f6be34b917b52d81d53f5d6b363e5be15
- sdcrv-gov.eth: [closed] Add a gauge for the following pool: MET/WETH on Mainnet (Metronome DAO) REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0xc96d84e7a7a9c2ea4ea8659b4ce7b509d3b271577734665dbd6f8aa2fca1e2fd
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswapNG pool: bdUSD/MUSD on Mainnet (Bitcoin Dollar  REPUSH https://snapshot.org/#/sdcrv-gov.eth/proposal/0x531139312e5b87db43061bbcea2b66cb060b7dcae076a35289d26a475373725c

## Prop-firm rule/price changes today: 137 pages

- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,304+ traders
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 27 Offers 0 Announcements 3 Payouts New Discussions 0
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in Hong Kong. Traders rate it 3.7 from 29 re
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ / The Trading Pit Futures is a prop firm based in Liechtenstein, established in February 2022. It offers futures with 1 Step and 2 Steps progr
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: AquaFunded Futures - Instant - Instant 150K $784.70 / AquaFunded Futures - Instant - Instant 25K $214.20 / AquaFunded Futures - Instant - Instant 100K $536.90
- **Traders Launch** https://traderslaunch.com/: $529.70 / $500 / $153.94
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,528.37 / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,206.00 / $1,776.06
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,206.00 / $1,776.06 / $2,780.73
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $2,619.00 / $1,746.00 / $1,746.00
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **E8 Markets** https://e8markets.com/e8-traders-stories: 20h ago $50,000 Classic Markets +$121 / 1d ago $50,000 Classic Markets +$100 / 1d ago $10,000 Perpetual +$103
- **HyroTrader** https://hyrotrader.com/transparency/: $10,041,364 / $1,492 / $520,336
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: b. YOU AUTOMATICALLY LOSE YOUR RIGHT TO WITHDRAW FROM
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/: 1 How Do I Request a Payout?
- **Traders Launch** https://traderslaunch.com/results: $529.70 / $500 / $153.94
- **DayTraders** https://daytraders.com/help/articles/18688023-consistency-rules-for-all-accounts: S2F Consistency
- **MyFundedFutures** https://myfundedfutures.com/coupons: $800.00
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: How do payouts work on 2-Step Bright?
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: How much does an Account Reset cost? (Evaluation & Funded)
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Leading Futures Prop Firm | Get Funded Up to $750K Today

## Page changes today: 90 with real text changes (55 navigation-only)

- FXIFY (firm) https://fxify.com/: +4 / -5 lines
- The5ers (firm) https://the5ers.com/: +5 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +15 / -15 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +3 / -3 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +33 / -33 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +7 / -7 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +4 / -3 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +17 / -17 lines
- Traders Launch (firm) https://traderslaunch.com/: +50 / -50 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +3 / -3 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +1 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +16 / -16 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8229980-navigating-your-dashboard: +0 / -1 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +21 / -21 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +4 / -0 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +40 / -44 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cookie-policy: +18 / -44 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +64 / -64 lines
- Audacity Capital (firm_sub) https://audacitycapital.co.uk/funded-trader-program/: +20 / -20 lines
- HyroTrader (firm_sub) https://hyrotrader.com/transparency/: +15 / -15 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 4

### Extreme funding (1)
- INIT: funding -289%/yr, open interest $2,005,254 https://app.hyperliquid.xyz/trade/INIT

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $250,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 659 transfers, COW price 0.08104850150000001, $1,232,962 to 45 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 2}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47516.53
- N10 wick paper (#389 S2c): 193 fills since 2026-12-01; mean net -3.22%; paper P&L $-226; new today 0
- N10b wick paper (#520 S2c): 162 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 355 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 6 fills since 2026-12-01; mean net -6.07%
- N14 hourly cascade paper (#569 S2c): 241 trades since 2026-12-01; mean net -1.51%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 13 days logged; 138 subnets today (block 9714686)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1014 fills since 2026-12-01; mean net -3.75%; by venue {'aster': 562, 'extended': 268, 'backpack': 77, 'pacifica': 64, 'dydx': 43}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 42022, HL minutes 7800 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 398
- N22 DEX new-pool bids (NF42): pools known 1941, scored today 1, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 9 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
