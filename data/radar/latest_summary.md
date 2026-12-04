# Radar summary 2026-12-04

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9175
- S1 reward pools: 1217
- S3 Merkl live: 666
- S4 governance hits: 64
- pages fetched ok: 1802
- pages total: 1853
- candidates surviving to ranking: 75
- of which all five filter parts verified: 17
- near-miss rows total: 24392

## Near-miss by stage/reason (top)

- first_pass / below threshold: 23319
- quality / DefiLlama outlier flag: 293
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 281
- filter / F4 price exposure, needs hedge: 186
- filter / F5 TVL < $1,000,000: 114
- deep / F2 not long-lived: 52
- deep / F1 reward not persistent: 50
- quality / implausible APR > 1000%: 26
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-26): 5
- gone / disappeared from source (last seen 2026-11-29): 5
- gone / disappeared from source (last seen 2026-11-22): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 35,370 | 21,474,462 | 60.1 | pass | fail | True | True | unverified-onchain |
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 4,459 | 9,576,654 | 17.0 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 831 | 2,179,124 | 13.9 | fail | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,632 | 4,902,743 | 12.1 | unverified | unverified | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,015 | 6,177,848 | 11.9 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 872 | 3,115,613 | 10.2 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 419 | 1,653,059 | 9.2 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 930 | 3,808,702 | 8.9 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,099 | 4,939,998 | 8.1 | fail | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 10,474 | 47,788,770 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 977 | 4,459,837 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 486 | 2,221,691 | 8.0 | pass | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 332 | 1,563,351 | 7.7 | pass | fail | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 15,706 | 74,373,720 | 7.7 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 829 | 4,032,868 | 7.5 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 257 | 1,260,319 | 7.4 | pass | pass | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,333 | 6,605,617 | 7.4 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 278 | 1,385,778 | 7.3 | pass | pass | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 290 | 1,456,908 | 7.3 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 256 | 1,298,462 | 7.2 | pass | pass | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,217 | 94,986,662 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 540 | 2,848,540 | 6.9 | fail | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 700 | 3,864,207 | 6.6 | unverified | pass | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 470 | 2,608,215 | 6.6 | fail | unverified | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,338 | 7,704,328 | 6.3 | pass | pass | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.32%/yr over 90 d, TVL $1,298,462, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.55%/yr over 90 d, TVL $8,377,132, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.90%/yr over 90 d, TVL $1,653,059, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdfxn.eth: [active] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [active] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [active] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [active] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7
- sdcrv-gov.eth: [active] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
- sdcrv-gov.eth: [active] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xf4be48fa2db26bd0c656c46ffa1bbf9dc016375d450e2ebfb03958a19b38aca0
- sdcrv-gov.eth: [active] Move Curve's pool, gauge and lending factories to the unified eDAO owner proxy (`0xeDA010c47aeF0574fe https://snapshot.org/#/sdcrv-gov.eth/proposal/0xac477220192616147c2bf87b66e023e407887753147ad4fe077ec1a548e1c2d1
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
- sd-yieldbasis.eth: [closed] Gauge vote YB - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x679ea0bfa594140cce624fc024d59bee527a490cc127fbb5f4f7716c8f69079d

## Prop-firm rule/price changes today: 256 pages

- **Phidias** https://phidiaspropfirm.com/: $44 Starting at / Your Funded Account. Your Rules. From $44 . / Join 50,000+ traders who chose the fastest, fairest futures prop firm. Your first funded account evaluation starts at $44 .
- **E8 Markets** https://e8markets.com/: Over $82M paid out to traders who trained impulse into discipline / 35% OFF $5K $48 $32 35% OFF $10K $88 $58 35% OFF $25K $188 $123 35% OFF $50K $288 $188 35% OFF $100K Recommended $488 $318 35% OFF $200K $79 / $488 $318
- **Audacity Capital** https://audacitycapital.co.uk/: Founded in 2012. Active in 140+ countries. Over $250M paid out. 500K+ traders strong. / $5K 14 % OFF / $42 $49
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries Firm Ov
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: 40% evaluation rule (daily profit cap at 40% of target). / 40% evaluation rule (daily profit cap at 40% of the target). Static: 50% evaluation rule (daily profit cap at 50% of the target). No consist
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries / The Trading Pit Futures is a prop firm based in Liechtenstein, established in February 2022. It offers futures programs in 1 Step and 2 Step
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore Rapid $25K TL Drops On Sale Now / A $1,250 Target on a $25K Account. / Example Account $25,000
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 10K 9 payouts / 2 Signature 20K 8 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $800.00 / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $2,696.04 / $950.09 / $964.53
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $2,696.04 / $950.09 / $964.53
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / No DLL. No consistency rule. No ceiling. / $3,120.80
- **Blue Guardian** https://www.blueguardian.com/payouts: $680.50 / $1,543.55 / $1,555.69
- **Earn2Trade** https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: The industry’s business model is fairly straightforward. A trader pays to enter an evaluation – if they fail, they may purchase another eval / Trader Career Path® and Gauntlet Mini™ use monthly subscriptions and have no fixed evaluation deadline. Access requires a one-time payment f / Trader Career Path® and Gauntlet Mini™ evaluations use a 30% consistency rule, while Access uses a 40% rule. Your most profitable trading da
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FXIFY** https://trader.fxify.com/purchasechallenge: 10 day payout and % performance split / 14 day payout and % performance split / 30 day payout and % performance split
- **E8 Markets** https://e8markets.com/e8-traders-stories: in earnings paid to E8 traders. Over $82M in earnings paid to E8 traders. / E8 Markets maintains one of the highest average payouts at $3,188 per payout. We provide top-notch support and superb trading conditions. Tr / 2h ago $50,000 Classic Markets +$626
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: 35% OFF $5K $48 $32 35% OFF $10K $88 $58 35% OFF $25K $188 $123 35% OFF $50K $288 $188 35% OFF $100K Recommended $488 $318 35% OFF $200K $79 / $488 $318 / Save $170 with code E8BF
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **HyroTrader** https://hyrotrader.com/transparency/: $9,858,639 / $1,820,650 / $492,283
- **DayTraders** https://daytraders.com/payouts: $7,000 / $3,000 / $2,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,388,129 / Dec 26 $5,388,129 paid to date / Requested $529
- **Traders Launch** https://traderslaunch.com/faq: You can hold up to 5 evaluations, 5 buffer accounts and 5 sim funded accounts at once, across every account type and trading platform. Crypt
- **Traders Launch** https://traderslaunch.com/pricing: You can hold up to 5 evaluations, 5 buffer accounts and 5 sim funded accounts at once, across every account type and trading platform. Crypt
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/13745661-payout-policy-overview-best-and-fastest-prop-firm-payouts: Payout Frequency: Anytime / Net profits above $0 are eligible for payout in part of full / Signature $5k: $100
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,120.80 / $3,204.61 / $6,248.80
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Q. This is my first day on my live account. Am I able to request a payout today / Technically, yes, but beware that if this is your first day on the account, you will need to wait until the end of day to send a payout requ / Yes, but please note that payout requests must be sent before 11 AM EST for the request to be processed the same day.
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17005296-builder-plan-100k-comprehensive-guide: $1,750
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17035331-builder-plan-150k-comprehensive-guide: $2,500
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 10K 9 payouts / 2 Signature 20K 8 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Flex Plan - $25,000 / A Comprehensive Guide
- **Earn2Trade** https://help.earn2trade.com/en/articles/5372687-how-does-end-of-day-drawdown-work: How End-of-Day (EOD) Drawdown updates after market close for TCP, Gauntlet Mini™, and Access, including intraday open-equity rules. / The Trader Career Path®, Gauntlet Mini™, and Earn2Trade Access evaluations calculate drawdown based on the end-of-day balance of the trading / Access LiveSim® Note: On funded Access LiveSim® accounts, the End-of-Day drawdown locks permanently at starting balance + $100 (rather than 
- **Earn2Trade** https://help.earn2trade.com/en/articles/3849975-what-is-the-maintain-consistency-rule: Understand Earn2Trade's Maintain Consistency rule (no single trading day above 30% on TCP/GM or 40% on Access of total profits). / Important: Maintain Consistency is a soft rule — exceeding 30% (TCP/GM) or 40% (Access) in one day never fails your account . It simply rais / Same-day tip (before 3:50 PM CT): Consistency is calculated on your end-of-day closed session P&L (5:00 PM – 3:50 PM CT). If an outsized mor
- **Earn2Trade** https://help.earn2trade.com/en/articles/3395926-how-is-my-daily-loss-calculated: Example ($50K TCP / Gauntlet Mini™ — $1,100 Daily Loss Limit): You have -$1,072 in open/closed trade P&L plus $35 in round-turn commissions. / Practical tip: Set a platform-level daily loss lock at least $50–$100 tighter than your account’s Daily Loss Limit to leave room for slippag
- **Earn2Trade** https://help.earn2trade.com/en/articles/17779875-how-many-contracts-can-i-trade-on-my-evaluation-or-livesim-live-account: Maximum standard and micro futures contract limits by account size ($25K–$400K) for TCP, Gauntlet Mini™, and Earn2Trade Access. / These limits apply to Trader Career Path® , The Gauntlet Mini™ , and Earn2Trade Access ($25K–$150K) evaluation, LiveSim®, and Live accounts,
- **Earn2Trade** https://help.earn2trade.com/en/articles/11183609-reset-pricing-for-earn2trade-accounts: Billing, Pricing & Resets / Earn2Trade aligns reset pricing with each account’s size and program so resetting an active evaluation is always more affordable than purcha / 1. Dynamic Reset Pricing ($25K–$50K)
- **Earn2Trade** https://help.earn2trade.com/en/articles/3224526-are-there-any-restrictions-on-when-i-can-trade-in-my-evaluation-account: Earn2Trade Access: Access follows the same approved CME trading hours, with approved trading times automatically enforced before market clos
- **Earn2Trade** https://help.earn2trade.com/en/articles/18682478-how-does-drawdown-work-on-an-access-livesim-account: How End-of-Day drawdown works on Access LiveSim® accounts and how the floor locks permanently at starting balance + $100.
- **Earn2Trade** https://help.earn2trade.com/en/articles/18683226-how-do-livesim-withdrawals-work-in-access: How Access LiveSim® weekly Wednesday withdrawals work: 5 winning days, payout caps, 50% gross withdrawal, 90/10 profit split, and floor lock
- **Earn2Trade** https://help.earn2trade.com/en/articles/3292356-what-is-a-trailing-drawdown: How intraday Trailing Drawdown works on funded Live accounts, how it tracks unrealized equity highs, and when it stops at starting balance.
- **Earn2Trade** https://help.earn2trade.com/en/articles/8129235-what-is-a-fixed-drawdown: How Fixed Drawdown works on Trader Career Path® $200,000 and $400,000 funded accounts — a static minimum balance that never trails upward.
- **Earn2Trade** https://help.earn2trade.com/en/articles/8117088-drawdown-types: Compare End-of-Day (EOD), Trailing, and Fixed Drawdown across TCP, Gauntlet Mini™, Earn2Trade Access, LiveSim®, and Live accounts. / End-of-Day Drawdown - Calculated based on the end-of-day balance and pegged to positive account performance. It adjusts upwards as your prof / Maximum Drawdown by Account Size: The exact drawdown allowance depends on your program and account size — view the full parameter table on t
- **Earn2Trade** https://www.earn2trade.com/blog/trailing-drawdown-explained/: At Earn2Trade, the evaluation consistency rule requires that no single trading day account for more than 40% ( Access ) or 30% ( Trader Care / Take the TCP25 track of the Trader Career Path®, for example. It has a $1,750 profit target, and 30% of it equals $525. That means that if y / The Trader Career Path® , Gauntlet Mini™ , and Access pages provide information on the rest of the risk rules and program requirements, such
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: One-time payment – get 60 calendar days to pass your evaluatrion, with no monthly subscription or automatic renewal.
- **Earn2Trade** https://help.earn2trade.com/en/articles/5452472-what-is-the-withdrawal-policy: Withdrawal policy for Trader Career Path® and Gauntlet Mini™ funded accounts: profit splits, winning days, payout schedule, and fees. / $400* / $800
- **Earn2Trade** https://help.earn2trade.com/en/articles/2547638-i-m-not-an-american-us-citizen-can-i-still-get-funded: Payout Update for Traders in Certain U.S. States and Territories
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $5K アカウント 14 % OFF / $42 （通常$49） / $10K アカウント 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: $5K 14 % OFF / $42 $49 / $10K 14 % OFF
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **Traders Launch** https://traderslaunch.com/crypto: You can hold up to 5 evaluations, 5 buffer accounts and 5 sim funded accounts at once, across every account type and trading platform. Crypt

## Page changes today: 197 with real text changes (69 navigation-only)

- Tradeify (firm) https://tradeify.co/: +1 / -1 lines
- Phidias (firm) https://phidiaspropfirm.com/: +3 / -3 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +1 / -1 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +8 / -8 lines
- The5ers (firm) https://the5ers.com/: +5 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +51 / -51 lines
- BrightFunded (firm) https://brightfunded.com/: +2 / -3 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +25 / -30 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +88 / -57 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +35 / -37 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +12 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +1 / -2 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +7 / -8 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +10 / -9 lines
- Traders Launch (firm) https://traderslaunch.com/: +10 / -13 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- CoW solver rewards (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md: +33 / -17 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +0 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284215-express-funded-account-parameters: +1 / -0 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +8 / -9 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +9 / -10 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +22 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +28 / -16 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +24 / -24 lines
- Earn2Trade (firm_sub) https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: +11 / -12 lines
- FundedNext Futures (firm_sub) https://helpfutures.fundednext.com: +1 / -1 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +40 / -44 lines
- FundedNext Futures (firm_sub) https://fundednext.com/aml-policy: +26 / -44 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 62

### Stablecoin depegs (1)
- cgUSD: Cygnus Finance Global USD at $0.9828, circulating $74,946,165 https://defillama.com/stablecoin/cygnus%20finance%20global%20usd

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- cow: Grant Application - A tested getting-started example for the CoW SDK (one swap and one programmatic order) https://forum.cow.fi/t/grant-application-a-tested-getting-started-example-for-the-cow-sdk-one-swap-and-one-programmatic-order/3840
- lido: LEGO Grant Proposal: ledger-validator-signer, a validator signer inside a Ledger secure element https://research.lido.fi/t/lego-grant-proposal-ledger-validator-signer-a-validator-signer-inside-a-ledger-secure-element/12259

### Perp-venue volume surges (54)
- Binance (Futures): 24h volume $166,238,313,786, 3.5x the level 7+ days ago 
- OKX (Futures): 24h volume $69,216,430,929, 3.8x the level 7+ days ago 
- OrangeX Futures: 24h volume $24,619,158,355, 2.2x the level 7+ days ago 
- XT.COM (Derivatives): 24h volume $19,098,376,295, 3.2x the level 7+ days ago 
- Gate (Futures): 24h volume $24,958,670,583, 2.8x the level 7+ days ago 
- Hyperliquid (Futures): 24h volume $31,395,295,847, 4.7x the level 7+ days ago 
- WEEX (Futures): 24h volume $61,043,023,408, 3.5x the level 7+ days ago 
- MEXC (Futures): 24h volume $19,026,465,405, 2.4x the level 7+ days ago 
- Bybit (Futures): 24h volume $39,485,887,840, 3.9x the level 7+ days ago 
- Toobit Futures: 24h volume $33,654,141,998, 2.4x the level 7+ days ago 
- CoinW (Futures): 24h volume $47,995,425,145, 2.1x the level 7+ days ago 
- WhiteBIT Futures: 24h volume $11,053,670,588, 4.7x the level 7+ days ago 
- Tapbit (Futures): 24h volume $42,265,359,363, 2.4x the level 7+ days ago 
- Bitget Futures: 24h volume $24,174,011,575, 4.0x the level 7+ days ago 
- Deepcoin (Derivatives): 24h volume $29,724,646,775, 2.7x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (3)
- CoW solver rewards (docs source): changed: **Current metric: local payments from the consistency budget of each executed order.** / Since the accounting period starting on November 24, 2026, each solver's share of the consistency budget is proportional https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### New Korean KRW listings (#395 forward log) (1)
- bithumb: new KRW listing FIGHT (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 476
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 624 transfers, COW price 0.095624686, $753,316 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:judging': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $52481.655744
- N10 wick paper (#389 S2c): 11 fills since 2026-12-01; mean net 3.66%; paper P&L $449; new today 9
- N10b wick paper (#520 S2c): 4 fills since 2026-12-01; mean net 2.74%
- N10c minute check: 15 fills checked; minute-confirmed with >= 10x size below bid: 100% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 73 trades since 2026-12-01; mean net -1.18%
- N15 Paradex wick paper (#636): 1 fills since 2026-12-01; mean net -1.15%; paper P&L $-17
- N16 dTAO snapshots (#627/#626): 4 days logged; 133 subnets today (block 9645972)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 99 fills since 2026-12-01; mean net 3.79%; by venue {'aster': 61, 'extended': 28, 'backpack': 5, 'dydx': 3, 'pacifica': 2}
- N19 #529 on Luno MY (D5): 6 fills since 2026-12-01; mean net 6.27%
- N20 HyperEVM gaps (NF29 S2): trades logged 19907, HL minutes 7800 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 165
- N22 DEX new-pool bids (NF42): pools known 1137, scored today 29, fills today 1
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 5 logged since start, 0 on Hyperliquid; new today 1
- N12b Upbit frenzy signals (#551): 4 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 9 on pages today, 0 new
