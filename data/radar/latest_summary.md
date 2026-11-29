# Radar summary 2026-11-29

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9134
- S1 reward pools: 1249
- S3 Merkl live: 681
- S4 governance hits: 56
- pages fetched ok: 1817
- pages total: 1862
- candidates surviving to ranking: 83
- of which all five filter parts verified: 18
- near-miss rows total: 19682

## Near-miss by stage/reason (top)

- first_pass / below threshold: 18709
- quality / DefiLlama outlier flag: 285
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 258
- filter / F4 price exposure, needs hedge: 170
- filter / F5 TVL < $1,000,000: 93
- deep / F2 not long-lived: 50
- deep / F1 reward not persistent: 48
- quality / implausible APR > 1000%: 19
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 12
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-26): 5
- gone / disappeared from source (last seen 2026-11-22): 5
- filter / F3 single pool/venue on one chain (no reused setup): 4
- filter / F3 single pool/venue on one chain (no reused setup); F5 TVL < $1,000,0: 4

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 16,912 | 20,518,377 | 30.1 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 987 | 1,539,649 | 23.4 | fail | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,349 | 3,878,969 | 22.1 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,810 | 13,516,889 | 21.1 | pass | pass | True | False | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 832 | 2,280,293 | 13.3 | fail | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 1,062 | 3,249,845 | 11.9 | unverified | pass | True | False | unverified-onchain |
| dolomite | Ethereum | USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D | 2,268 | 7,033,297 | 11.8 | pass | pass | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 799 | 3,097,942 | 9.4 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 434 | 1,708,588 | 9.3 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 944 | 3,825,933 | 9.0 | pass | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 424 | 1,784,752 | 8.7 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,905 | 8,130,603 | 8.6 | fail | fail | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 335 | 1,471,404 | 8.3 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,280 | 60,590,897 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 3,647 | 16,639,078 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 841 | 4,019,817 | 7.6 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 282 | 1,378,429 | 7.5 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 765 | 3,758,757 | 7.4 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 261 | 1,286,684 | 7.4 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 546 | 2,771,669 | 7.2 | fail | fail | True | True | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 16,688 | 84,900,716 | 7.2 | fail | fail | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,337 | 95,613,679 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 249 | 1,320,777 | 6.9 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 17,091 | 91,905,531 | 6.8 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 478 | 2,642,956 | 6.6 | fail | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.88%/yr over 90 d, TVL $1,316,586, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.46%/yr over 90 d, TVL $1,320,777, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- dolomite (Ethereum) USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D4dFE7909e8: 7.54%/yr over 90 d, TVL $7,033,297, pool 20e45c3e-7de7-4d34-89e7-20858ecdf252

## Governance proposals mentioning incentives (last 45d, newest 25)

- pantherprotocol.eth: [active] PIP-45: Activating Internal Transfers, Updating the Token Whitelist and Rewards for the Polygon Zone, https://snapshot.org/#/pantherprotocol.eth/proposal/0x5af096b01a8703c292569e564a17e800c54315b0b2ce1900e6c01ca0d506ef72
- sdcrv-gov.eth: [active] Add a gauge for the following FXSwap pool on Ethereum mainnet: fynd-pilot wethusdc https://snapshot.org/#/sdcrv-gov.eth/proposal/0xbb27d57f03759035c305a479580c30500d4d3a1c983d675044ce600a1081b28f
- snapshot.dcl.eth: [active] Add the location 97,56 to the Points of Interest https://snapshot.org/#/snapshot.dcl.eth/proposal/0xabcc04d620a21e763d4d2a77681aeaf3d16ebfe71cbde875e713c919e447854f
- shapeshiftdao.eth: [active] SCP-228: Accept and distribute the Zcash retroactive grant for ShapeShift's Zcash work https://snapshot.org/#/shapeshiftdao.eth/proposal/0x8c5cc561d880b798dc82ebd451690237c671d64252f91b0ca2506c393577bec9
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
- cratos.eth: [closed] CIP-47 With respect to the current reward standard, should we consider extending the deadline to Dece https://snapshot.org/#/cratos.eth/proposal/0xa78ac3f3390dc64a559a5a4e3b6f2ea0879173e3478bd8763f4f0f1ef3111536
- puffer-gauge.eth: [closed] Gauge Proposal [22 Gauges] 2026-11-14 01:00 GMT+1 to 2026-11-28 01:00 GMT+1 https://snapshot.org/#/puffer-gauge.eth/proposal/0xf2c95bb4273eb66ccf7fb5a57beaac3608e4624d7659869c660adfdd00a51104
- sdcrv-gov.eth: [closed] Add yscvxCRV/CRV (factory-stable-ng-888) gauge 0x3a1EdF12445b3329485C486467Fa0789dd3C01bC to the Gaug https://snapshot.org/#/sdcrv-gov.eth/proposal/0x2887e0c342a8984e6648af42ec2737ceca725f7fddc9c47842c35bb7f9cdbe49
- 1inch.eth: [closed] [1IP-107] Aqua LP Incentive Program — Season 2 https://snapshot.org/#/1inch.eth/proposal/0x6910f1e7fafaa4f1dd003503fd025752d0de4fbcc9a46c69cad59941bfd35b4d
- stakedao.eth: [closed] (REPUSH) SDGP-69: Claim Deadline for sdPENDLE and sdBAL Voting-Power Rewards https://snapshot.org/#/stakedao.eth/proposal/0xe84f20a814602ed82a81a7d9365e4765930774595a69fc7d248f971f72b201a4

## Prop-firm rule/price changes today: 178 pages

- **E8 Markets** https://e8markets.com/: + in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of + traders is open -
- **DayTraders** https://daytraders.com/: Trade a simulated funded account with a 100% profit split
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / $800.00 / $1,531.20
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: STRAIGHT TALK Yes, Rapid uses intraday trailing drawdown. / The Drawdown Doesn't Trail Forever / Intraday trailing drawdown only applies while building your safety buffer.
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,752.30 / $1,752.30 / $934.67
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **Blue Guardian** https://www.blueguardian.com/payouts: $176.44 / $542.00 / $234.00
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at per payout. We provide top-notch support and superb trading conditions. Trade, Le / Showing 1 to 0 of 0 payouts 1 / 1
- **HyroTrader** https://hyrotrader.com/transparency/: $9,760,518 / $1,773,571 / $1,520
- **DayTraders** https://daytraders.com/how-futures-funding-evaluations-work: Pay $65 one-time. No subscription. No recurring charges. Account credentials delivered immediately. / $5 Pro activation. Setup in 1 to 5 business days. Real-time data: free. Platform license: included. / 100% profit split on Pro (sim funded). Consistency rule tightens to 30%. Drawdown rules same as eval. Payouts after 8 qualifying trading day
- **DayTraders** https://daytraders.com/live-funded-trading: Real markets. Live execution. Daily payout eligibility on live accounts. This is where funded trading becomes a career. / No maximum per payout, per month, or per lifetime. On $500,000 in profit, the 80/20 split pays out $400,000. The 80/20 split has no ceiling. / $174
- **DayTraders** https://daytraders.com/end-of-day-vs-trailing-drawdown: $65 / $45 / $337
- **DayTraders** https://daytraders.com/prop-firm-rules-that-kill-profitable-traders: Some rules are designed to protect the account. Others are designed to protect the firm's bottom line at the trader's expense. Knowing the d
- **DayTraders** https://daytraders.com/why-traders-fail-prop-firm-evaluations: Discipline is not exciting. But it is the only trait that predicts whether a trader will survive the evaluation and keep the funded account 
- **DayTraders** https://daytraders.com/how-long-to-pass-prop-firm-evaluation: Traders who try to pass in the absolute minimum time often take excessive risk, violate the drawdown, and end up buying another evaluation.  / No profit target. No evaluation to pass. Start trading a simulated funded account from day one. EOD drawdown, 20% consistency rule, 10 quali / 25K $217
- **DayTraders** https://daytraders.com/daytraders-vs-funded-next: $5 (Pro) / Automated payout review / FundedNext's 24-hour guarantee and potential 100% split are industry-leading headlines. DayTraders.com's structure is simpler with a 100% pr
- **DayTraders** https://daytraders.com/prop-firm-account-scaling-explained: $35 / 25K Static at $35. Low risk. Learn the rules. Build habits. Prove the strategy. Make mistakes cheaply. / 300K Trailing at $135. $15,000 profit target. High pressure. If you are still refining, that is expensive failure.
- **DayTraders** https://daytraders.com/daytraders-vs-my-funded-futures: $5 (Pro) / Fixed max payout per request / ($1,000 to $5,000 by size)
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **DayTraders** https://daytraders.com/prop-firm-profit-splits-explained: The profit split determines how much you actually keep. At DayTraders.com, Pro and S2F (sim funded) accounts have a 100% profit split. Live  / At DayTraders.com , Pro and S2F (sim funded) accounts have a 100% profit split . No firm cut. Live funded accounts use an 80/20 profit split / Pro and S2F (sim funded) accounts: 100% profit split. The firm takes nothing from your profits. You generate $5,000 in net profit, you withd
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / Payout auto-approved / $800.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,145.70 / Payout auto-approved / $2,658.60
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,145.70 / Payout auto-approved / $2,658.60
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,746.00 / $1,746.00 / $1,746.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **HyroTrader** https://hyrotrader.com/transparency/: 10 hours ago Solana 4Fueqb…2QUKxA $1,200.00 Solscan / 10 hours ago Solana 3hcLk4…kFmAVA $896.65 Solscan / 10 hours ago Solana Yj4SXZ…eGpNc6 $1,369.00 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: Trail Drawdown
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/11196099-how-do-i-get-paid-as-an-affiliate: Which payout methods are available?
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: EOD Payouts
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2L Consistency
- **DayTraders** https://daytraders.com/help/articles/17704101-getting-started-from-sign-up-to-first-payout: How to Request a Payout
- **DayTraders** https://daytraders.com/help/articles/17704146-dt-wallet-faq: Static Payouts
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: EOD Payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **HyroTrader** https://hyrotrader.com/transparency/: $9,766,063 / $464,830 / $9,766,063
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Earn2Trade** https://help.earn2trade.com/en/articles/5372687-how-does-end-of-day-drawdown-work: What is a Fixed Drawdown?
- **Earn2Trade** https://help.earn2trade.com/en/articles/3292356-what-is-a-trailing-drawdown: What is the Maximum Drawdown on The Trader Career Path® and The Gauntlet Mini™ Challenges?
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **FuturesElite** https://faq.futureselite.com/en/articles/17585756-using-cards: Consistency rules explained
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **HyroTrader** https://hyrotrader.com/transparency/: 16 hours ago Solana 4Fueqb…2QUKxA $1,200.00 Solscan / 16 hours ago Solana 3hcLk4…kFmAVA $896.65 Solscan / 16 hours ago Solana Yj4SXZ…eGpNc6 $1,369.00 Solscan
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures

## Page changes today: 190

- E8 Markets (firm) https://e8markets.com/: +16 / -65 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +7 / -7 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +11 / -11 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +18 / -18 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +3 / -3 lines
- DayTraders (firm) https://daytraders.com/: +3 / -3 lines
- Traders Launch (firm) https://traderslaunch.com/: +23 / -5 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +4 / -4 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +23 / -23 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +46 / -46 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +52 / -49 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +23 / -23 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +30 / -30 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +6 / -0 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +85 / -45 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cookie-policy: +85 / -44 lines
- FundedNext Futures (firm_sub) https://fundednext.com/aml-policy: +85 / -44 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +3 / -75 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-markets-privacy-policy: +0 / -41 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-markets-terms-and-conditions: +0 / -14 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-markets-cookies-policy: +0 / -38 lines
- E8 Markets (firm_sub) https://e8markets.com/legal/affiliate: +0 / -32 lines
- E8 Markets (firm_sub) https://e8markets.com/compare-simfi-funded-accounts: +0 / -38 lines
- HyroTrader (firm_sub) https://hyrotrader.com/transparency/: +17 / -17 lines
- DayTraders (firm_sub) https://daytraders.com/how-futures-funding-evaluations-work: +3 / -3 lines
- DayTraders (firm_sub) https://daytraders.com/live-funded-trading: +8 / -8 lines
- DayTraders (firm_sub) https://daytraders.com/end-of-day-vs-trailing-drawdown: +3 / -3 lines
- DayTraders (firm_sub) https://daytraders.com/prop-firm-rules-that-kill-profitable-traders: +1 / -1 lines
- DayTraders (firm_sub) https://daytraders.com/why-traders-fail-prop-firm-evaluations: +1 / -1 lines
- DayTraders (firm_sub) https://daytraders.com/how-long-to-pass-prop-firm-evaluation: +6 / -6 lines
- DayTraders (firm_sub) https://daytraders.com/daytraders-vs-funded-next: +3 / -3 lines
- DayTraders (firm_sub) https://daytraders.com/prop-firm-account-scaling-explained: +9 / -9 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 6

### Stablecoin depegs (1)
- BUCK: Bucket Protocol BUCK Stablecoin at $0.9714, circulating $15,293,012 https://defillama.com/stablecoin/bucket%20protocol%20buck%20stablecoin

### Extreme funding (1)
- RUNE: funding -220%/yr, open interest $2,000,089 https://app.hyperliquid.xyz/trade/RUNE

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- morpho: [RFC] Underkeel Grant Request: Open Exit Cost Monitor for Morpho Markets on Base https://forum.morpho.org/t/rfc-underkeel-grant-request-open-exit-cost-monitor-for-morpho-markets-on-base/2534

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 470
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 633 transfers, COW price 0.09226780849999999, $694,752 to 52 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $58790.8686
- N10 wick paper (#389 S2c): 0 fills since 2026-12-01 (179 live perps checked)
- N10b wick paper (#520 S2c): 0 fills since 2026-12-01
- N10c minute check: no fills in the last 3 days
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 0 trades since 2026-12-01
- N15 Paradex wick paper (#636): 0 fills since 2026-12-01 (66 Paradex perps)
- N16 dTAO snapshots (#627/#626): starts 2026-12-01
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): starts 2026-12-01
- N19 #529 on Luno MY (D5): starts 2026-12-01
- N20 HyperEVM gaps (NF29 S2): trades logged 5726, HL minutes 7804 today
- N21 Akash GPU (NF41 S2): models 29 today, rows 29
- N22 DEX new-pool bids (NF42): pools known 448, scored today 0, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 1 logged since start, 0 on Hyperliquid; new today 0
