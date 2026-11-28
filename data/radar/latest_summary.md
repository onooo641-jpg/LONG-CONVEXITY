# Radar summary 2026-11-28

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9130
- S1 reward pools: 1274
- S3 Merkl live: 689
- S4 governance hits: 58
- pages fetched ok: 1817
- pages total: 1862
- candidates surviving to ranking: 84
- of which all five filter parts verified: 16
- near-miss rows total: 17843

## Near-miss by stage/reason (top)

- first_pass / below threshold: 16873
- quality / DefiLlama outlier flag: 285
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 258
- filter / F4 price exposure, needs hedge: 170
- filter / F5 TVL < $1,000,000: 93
- deep / F2 not long-lived: 50
- deep / F1 reward not persistent: 47
- quality / implausible APR > 1000%: 19
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 11
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-22): 5
- gone / disappeared from source (last seen 2026-11-26): 5
- filter / F3 single pool/venue on one chain (no reused setup); F5 TVL < $1,000,0: 4
- filter / F3 single pool/venue on one chain (no reused setup): 4

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 13,311 | 20,303,025 | 23.9 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 987 | 1,510,053 | 23.9 | fail | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,425 | 3,877,893 | 22.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,832 | 13,117,555 | 21.8 | pass | pass | True | False | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 833 | 2,281,779 | 13.3 | fail | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 821 | 3,103,233 | 9.7 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 430 | 1,694,156 | 9.3 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 662 | 2,641,842 | 9.1 | fail | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 946 | 3,824,736 | 9.0 | pass | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 426 | 1,724,851 | 9.0 | fail | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 1,067 | 4,420,075 | 8.8 | unverified | pass | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,956 | 8,230,839 | 8.7 | fail | fail | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 335 | 1,471,404 | 8.3 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 3,647 | 16,639,078 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,281 | 60,592,899 | 8.0 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 866 | 4,027,693 | 7.8 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 825 | 3,935,737 | 7.7 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 562 | 2,771,908 | 7.4 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 290 | 1,460,724 | 7.3 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 269 | 1,363,550 | 7.2 | pass | pass | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 257 | 1,320,698 | 7.1 | pass | pass | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 16,613 | 85,493,163 | 7.1 | fail | fail | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,246 | 95,139,486 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 15,848 | 86,863,046 | 6.7 | fail | fail | True | False | unverified-onchain |
| dolomite | Ethereum | USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D | 2,118 | 11,612,406 | 6.7 | pass | pass | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.85%/yr over 90 d, TVL $1,316,380, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.56%/yr over 90 d, TVL $1,320,698, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- dolomite (Ethereum) USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D4dFE7909e8: 7.42%/yr over 90 d, TVL $11,612,406, pool 20e45c3e-7de7-4d34-89e7-20858ecdf252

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

## Prop-firm rule/price changes today: 739 pages

- **Funded Futures Family** https://www.fundedfuturesfamily.com/: On TruTik until Monday at 3 PM PT: 60% off S2F, 55% off Prime and Premier+, Fast Pass at half price, and Velocity buy 1, get 1 free. / Prices shown are on TruTik with code FFONE . The sale ends Monday, November 30 at 3 PM PT. / $131.60 $329 one time for $25K
- **E8 Markets** https://e8markets.com/: $81M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,601+ traders
- **BrightFunded** https://brightfunded.com/: Futures trades CME futures on NinjaTrader, Tradovate and TradingView, with one phase, a 6% profit target, no daily loss limit and an auto cl / Futures trades CME futures on NinjaTrader, Tradovate and TradingView, with one phase, a 6% profit target, no daily loss limit and an auto cl / All accounts are simulated: you trade virtual capital in the evaluation and in the funded stage, and Futures accounts use real-time CME data
- **The Trading Pit** https://thetradingpit.com/: CODE BF40 • Valid on all Instant Accounts and Challenges of $10K and up. Intraday accounts excluded.
- **trade-the-pool (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/trade-the-pool: Trade The Pool is a prop trading firm based in Israel, established in September 2022. The firm offers funded accounts for stock trading thro
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Traders Launch is a futures proprietary trading firm based in the United States, established in November 2022. The firm offers a 1 Step eval
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: The Trading Pit Futures, established in February 2022 and based in Liechtenstein, offers futures trading through 1-step and 2-step evaluatio
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $800.00 / Payout auto-approved
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $884.70 / $934.20 / $993.56
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $884.70 / $934.20 / $993.56
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $439.12 / $960.30 / $302.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **Breakout** https://breakoutprop.com/lp/bfcm25: Drawdown rules Understand your account limits Blog Guides and trading insights / Drawdown rules Understand your account limits Blog Guides and trading insights
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,204 per payout. We provide top-notch support and superb trading conditions. Tr / 11h ago $25,000 Classic Markets +$222 / 11h ago $5,000 Classic Markets +$213
- **BrightFunded** http://www.brightfunded.com/: Futures trades CME futures on NinjaTrader, Tradovate and TradingView, with one phase, a 6% profit target, no daily loss limit and an auto cl / Futures trades CME futures on NinjaTrader, Tradovate and TradingView, with one phase, a 6% profit target, no daily loss limit and an auto cl / All accounts are simulated: you trade virtual capital in the evaluation and in the funded stage, and Futures accounts use real-time CME data
- **HyroTrader** https://hyrotrader.com/transparency/: $9,754,064 / $1,767,116 / $1,522
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,340,274 / Nov 26 $5,340,274 paid to date / Requested $928
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **DayTraders** https://daytraders.com/help/articles/17684741-eod-consistency: EOD Payouts
- **Topstep** https://help.topstep.com/en/articles/13350348-topstep-holiday-trading-hours: Staying Outside the 2% Price Limit Zone
- **Topstep** https://help.topstep.com/en/articles/10406542-what-topstep-means-by-trade-responsibly: What is a Reset?
- **Topstep** https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions: Challenges don’t offer Resets. The Starter and Launchpad Challenges are the exception. The Starter Challenge has 2 free Resets in the Challe
- **Topstep** https://help.topstep.com/en/articles/10406542-what-is-responsible-trading: What is a Reset?
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,121.58 / $6,400.00 / $3,701.17
- **Breakout** https://breakoutprop.com/bfcm-terms: “Per side” means the fee applies once when a position is opened and again when it is closed. The closing fee follows the rate that applied w
- **Breakout** https://www.breakoutprop.com/lp/bfcm25: Drawdown rules Understand your account limits Blog Guides and trading insights / Drawdown rules Understand your account limits Blog Guides and trading insights
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: What is the Consistency Rule?
- **FuturesElite** https://faq.futureselite.com/en/articles/17584947-consistency-rules-explained: Prime drawdown and Daily Loss Limit
- **FuturesElite** https://faq.futureselite.com/en/articles/18571067-express-live-rules-and-faqs: 3% of your starting balance. The level is set on end of day equity: it moves up with your highest end of day equity and locks at starting ba / Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17585756-using-cards: Consistency rules explained
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts
- **DayTraders** https://daytraders.com/help/articles/17684704-trail-drawdown: Static Drawdown
- **DayTraders** https://daytraders.com/help/articles/17704123-taxes-and-payout-documents: Live Payouts
- **DayTraders** https://daytraders.com/help/articles/17704146-dt-wallet-faq: Trail Payouts
- **DayTraders** https://daytraders.com/help/articles/17697924-live-scaling: Live Payouts
- **DayTraders** https://daytraders.com/help/articles/18352323-holiday-calendar-2027: Static Payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **E8 Markets** https://e8markets.com/e8-traders-stories: 14h ago $5,000 Perpetual +$185 / 15h ago $100,000 Classic Markets +$2,000 / 14h ago $5,000 Perpetual +$185
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,846.83 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,203 per payout. We provide top-notch support and superb trading conditions. Tr / 10h ago $50,000 Classic Markets +$505 / 10h ago $10,000 Classic Markets +$200
- **HyroTrader** https://hyrotrader.com/transparency/: 8 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 8 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 8 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $25,000 Classic Markets +$403 / 12h ago $25,000 Classic Markets +$403 / 12 hours ago $25,000 Classic Markets +$403 $25,000 account
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / Get Premium from $99 / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **E8 Markets** https://e8markets.com/e8-traders-stories: 11h ago $10,000 Classic Markets +$200 / 13h ago $5,000 Classic Markets +$213 / 15h ago $5,000 Perpetual +$185
- **HyroTrader** https://hyrotrader.com/transparency/: 9 hours ago Solana Zpbqv7…m6SZEW $1,598.93 Solscan / 9 hours ago Solana 42QZKX…UqTufe $214.34 Solscan / 9 hours ago Solana 3d7MhU…DhAAJ6 $500.65 Solscan
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Get Premium from $69.30 / Example Account $25,000
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $25,000 Classic Markets +$100 / 13h ago $25,000 Classic Markets +$222 / 12h ago $25,000 Classic Markets +$100
- **HyroTrader** https://hyrotrader.com/transparency/: 9 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 9 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan / 9 hours ago Solana jjd4pH…4kruZ4 $1,603.87 Solscan
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Traders Launch** https://traderslaunch.com/: Get Premium from $99 / $159 / $299
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $10,000 Classic Markets +$154 / 12h ago $10,000 Classic Markets +$154 / 12 hours ago $10,000 Classic Markets +$154 $10,000 account
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Earn2Trade** https://help.earn2trade.com/en/articles/3395926-how-is-my-daily-loss-calculated: How Does "End of Day Drawdown" Work?
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / Get Premium from $69.30 / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **HyroTrader** https://hyrotrader.com/transparency/: 9 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **E8 Markets** https://e8markets.com/e8-traders-stories: 11h ago $50,000 Classic Markets +$505 / 12h ago $50,000 Classic Markets +$1,249 / 12h ago $25,000 Classic Markets +$262
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 12h ago $10,000 Classic Markets +$200 / 12h ago $25,000 Classic Markets +$130 / 13h ago $25,000 Classic Markets +$100
- **HyroTrader** https://hyrotrader.com/transparency/: 10 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 10 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan / 10 hours ago Solana jjd4pH…4kruZ4 $1,603.87 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/: 50 % OFF (Save $ 1059 )
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **E8 Markets** https://e8markets.com/e8-traders-stories: 13h ago $10,000 Classic Markets +$154 / 14h ago $25,000 Classic Markets +$222 / 13h ago $10,000 Classic Markets +$154
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: The Trading Pit - Futures Instant - Instant 100K $699.00 / The Trading Pit - Futures Instant - Instant 50K $499.00
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,200.00 / $800.00 / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $853.20 / $795.60 / $922.50
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $853.20 / $795.60 / $922.50
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $2,517.60 / Payout auto-approved / $1,600.00
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/cfds: $ 100K / $549.99 / $ 200K
- **E8 Markets** https://e8markets.com/e8-traders-stories: 15h ago $50,000 Classic Markets +$505 / 16h ago $10,000 Classic Markets +$200 / 16h ago $25,000 Classic Markets +$130
- **HyroTrader** https://hyrotrader.com/transparency/: 13 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 13 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 13 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/coupons: $2,517.60 / Payout auto-approved / $1,600.00
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Guide to Your First Payout: Quick and Easy Process
- **FuturesElite** https://faq.futureselite.com/en/articles/17584702-scalping-rules: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/18424959-instant-reset-fees: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17583611-how-futureselite-works: How payouts are processed
- **FuturesElite** https://faq.futureselite.com/en/articles/17585527-the-live-trading-program: Elite payouts
- **FuturesElite** https://faq.futureselite.com/en/articles/17586011-credits-and-pack-rules: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17585642-what-are-elite-packs: Elite payouts
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: The Trading Pit - Futures Instant - Instant 100K $419.40 / $699.00 / The Trading Pit - Futures Instant - Instant 50K $299.40
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $739.20 / Payout auto-approved / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,041.75 / $1,041.75 / $1,028.25
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,041.75 / $1,041.75 / $1,028.25
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **E8 Markets** https://e8markets.com/e8-traders-stories: 17h ago $50,000 Classic Markets +$505 / 18h ago $10,000 Classic Markets +$200 / 18h ago $25,000 Classic Markets +$130
- **HyroTrader** https://hyrotrader.com/transparency/: 15 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 16 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 16 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 18h ago $50,000 Classic Markets +$505 / 19h ago $10,000 Classic Markets +$200 / 19h ago $25,000 Classic Markets +$130
- **HyroTrader** https://hyrotrader.com/transparency/: 16 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 17 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 17 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/: Four plans, each with clear rules. Compare cost, account size, drawdown model, payout speed, and profit split to find what is best for you. / Targets and drawdowns shown for the selected account size. Prices reflect current promotions. / Join the MFFU Discord for product updates, trader discussion, support, and a live look at recent payouts.
- **E8 Markets** https://e8markets.com/: $81M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,665+ traders
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures - Goat Daily - 1-Step 150K $183.20 / Goat Funded Futures - Goat Daily - 1-Step 100K $127.20 / Goat Funded Futures - Goat Daily - 1-Step 50K $79.20
- **MyFundedFutures** https://myfundedfutures.com/terms: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/privacy-policy: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/california-privacy-policy: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/job-applicant-privacy-policy: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 22h ago $50,000 Classic Markets +$505 / 23h ago $10,000 Classic Markets +$200 / 23h ago $25,000 Classic Markets +$130
- **HyroTrader** https://hyrotrader.com/transparency/: 20 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 20 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 21 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://www.myfundedfutures.com/cookie-policy: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com: Four plans, each with clear rules. Compare cost, account size, drawdown model, payout speed, and profit split to find what is best for you. / Targets and drawdowns shown for the selected account size. Prices reflect current promotions. / Join the MFFU Discord for product updates, trader discussion, support, and a live look at recent payouts.
- **MyFundedFutures** https://myfundedfutures.com/plans: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 1d ago $10,000 Classic Markets +$154 / 1d ago $10,000 Classic Markets +$154 / 1 day ago $10,000 Classic Markets +$154 $10,000 account
- **HyroTrader** https://hyrotrader.com/transparency/: 21 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Goat Funded Trader** https://help.goatfundedtrader.com/trading-rules.html: Evaluation phase. You need the profit target and the minimum profitable days to pass the phase. Each new phase starts the count from zero. / Funded stage. You need the days before each payout. The count starts again after every payout. / On a $100,000 account, 0.5% is $500. A day counts only if your profit for that day is at least $500, after fees and commissions.
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Profit Split 90% 80%
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **E8 Markets** https://e8markets.com/e8-traders-stories: 23h ago $50,000 Classic Markets +$505 / 1d ago $25,000 Classic Markets +$130 / 1d ago $50,000 Classic Markets +$1,249
- **HyroTrader** https://hyrotrader.com/transparency/: 21 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Goat Funded Futures** https://help.goatfundedfutures.com/1-day-pass.html: Maximum request: 50% of your available profit, capped by account size. Your first payout has one cap, and every payout after it has a higher / 1st $1,000 $1,500 $2,500 / 2nd and later $1,500 $2,000 $3,000
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: You may request up to 50% of your available profit, subject to the cap for your account size. Your first payout has one cap, and every payou / 1st $1,000 $1,500 $2,500 / 2nd and later $1,500 $2,000 $3,000
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: Instant: no winning days. Your first reward opens at 6% profit, then 5% per cycle, within the payout windows.
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: Account size $25K & $50K / Payout cadence Every 48 hours / Activation fee $0
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / No DLL. No consistency rule. No ceiling. / Real Recent Payouts
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 1d ago $10,000 Classic Markets +$200 / 1d ago $10,000 Classic Markets +$200 / 1 day ago $10,000 Classic Markets +$200 $10,000 account
- **HyroTrader** https://hyrotrader.com/transparency/: 22 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 22 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan / 22 hours ago Solana jjd4pH…4kruZ4 $1,603.87 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: 1d ago $50,000 Classic Markets +$505 / 1d ago $50,000 Classic Markets +$505 / 1 day ago Latest $50,000 Classic Markets +$505 $50,000 account
- **HyroTrader** https://hyrotrader.com/transparency/: 22 hours ago Solana 4VUrsE…CwScS7 $508.00 Solscan / 23 hours ago Solana 34UAZV…wgDyZN $541.86 Solscan / 23 hours ago Solana 3yC6NC…ZUVzXb $398.92 Solscan
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: Account size $25K & $50K / Payout cadence Every 48 hours / Activation fee $0
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / $921.60
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Hit the profit target across at least two trading days. Stay under the EOD trailing drawdown. / Trade with no daily loss limit and no consistency rule. Payouts unlock 14 days from your first trade, with a $1,000 minimum and up to $100,0 / What's the difference between Pro and Rapid? Rapid is available in four sizes ($25K–$150K) and pays daily on sim with a 90/10 split using in
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra

## Page changes today: 770

- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +82 / -12 lines
- The5ers (firm) https://the5ers.com/: +1 / -1 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +35 / -12 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +7 / -7 lines
- The Trading Pit (firm) https://thetradingpit.com/: +4 / -5 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +20 / -20 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +6 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +3 / -3 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +4 / -3 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +1 / -1 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +3 / -3 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -1 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +3 / -3 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +3 / -3 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +3 / -3 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +3 / -4 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +4 / -3 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +6 / -6 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +3 / -3 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +7 / -7 lines
- BNM financial consumer alert list (regulator_my) https://www.bnm.gov.my/financial-consumer-alert-list: +192 / -104 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284099-topstep-program-overview: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +36 / -15 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +5 / -5 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +21 / -21 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +36 / -42 lines
- Alpha Futures (firm_sub) https://help.alpha-futures.com/en/articles/11771813-zero-account-overview: +1 / -1 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +31 / -31 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +0 / -6 lines
- FundedNext Futures (firm_sub) https://fundednext.com/privacy-policy: +85 / -45 lines
- FTMO (firm_sub) https://ftmo.com/cs/faq/: +3 / -3 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 7

### Extreme funding (2)
- TRUMP: funding -111%/yr, open interest $7,695,209 https://app.hyperliquid.xyz/trade/TRUMP
- WLFI: funding -140%/yr, open interest $7,075,126 https://app.hyperliquid.xyz/trade/WLFI

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- celo: A Fair Call for the distribution of unclaimed MiniPay MENTO Campaign cUSD Rewards https://forum.celo.org/t/a-fair-call-for-the-distribution-of-unclaimed-minipay-mento-campaign-cusd-rewards/14348

### Malaysia access / bot-role docs / market-maker programme changes (3)
- BNM financial consumer alert list: changed: Financial Consumer Alert List | Bank Negara Malaysia / Statutory Committees https://www.bnm.gov.my/financial-consumer-alert-list
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 470
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 633 transfers, COW price 0.09392292, $707,215 to 52 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $59390.88
- N10 wick paper (#389 S2c): 0 fills since 2026-12-01 (179 live perps checked)
- N10b wick paper (#520 S2c): 0 fills since 2026-12-01
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 0 trades since 2026-12-01
- N15 Paradex wick paper (#636): 0 fills since 2026-12-01 (66 Paradex perps)
- N16 dTAO snapshots (#627/#626): starts 2026-12-01
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): starts 2026-12-01
- N19 #529 on Luno MY (D5): starts 2026-12-01
- N20 HyperEVM gaps (NF29 S2): trades logged 2752, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): outside window 2026-11-29..2027-01-24
- N22 DEX new-pool bids (NF42): pools known 61, scored today 0, fills today 0
- N12 Korea listings (#395): 1 logged since start, 0 on Hyperliquid; new today 0
