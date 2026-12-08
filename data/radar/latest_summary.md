# Radar summary 2026-12-08

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9207
- S1 reward pools: 1221
- S3 Merkl live: 657
- S4 governance hits: 59
- pages fetched ok: 1888
- pages total: 1935
- candidates surviving to ranking: 77
- of which all five filter parts verified: 17
- near-miss rows total: 27480

## Near-miss by stage/reason (top)

- first_pass / below threshold: 26343
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 297
- quality / DefiLlama outlier flag: 297
- filter / F4 price exposure, needs hedge: 190
- filter / F5 TVL < $1,000,000: 124
- deep / F2 not long-lived: 57
- deep / F1 reward not persistent: 55
- quality / implausible APR > 1000%: 29
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-22): 5
- gone / disappeared from source (last seen 2026-11-26): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,710 | 9,604,636 | 25.5 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 7,827 | 15,903,688 | 18.0 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 834 | 1,768,966 | 17.2 | pass | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDC on USD3l/USDC 86% | 1,701 | 5,528,952 | 11.2 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 918 | 3,028,742 | 11.1 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 720 | 2,715,771 | 9.7 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 494 | 1,926,985 | 9.4 | pass | pass | True | True | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 532 | 2,115,077 | 9.2 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 329 | 1,406,313 | 8.5 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,711 | 7,338,891 | 8.5 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 241 | 1,094,341 | 8.0 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 10,524 | 48,017,947 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 1,922 | 8,768,103 | 8.0 | unverified | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,310 | 6,011,927 | 8.0 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,130 | 5,258,342 | 7.8 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 442 | 2,072,435 | 7.8 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 236 | 1,111,565 | 7.8 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 212 | 1,009,762 | 7.7 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 668 | 3,231,323 | 7.5 | pass | fail | True | False | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,347 | 11,800,857 | 7.3 | pass | fail | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,177 | 5,964,977 | 7.2 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 19,180 | 100,011,988 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 396 | 2,072,634 | 7.0 | fail | fail | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 233 | 1,369,457 | 6.2 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 16,187 | 96,704,905 | 6.1 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.91%/yr over 90 d, TVL $1,302,549, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.35%/yr over 90 d, TVL $1,094,341, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.96%/yr over 90 d, TVL $1,926,985, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
- sparkfi.eth: [active] SAEP-27: Update SubProxy Management to Fund stSPK Staking Rewards from SPK Buybacks https://snapshot.org/#/sparkfi.eth/proposal/0xb061c43bda4dcef0fc170b6f9f94d246d3bb24bf811b197d2daf009c86d18664
- grants.ssvnetwork.eth: [active] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [active] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [active] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [active] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [active] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7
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

## Prop-firm rule/price changes today: 344 pages

- **Topstep** https://www.topstep.com/: $430 / $3,000 / $3,000
- **Blue Guardian** https://www.blueguardian.com/: $2,566.67 / $1,213.33 / $726.83
- **Top One Futures** https://www.toponefutures.com/: $1,500 / $750 / $1,000
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $32M+ paid to traders as of Nov 2026. Plans currently from $8.95 a month on TruTik with code FFONE. / Get funded from $8.95 See how it works / Up to 95% off, with sale prices on TruTik, WealthCharts and Tradovate.
- **The5ers** https://the5ers.com/: 16י Avg Payout Time
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,010+ traders
- **BrightFunded** https://brightfunded.com/: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: AquaFunded Futures - Instant - Instant 150K $672.60 / $1,121.00 / AquaFunded Futures - Instant - Instant 25K $183.60
- **Funded Futures Network** https://fundedfuturesnetwork.com/: Max on Nexus: a 50K comes to $73.20. The 250K, our largest, is $265.20. / Steady on Nexus: a 50K comes to $93.60.
- **Traders Launch** https://traderslaunch.com/: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / Real paid payouts from the last 30 days, biggest first. / Largest Payout Shown $5,049.02
- **The5ers Futures** https://the5ers.com/futures/: $97 / $83 Winter Sale / $57
- **Topstep** https://help.topstep.com/en/articles/15520357-topstep-labs: No hard cap on the number of Payouts. Our Live Team decides on Live call-ups at its discretion. / Yes. Each Launchpad Challenge is eligible for 2 free Resets. The Reset applies to the Challenge Round only. There are no Resets in the Payou / No hard cap on the number of Payouts. Our Live Team decides on Live call-ups at its discretion.
- **Topstep** https://help.topstep.com/en/articles/8284215-express-funded-account-parameters: That's the goal — the call-up. The Live Team is watching your tape. Keep trading consistently and let your performance make the case. Learn 
- **Topstep** https://help.topstep.com/en/articles/8284099-topstep-program-overview: Topstep’s prop firm capital. Called up by the Live Team after consistent XFA performance.
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 1 Signature 5K 8 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / $400.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $454.87 / $2,026.80 / $481.50
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU No DLL. No consistency rule. No ceiling. / $5,118.88 / $4,630.88
- **Blue Guardian** https://www.blueguardian.com/payouts: $420.50 / $416.37 / $498.83
- **Earn2Trade** https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: How Funded Trading Accounts Work (2026 Rules & Payouts) / TL;DR: A funded futures trading account lets you pass a rules-based evaluation and withdraw a share of profits without risking personal brok / Earn2Trade Program (2026) Pricing Daily Loss Limit Activation Fee Funded Profit Split
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **Breakout** https://www.breakoutprop.com/article/mastering-drawdown-a-guide-to-equity-limits-at-breakout/: November on Breakout: a record $12.08M paid to traders, 9,700+ payouts, 16 traders paid $100K+, and a top 20 where all cleared six figures i
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,178 per payout. We provide top-notch support and superb trading conditions. Tr / 12h ago $10,000 Classic Markets +$107 / 17h ago $5,000 Perpetual +$108
- **Fintokei** https://support.fintokei.com/en/articles/6538884-how-and-how-often-can-i-withdraw-my-performance-rewards-and-what-is-the-minimum-amount: You can withdraw performance rewards you make on a virtually funded SwiftTrader account if you achieved Minimum profit for payout calculated
- **BrightFunded** https://brightfunded.com/payouts: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** https://brightfunded.com/terms-and-conditions: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** https://brightfunded.com/privacy-policy: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** http://www.brightfunded.com/: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **HyroTrader** https://hyrotrader.com/transparency/: $9,958,992 / $1,879,958 / $1,502
- **Crypto Fund Trader** https://cryptofundtrader.com/faq: Traders who meet the program requirements may qualify for a simulated funded account with up to $300,000 in / size has its own price, rules, and evaluation requirements.
- **Crypto Fund Trader** https://cryptofundtrader.com/privacy-policy/: privacy term has the same effect as the Terms of Service and is limited / with your consent and approval. Such information includes but is not limited to, your name, email, contact / 1.2. Automatically collected information. When you use Crypto Fund Trader Services, it may read your
- **DayTraders** https://daytraders.com/payouts: $1,000 / $2,000 / $2,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/faq: Max on Nexus: a 50K comes to $73.20. The 250K, our largest, is $265.20. / Steady on Nexus: a 50K comes to $93.60.
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,403,799 / Dec 26 $5,403,799 paid to date / Requested $729
- **Traders Launch** https://traderslaunch.com/results: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / Real paid payouts from the last 30 days, biggest first. / Largest Payout Shown $5,049.02
- **Traders Launch** https://traderslaunch.com/futures/rules: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / There is no cap on a single payout and no cap on the total you can earn. When your earnings with us reach $100,000 in total, we may invite y
- **Traders Launch** https://traderslaunch.com/crypto/rules: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out
- **Traders Launch** https://traderslaunch.com/payout-rules: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / You can request one payout every 24 hours, counted from your last accepted request. The limit is per trader, across all your accounts. Futur / Minimum Request $200 of profit above your payout line per request, measured before your split. Each account must meet the minimum on its own
- **Traders Launch** https://traderslaunch.com/terms: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / Three documents work together. These Terms carry your rights and ours. The rules page (/rules) carries the trading and payout rules, the num / "Account" means your sign-in with us. Under it you may hold several evaluation, buffer or SimFunded accounts ("trading accounts"), each boug
- **Traders Launch** https://traderslaunch.com/privacy: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / Traders Launch LLC ("we", "us"), 1700 Market Street, Suite 1005, Philadelphia, PA 19103, United States. We decide how and why your data is u / Payout Requests, amounts, your instructions to apply payouts to purchases and the resulting purchase and payment records, your choice to be 
- **Traders Launch** https://traderslaunch.com/faq: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / 1 Hit the profit target on a simulated account within the time limit / 3 Trade SimFunded and request real payouts from your profits
- **Traders Launch** https://traderslaunch.com/pricing: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / $100K 2 minis or 20 micros 5 micros / $200K 4 minis or 40 micros 1 mini or 10 micros
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **Topstep** https://help.topstep.com/en/articles/13613539-risk-adjustments-high-risk-high-volatility: $500K Trading Combine / $250,000
- **Topstep** https://help.topstep.com/en/articles/11748475-dynamic-live-risk-expansion: The Live Team may reduce your Daily Loss Limit and Maximum Position Size if your net equity falls below the thresholds listed here. This can / This is not automatic. All requests must be reviewed and approved by the Live Team.
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: Yes. The Live Team continues to monitor your account and once consistency and discipline are demonstrated again, you may be moved back to Li
- **Topstep** https://help.topstep.com/en/articles/10551016-what-is-the-focused-trader-program: 👉 For both paths, our Internal Teams review does not guarantee approval to rejoin the regular program or purchase multiple accounts.
- **Topstep** https://help.topstep.com/en/articles/14434175-topstepx: Choose from any of our preset timeframes: 1m, 2m, 3m, 5m, 15m, 30m, 1h, 4h, 1D, 1W, 1M
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: Max Loss Limit (MLL) $250 Static / Payouts On-demand $100 minimum / Max Loss Limit (MLL) $500 Static
- **MyFundedFutures** https://myfundedfutures.com/plans: Get funded with My Funded Futures Rapid — fast daily payouts and a clear path from evaluation to funded. / Simple rules. Payouts on your schedule. / Our simplest futures prop plan: fewer rules to track, pass the evaluation in a single trade, and request a payout the same day you qualify.
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/14116402-rapid-plan-25k-a-comprehensive-look: Rapid $25,000 w/ DLL / $1,500 / $1,000
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/13134709-rapid-plan-50k-a-comprehensive-look: Rapid - $50,000 w/ DLL / $3,000 / $2,000
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/13286542-rapid-plan-100k-a-comprehensive-look: Rapid - $100,000 w/ DLL / $6,000 / $3,000
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/13286582-rapid-plan-150k-a-comprehensive-look: Rapid - $150,000 w/ DLL / $9,000 / $4,500
- **MyFundedFutures** https://myfundedfutures.com/coupons: $5,118.88 / $4,630.88 / $6,190.88
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/16596406-understanding-the-difference-between-account-resets-and-renewals: Flex Plan - $25,000 / A Comprehensive Guide / Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Q. This is my first day on my live account. Am I able to request a payout today / Technically, yes, but beware that if this is your first day on the account, you will need to wait until the end of day to send a payout requ / Yes, but please note that payout requests must be sent before 11 AM EST for the request to be processed the same day.
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / 1 Signature 5K 8 payouts
- **Earn2Trade** https://www.earn2trade.com/blog/category/funded-trader-guide/: Last verified: December 2026 TL;DR: A trailing drawdown caps how much a funded or evaluation account… / $0 Activation Fee / 90% LiveSim® Profit Split
- **Earn2Trade** https://www.earn2trade.com/blog/trailing-drawdown-explained/: Trailing Drawdown Explained: Prop Firm Rules (2026) / TL;DR: A trailing drawdown caps how much a funded or evaluation account can lose as equity grows: EOD drawdown updates only at market close, / $0 activation fee · EOD trailing drawdown · 90% LiveSim® profit split
- **Earn2Trade** https://www.earn2trade.com/blog/loss-aversion-in-funded-trading/: $0 activation fee · EOD trailing drawdown · 90% LiveSim® profit split / $0 Activation Fee / 90% LiveSim® Profit Split
- **Earn2Trade** https://www.earn2trade.com/blog/fobi-vs-fomo-in-funded-trading/: $0 activation fee · EOD trailing drawdown · 90% LiveSim® profit split / $0 Activation Fee / 90% LiveSim® Profit Split
- **Earn2Trade** https://www.earn2trade.com/blog/transition-from-evaluation-to-funded-trading/: $0 activation fee · EOD trailing drawdown · 90% LiveSim® profit split / $0 Activation Fee / 90% LiveSim® Profit Split
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: Earn2Trade Access (2026): Rules, Payouts & $0 Activation / TL;DR: Earn2Trade Access is a futures funding evaluation with a one-time payment for 60 calendar days (no monthly subscription), no daily lo / One-time payment – get 60 calendar days to pass your evaluation, with no monthly subscription or automatic renewal.
- **Earn2Trade** https://www.earn2trade.com/blog/decision-fatigue-in-funded-trading/: TL;DR: Decision fatigue in funded futures trading is the gradual decline in execution discipline after hours of repeated market evaluations, / $0 activation fee · No Daily Loss Limit · 90% LiveSim® split / Monitoring too many contracts, timeframes, and chat rooms forces your brain to evaluate hundreds of competing scenarios even if you only pla
- **Breakout** https://www.breakoutprop.com/article/after-hours-2026-11-17/: November on Breakout: a record $12.08M paid to traders, 9,700+ payouts, 16 traders paid $100K+, and a top 20 where all cleared six figures i
- **Breakout** https://www.breakoutprop.com/article/after-hours-2026-11-10/: November on Breakout: a record $12.08M paid to traders, 9,700+ payouts, 16 traders paid $100K+, and a top 20 where all cleared six figures i
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/10102634-on-demand-performance-fee: The minimum performance fee amount is $100 ($100 gross, $80 net, or $90 net with a 90% split).
- **BrightFunded** https://www.brightfunded.com/: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** https://www.brightfunded.com/payouts: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** http://www.brightfunded.com/payouts: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** http://www.brightfunded.com/terms-and-conditions: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **BrightFunded** http://www.brightfunded.com/privacy-policy: 10K Payouts / 30% Off + Free Account Upon Payout / 10K Payouts
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/12105810-what-is-e8-markets-why-us: Work within defined guardrails, such as drawdown limits, that help you build risk discipline / Choose a product. Each product (E8 One, E8 Pro, E8 Classic, E8 Signature, E8 Zero) has its own rules, drawdown, and profit target. / Qualify for Payouts. Payouts are discretionary and based on validated performance data that meets the payout eligibility requirements .
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/6463833-is-verification-required: (It takes too long to finish) Verification is automatic and should be finished within a few minutes. If it keeps saying processing and it is
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15285298-what-is-e8x-dashboard: Meaning if you have already reached the profit target but the account is still active, and you did not receive an email confirmation about c
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: Yes. Both count toward the 5 funded accounts you can hold in total across all plans.
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Learn how prop futures trading works, from passing an evaluation to receiving a funded account, following trading rules and earning profit p / This guide breaks down exactly how futures prop firms operate. You will get to understand every common prop firm evaluation format, earning  / Split between trader and firm, typically 50-100%
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/882551-cfd-intraday-rules: • All 2-Phase accounts and 1-Phase $ 5,000 to $50,000: at least 3 profitable days. A day is profitable when your account gains at least 0.5% / 1-Phase $5,000 to $50,000 / 2-Phase $5,000 to $100,000
- **Traders Launch** https://traderslaunch.com/crypto: TL Drop #4: Double $25K: 2 Minis from $148 Check Them Out / 1 Hit the profit target on a simulated account within the time limit / 3 Trade SimFunded and request real payouts from your profits

## Page changes today: 254 with real text changes (102 navigation-only)

- Topstep (firm) https://www.topstep.com/: +108 / -108 lines
- Bulenox (firm) https://bulenox.com/: +1 / -1 lines
- Alpha Futures (firm) https://help.alpha-futures.com/: +1 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +17 / -21 lines
- Top One Futures (firm) https://www.toponefutures.com/: +50 / -4 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +35 / -35 lines
- FXIFY (firm) https://fxify.com/: +8 / -8 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +3 / -3 lines
- The5ers (firm) https://the5ers.com/: +10 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- Maven Trading (firm) https://maventrading.com/: +2 / -14 lines
- BrightFunded (firm) https://brightfunded.com/: +37 / -32 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -3 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +59 / -63 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +2 / -2 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +8 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- dYdX v4 (release) https://github.com/dydxprotocol/v4-chain/releases.atom: +5 / -5 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +6 / -5 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +8 / -8 lines
- Funded Futures Network (firm) https://fundedfuturesnetwork.com/: +7 / -6 lines
- Traders Launch (firm) https://traderslaunch.com/: +148 / -11 lines
- The5ers Futures (firm) https://the5ers.com/futures/: +8 / -4 lines
- DayTraders (firm) https://daytraders.com/help/collections/19787906-eod-trail-account: +2 / -1 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +11 / -11 lines
- BNM financial consumer alert list (regulator_my) https://www.bnm.gov.my/financial-consumer-alert-list: +1 / -0 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +7 / -7 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284215-express-funded-account-parameters: +1 / -2 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/10657969-live-funded-account-parameters: +1 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284099-topstep-program-overview: +1 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 10

### Extreme funding (1)
- ZETA: funding -1347%/yr, open interest $2,741,592 https://app.hyperliquid.xyz/trade/ZETA

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (4)
- morpho: MIP 138 - Enable a liquidation cursor of 0 on Morpho Midnight https://forum.morpho.org/t/mip-138-enable-a-liquidation-cursor-of-0-on-morpho-midnight/2551
- cow: Grant Application - nfa.fun: CoW Protocol routing for retail multi-chain trading https://forum.cow.fi/t/grant-application-nfa-fun-cow-protocol-routing-for-retail-multi-chain-trading/3851
- cow: Moving to Greener Pastures: Winding Down the CoW Grants Program https://forum.cow.fi/t/moving-to-greener-pastures-winding-down-the-cow-grants-program/3846
- sky: Bounty payout request for Immunefi bug #100523 https://forum.skyeco.com/t/bounty-payout-request-for-immunefi-bug-100523/28581

### Malaysia access / bot-role docs / market-maker programme changes (4)
- BNM financial consumer alert list: changed: Perlindungan Tenang / No results found https://www.bnm.gov.my/financial-consumer-alert-list
- 1inch Fusion resolvers: changed: Updated over a week ago https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 624 transfers, COW price 0.0828860028, $652,962 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47706.56
- N10 wick paper (#389 S2c): 187 fills since 2026-12-01; mean net -3.22%; paper P&L $60; new today 1
- N10b wick paper (#520 S2c): 161 fills since 2026-12-01; mean net -1.68%
- N10c minute check: 348 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 2 fills since 2026-12-01; mean net -8.80%
- N14 hourly cascade paper (#569 S2c): 237 trades since 2026-12-01; mean net -1.55%
- N15 Paradex wick paper (#636): 20 fills since 2026-12-01; mean net 3.27%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 8 days logged; 136 subnets today (block 9677804)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 904 fills since 2026-12-01; mean net -4.09%; by venue {'aster': 497, 'extended': 247, 'backpack': 75, 'dydx': 43, 'pacifica': 42}
- N19 #529 on Luno MY (D5): 71 fills since 2026-12-01; mean net 0.97%
- N20 HyperEVM gaps (NF29 S2): trades logged 30053, HL minutes 7804 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 273
- N22 DEX new-pool bids (NF42): pools known 1638, scored today 14, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 6 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 6 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 10 on pages today, 1 new
- NEW Funded Futures Network: 70% off code NEXUS  https://fundedfuturesnetwork.com/
