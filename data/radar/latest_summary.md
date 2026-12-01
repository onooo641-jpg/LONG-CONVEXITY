# Radar summary 2026-12-01

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9147
- S1 reward pools: 1250
- S3 Merkl live: 666
- S4 governance hits: 57
- pages fetched ok: 1786
- pages total: 1837
- candidates surviving to ranking: 80
- of which all five filter parts verified: 18
- near-miss rows total: 22095

## Near-miss by stage/reason (top)

- first_pass / below threshold: 21069
- quality / DefiLlama outlier flag: 291
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 272
- filter / F4 price exposure, needs hedge: 179
- filter / F5 TVL < $1,000,000: 104
- deep / F2 not long-lived: 50
- deep / F1 reward not persistent: 48
- quality / implausible APR > 1000%: 24
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 12
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-29): 5
- gone / disappeared from source (last seen 2026-11-22): 5
- gone / disappeared from source (last seen 2026-11-26): 5
- filter / F3 single pool/venue on one chain (no reused setup): 4

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 987 | 1,547,468 | 23.3 | fail | pass | True | True | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,631 | 2,738,619 | 21.7 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,690 | 4,729,862 | 20.8 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,833 | 14,363,198 | 19.9 | pass | pass | True | False | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 832 | 2,279,060 | 13.3 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 5,896 | 18,883,464 | 11.4 | pass | fail | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 926 | 3,259,257 | 10.4 | unverified | pass | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 846 | 3,108,734 | 9.9 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 2,057 | 7,697,870 | 9.8 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 450 | 1,768,176 | 9.3 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 946 | 3,832,854 | 9.0 | pass | fail | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 17,510 | 76,584,702 | 8.3 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 885 | 4,025,765 | 8.0 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,077 | 59,662,043 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 3,649 | 16,650,032 | 8.0 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | FCUSDT nan reward tokens ['0x056b269eb1f75477a8666 | 3,217 | 14,847,140 | 7.9 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 265 | 1,240,870 | 7.8 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 299 | 1,406,928 | 7.8 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 277 | 1,307,215 | 7.7 | pass | pass | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 330 | 1,567,459 | 7.7 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 774 | 3,689,900 | 7.7 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 576 | 2,770,758 | 7.6 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,876 | 98,423,822 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 505 | 2,644,355 | 7.0 | fail | unverified | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 317 | 1,662,757 | 7.0 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.90%/yr over 90 d, TVL $1,372,983, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.33%/yr over 90 d, TVL $1,240,870, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- curve-dex (Ethereum) PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb3306d119CC77: 6.82%/yr over 90 d, TVL $1,307,215, pool 227d976d-035c-4be3-83a9-70a6135f9c18

## Governance proposals mentioning incentives (last 45d, newest 25)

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
- cratos.eth: [closed] CIP-47 With respect to the current reward standard, should we consider extending the deadline to Dece https://snapshot.org/#/cratos.eth/proposal/0xa78ac3f3390dc64a559a5a4e3b6f2ea0879173e3478bd8763f4f0f1ef3111536

## Prop-firm rule/price changes today: 907 pages

- **Topstep** https://www.topstep.com/: Proof of Payout / $2,210 / Proof of Payout
- **Blue Guardian** https://www.blueguardian.com/: $1,650.00 / $780.00 / $467.25
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $32M+ paid to traders as of Nov 2026. Plans currently from $17.90 a month on TruTik with code FFONE. / Up to 90% off, with sale prices on TruTik, WealthCharts and Tradovate. / Pick your platform. See your sale price.
- **E8 Markets** https://e8markets.com/: Average First Payout $5,841 / $81M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,764+ traders
- **Fintokei** https://fintokei.com/: evaluation, education, and real payouts.
- **BrightFunded** https://brightfunded.com/: Read how to request a payout / Read how to request a payout
- **The Trading Pit** https://thetradingpit.com/: More than $18 Million Paid to Our Traders.
- **trade-the-pool (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/trade-the-pool: 20% off all accounts + free account of the same size if reaching payout (first order only) excluding $100K and $200K Buying Power - Flex acc / 20% off all accounts + free account of the same size if reaching payout (first order only) excluding $100K and $200K Buying Power - Flex acc / Trade The Pool is a proprietary trading firm based in Israel, established in September 2022. It offers stock trading through a 1 Step progra
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Traders Launch is a proprietary trading firm based in the United States, established in November 2022. The firm offers futures and a 1 Step 
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries Firm Ov / The Trading Pit - Futures Instant - Instant 100K $559.20 / The Trading Pit - Futures Instant - Instant 50K $399.20
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $1,509.02
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / Real Recent Payouts / Rapid Payout auto-approved
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $485.01 / $485.01
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/8229993-restricted-countries-policy: 2% Price Limit Rule
- **Alpha Futures** https://help.alpha-futures.com/en/articles/9492048-consistency-rule: The 40% Consistency Rule states during the Qualified stage, profits from any single trading day cannot be greater than 40% of net profits ac / The 20% Consistency Rule states profits from any single trading day cannot be greater than 20% of net profits accumulated since last withdra
- **Blue Guardian** https://www.blueguardian.com/payouts: $10.00 / $10.00 / $10.00
- **FundedNext Futures** https://fundednext.com/cfds: $34.99 $59.99 / $ 100K / $549.99
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **The5ers** https://the5ers.com/faqs/: Bootcamp 6 Articles FAQ 29 Articles General 17 Articles High Stakes 13 Articles Hyper Growth 8 Articles New Program: ProGrowth 5 Articles NE
- **The5ers** https://the5ers.com/futures-faqs/: BlackArrow Demo Account 4 Articles Consistency Rule 7 Articles Day Trading new 16 Articles FAQs 22 Articles Payments 4 Articles Payouts 5 Ar
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,197 per payout. We provide top-notch support and superb trading conditions. Tr / 47m ago $100,000 Classic Markets +$1,550 / 47m ago $25,000 Futures +$480
- **E8 Markets** https://e8markets.com/legal/affiliate: (n) Qualification Threshold: At least USD $5,000 in revenue and at least five (5) Unique Users generated by the Affiliate’s Discount Codes o
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,841
- **BrightFunded** http://www.brightfunded.com/: Read how to request a payout / Read how to request a payout
- **HyroTrader** https://hyrotrader.com/transparency/: $9,794,196 / $1,796,552 / $462,104
- **City Traders Imperium** https://citytradersimperium.com/cti-payout-proof/: CTI Payout Proof & Success Stories | CTI
- **City Traders Imperium** https://citytradersimperium.com/balance-based-drawdown-explained/: Balance-Based Drawdown: Get More Trading Breathing Room | CTI / Since 2018, we’ve taken a different approach. While other firms create moving targets with equity-based calculations, we use balance-based d
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/835084-cfd-prime-swing-rules: CFD Prime (Swing) 2-Phase ($5K–$50K) / CFD Prime (Swing) 2-Phase ($100K)
- **DayTraders** https://daytraders.com/payouts: $3,000 / $2,000 / $1,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,348,491 / Nov 26 $5,348,491 paid to date / Requested $878
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **Traders Launch** https://traderslaunch.com/pricing: $159 / $299 / $599
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **Topstep** https://help.topstep.com/en/articles/8284204-what-is-the-maximum-loss-limit: $500 Challenge
- **Topstep** https://help.topstep.com/en/articles/13350348-topstep-holiday-trading-hours: Staying Outside the 2% Price Limit Zone
- **Topstep** https://help.topstep.com/en/articles/18466040-topstep-challenges: Pass Round 2. Activate the Payout Round in your Dashboard (allow up to 15 minutes), then trade to hit your Profit Target again. Challenge pr / *Except the Starter Challenge and Launchpad Challenge, which both include 2 free Resets. / No. How you trade a Challenge has no effect on your eligibility to be called up to Live. If you're called up based on your Express Funded Ac
- **Topstep** https://help.topstep.com/en/articles/12060405-back2funded-rules-guidelines-and-how-it-works: Topstep Payout Policy
- **Topstep** https://help.topstep.com/en/articles/8284108-how-to-identify-the-futures-front-month-contract: Staying Outside the 2% Price Limit Zone
- **Topstep** https://help.topstep.com/en/articles/8284179-quantower-connection-instructions: If you can’t sign in, reset your TopstepX password here . / ​ Tip: Open the reset link in an incognito window. Otherwise, you may be redirected to the new Universal Login page.
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,534.61 / $1,533.41 / $1,533.41
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 5K 7 payouts / 2 Signature 20K 6 payouts
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810140-cfd-plans: Applies to: CFD Instant Standard account rules CFD Instant Standard: no evaluation, 3% daily loss, 6% trailing drawdown, Guardian Shield, 20
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Eligible payout requests are processed within 24 business hours. Payouts aren't processed at weekends or on holidays.
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426719-prohibited-trading-strategies: Hedging and automation at a glance / HFT and arbitrage bots not allowed / High-frequency trading and arbitrage bots
- **FTMO** https://ftmo.com/en/faq/how-many-accounts-can-i-have/: The number of active FTMO Instant Account products is limited to one per trader .
- **The5ers** https://the5ers.com/faqs/how-does-the-bootcamp-program-work/: Once the 3 challenge phases have been completed, the trader will start trading on a Pro account and be eligible for a profit split. / Maximum number of active accounts per trader: 4 ( 1 $250K account + 1 $100K account, 2 $20K accounts). Each account must have a different tr / The first payout can be requested 14 days after receiving a Pro account, and every 2 weeks after that.
- **The5ers** https://the5ers.com/faqs/how-does-the-bootcamp-scaling-plan-work/: The Bootcamp scaling plan grows your account every time you hit 5% profit on your Pro account. With each 5% milestone, both your balance and
- **BrightFunded** https://www.brightfunded.com/: Read how to request a payout / Read how to request a payout
- **BrightFunded** https://brightfunded.com/futures: Starting at $78 / Starting at $72 / Starting at $78
- **City Traders Imperium** https://citytradersimperium.com/what-is-drawdown-in-prop-trading/: What Is Drawdown In Prop Trading? Types, Rules & How To Manage It | CTI
- **City Traders Imperium** https://citytradersimperium.com/meet-xing/: Xing: Achieving Trading Success With A Fully Automated EA | CTI / A Journey of Optimization and Automation In this insightful interview, we meet a remarkable trader who has successfully… / Field Details Program CTI Evaluation Result PASSED ✅ Risk-to-Reward Strict 1:3 Target Relative Drawdown Under 4% (maintained over…
- **City Traders Imperium** https://citytradersimperium.com/meet-uger/: Vil’s Journey: From Hospitality to 10K Weeks. A Path to Consistency and Success / Field Details Program CTI Funded Account Result PASSED ✅ Account Size $100,000 Weekly Earnings $10,000 in a single… / Field Details Program CTI Challenge Result PASSED ✅ Account Size $100,000 Experience 10+ years (since 2009) Risk Per…
- **City Traders Imperium** https://citytradersimperium.com/meet-vil/: Field Details Program CTI Challenge Result PASSED ✅ Account Size $100,000 Experience 10+ years (since 2009) Risk Per… / Xing: Achieving Trading Success with a Fully Automated EA
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/9453455-are-there-currently-any-discounts: For the Black Friday promotion, our team also prepared account drops for 5,000 users. Make sure you are registered, verified, and not from a
- **FuturesElite** https://faq.futureselite.com/en/articles/17584947-consistency-rules-explained: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/18424959-instant-reset-fees: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/17585494-about-futureselite-and-support: How payouts are processed
- **The Trading Pit Futures** https://support.thetradingpit.com/en/articles/836079-futures-prime-rewards: $2,000 / $2,500 / $3,000
- **DayTraders** https://daytraders.com/help/articles/17704146-dt-wallet-faq: Trail Payouts
- **DayTraders** https://daytraders.com/help/articles/17697924-live-scaling: Live Payouts
- **DayTraders** https://daytraders.com/help/articles/17704079-supported-platforms: Getting Started: From Sign-Up to First Payout
- **DayTraders** https://daytraders.com/help/articles/18352323-holiday-calendar-2027: EOD Payouts
- **Breakout** https://breakoutprop.com/: $90M+ / $90M+
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: STRAIGHT TALK Yes, Rapid uses intraday trailing drawdown. / The Drawdown Doesn't Trail Forever / Intraday trailing drawdown only applies while building your safety buffer.
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $10.00 / $10.00 / $10.00
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **E8 Markets** https://e8markets.com/e8-traders-stories: 2h ago $100,000 Classic Markets +$1,550 / 2h ago $25,000 Futures +$480 / 2h ago $50,000 Futures +$800
- **HyroTrader** https://hyrotrader.com/transparency/: 19 hours ago Solana 5BWAkK…x1EtMn $645.31 Solscan / 19 hours ago Solana 5f965i…Kuf6bp $1,235.90 Solscan / 19 hours ago Solana JawkzW…5AqLPK $1,377.12 Solscan
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **Earn2Trade** https://help.earn2trade.com/en/articles/5372687-how-does-end-of-day-drawdown-work: How Does Drawdown Work on an Access LiveSim® Account?
- **Earn2Trade** https://help.earn2trade.com/en/articles/3849975-what-is-the-maintain-consistency-rule: The Maintain Consistency rule applies to the Trader Career Path® evaluation, the Gauntlet Mini™ evaluation, and the Access evaluation, with  / Using the same example, if you profit $1,200 in one day, that's 40% of $3,000. You can calculate how much profit you need to maintain consis / On a 50K Access evaluation, the profit target is $3,000, and 40% of $3,000 is $1,200. If you make $1,500 in a single day, that day represent
- **Goat Funded Futures** https://help.goatfundedfutures.com/trading-rules.html: On CME holidays and shortened sessions the market can close early. The automatic close at 15:55 CT doesn't run before an early close, so ple / On CME holidays and shortened sessions the market can close early. The automatic close at 15:55 CT doesn't run before an early close, so ple
- **Earn2Trade** https://www.earn2trade.com/: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE / Grow step by step with Trader Career Path®, go straight to your target size with The Gauntlet Mini™, or keep it straightforward with Access. / Choose a $25K, $50K, or $100K evaluation and grow your funded trading account up to $400K as you hit profit targets and withdraw your profit
- **Top One Futures** https://www.toponefutures.com/: Start for just  $39 / Daily payouts / $98
- **Funded Futures Network** https://fundedfuturesnetwork.com/: Max: a 50K comes to $53.40. The 250K, our largest, is $197.40. / Steady: a 50K comes to $68.70.
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Daily Payouts. Funded EOD Drawdown. / The daily payout plan traders have been asking for. EOD drawdown in funded. No DLL (yes with add-on). / Profit Split 90% 80%
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Hit the profit target across at least two trading days. Stay under the EOD trailing drawdown. / Trade with no daily loss limit and no consistency rule. Payouts unlock 14 days from your first trade, with a $1,000 minimum and up to $100,0 / What's the difference between Pro and Rapid? Rapid is available in four sizes ($25K–$150K) and pays daily on sim with a 90/10 split using in
- **Blue Guardian** https://www.blueguardian.com/payouts: $10.00 / $10.00 / $10.00
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE
- **Earn2Trade** https://www.earn2trade.com/customer-support-policy: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FundedNext Futures** https://fundednext.com/aml-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/blog/is-elite-trader-funding-sim-funded-the-truth-about-our-funding-model: Elite Trader Funding uses sim-funded accounts as a structured progression path to real market capital. After passing an evaluation with no t / Over $13M has been paid out to traders across both sim and live accounts / The sim-to-live path protects both traders and the firm while rewarding consistency
- **E8 Markets** https://e8markets.com/e8-traders-stories: 3h ago $100,000 Classic Markets +$1,550 / 3h ago $25,000 Futures +$480 / 3h ago $50,000 Futures +$800
- **HyroTrader** https://hyrotrader.com/transparency/: 20 hours ago Solana 5BWAkK…x1EtMn $645.31 Solscan / 20 hours ago Solana 5f965i…Kuf6bp $1,235.90 Solscan / 20 hours ago Solana JawkzW…5AqLPK $1,377.12 Solscan
- **Funded Futures Network** https://fundedfuturesnetwork.com/faq: Max: a 50K comes to $53.40. The 250K, our largest, is $197.40. / Steady: a 50K comes to $68.70.
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: Max: a 50K comes to $53.40. The 250K, our largest, is $197.40. / Steady: a 50K comes to $68.70.
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: Trail Drawdown
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,509.02 / $1,111.71 / $2,301.52
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **Elite Trader Funding** https://elitetraderfunding.com/blog/elite-trader-funding-payout-cap-explained-why-25k-isnt-your-ceiling: Elite Trader Funding Payout Cap Explained: Why $25K Isn't Your Ceiling | Elite Trader Funding / Elite Trader Funding Payout Cap Explained: Why $25K Isn't Your Ceiling / Elite Trader Funding Payout Cap Explained: Why $25K Isn't Your Ceiling
- **DayTraders** https://daytraders.com/help/articles/17704146-dt-wallet-faq: Static Payouts
- **DayTraders** https://daytraders.com/help/articles/17697922-live-accounts: S2L Drawdown
- **DayTraders** https://daytraders.com/help/articles/18352323-holiday-calendar-2027: Static Payouts
- **Topstep** https://www.topstep.com/: $4,345 / Proof of Payout / $2,500
- **Tradeify** https://tradeify.co/: Trade 24/7 with static drawdown and uncapped payouts. Use code “LAUNCH” / Inter Miami Static drawdown • Daily payouts / Hit 3 approved payouts to qualify for Tradeify Elite - the best live program in prop. Real, live capital with performance rewards up to $18,
- **Elite Trader Funding** https://elitetraderfunding.com/: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **E8 Markets** https://e8markets.com/: $81M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,796+ traders
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading - Static Prime - 1-step - 25K $396.00 / $495.00 / Ylos Trading - Instant Funding - 300K $999.00
- **Traders Launch** https://traderslaunch.com/: Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Get TL Drops from $59
- **The5ers Futures** https://the5ers.com/futures/: $97 One-Time / $57 One-Time / $97 One-Time
- **Topstep** https://www.topstep.com/terms-of-use: A Challenge Account is a Simulated Account purchased or otherwise made available under the Topstep Labs program or another evaluation challe
- **Topstep** https://help.topstep.com/en/articles/8284233-topstep-payout-policy: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/collections/5836609-topstep-program: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284099-topstep-program-overview: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284197-trading-combine-parameters: Topstep Limited Products
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 2 Signature 5K 7 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / Payout auto-approved / $1,262.38
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,512.00 / $1,810.80 / $2,321.10
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $806.35 / $2,752.18 / $2,624.00
- **Blue Guardian** https://www.blueguardian.com/payouts: $35,325.00 / $2,182.50 / $2,182.50
- **Earn2Trade** https://www.earn2trade.com/access: How much does an evaluation reset cost? A reset costs $5 less than the price you paid for that evaluation, on every account size. The price 
- **Top One Futures** https://www.toponefutures.com/coupon-code-pricing: $39 / Unlimited $35 resets / Limited time offer
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/elite: Payout timing Per payout cycle once you are eligible. A 48-hour guarantee covers approval of eligible Rewards and the start of eligible LIVE / How you get there Pass an evaluation, or buy Direct to Funded. Considered at 1 Reward, 5 Active Trading Days, or $1,000 in Rewards, whicheve / ETF monitors traders across every account type to find the ones ready for live markets. You're considered for LIVE ELITE once you reach 1 Re
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: Once you are Elite Sim-Funded and eligible, you request payouts from your dashboard. Each payout cycle has a $100 minimum and a maximum that / You keep requesting cycle after cycle until your cumulative payouts reach $25,000 per trader. That is not a wall. It is a doorway. Hit it an / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/active-trade-days: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/evaluations: The moment you pass, you unlock an Elite Sim-Funded account . You trade a simulated funded account, keep up to 100% of your profits, and req / Keep stacking payouts and at $25,000 in cumulative withdrawals per trader you graduate to LIVE ELITE : our own capital in a live broker acco
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **E8 Markets** https://e8markets.com/e8-traders-stories: 8h ago $25,000 Classic Markets +$282 / 8h ago $50,000 Classic Markets +$480 / 8h ago $2,000 Perpetual +$100
- **HyroTrader** https://hyrotrader.com/transparency/: $9,794,387 / $1,516 / $462,296
- **DayTraders** https://daytraders.com/payouts: $1,000 / $1,900 / $1,000
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,350,593 / Dec 26 $5,350,593 paid to date / Requested $1,800
- **Traders Launch** https://traderslaunch.com/pricing: Get Funded Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Get Funded Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Get Funded Evaluation and funded accounts operate in a simulated trading environment. Payouts are real.
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **Topstep** https://www.topstep.com/terms-of-use/: A Challenge Account is a Simulated Account purchased or otherwise made available under the Topstep Labs program or another evaluation challe
- **Topstep** https://help.topstep.com/en/articles/8284225-how-to-ensure-i-am-not-trading-within-2-of-a-price-limit: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/12578731-how-kyc-identity-verification-works: Topstep Payout Policy
- **Topstep** https://help.topstep.com/en/articles/10406542-what-is-responsible-trading: What is a Reset?
- **Topstep** https://help.topstep.com/en/articles/8284116-am-i-eligible-to-trade-with-topstep: Topstep Limited Products
- **Topstep** https://help.topstep.com/topstep-llc/en/articles/8284197-trading-combine-parameters: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284204-what-is-the-maximum-loss-limit: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284207-what-is-the-daily-loss-limit-and-what-happens-if-i-exceed-it: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/10406542-what-topstep-means-by-trade-responsibly: What is a Reset?
- **Topstep** https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/15520357-topstep-labs: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/18466040-topstep-challenges: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/12060405-back2funded-rules-guidelines-and-how-it-works: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284223-what-is-the-scaling-plan: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/10490293-daily-loss-limit-in-the-trading-combine-and-express-funded-account: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284116-eligibility-faq: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/10370307-reset-purchase-limits: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/13613539-risk-adjustments-high-risk-high-volatility: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/12578731-how-identity-verification-works: Topstep Payout Policy
- **Topstep** https://help.topstep.com/en/articles/8284225-staying-outside-the-2-price-limit-zone: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/8284211-economic-releases: Topstep Limited Products
- **Topstep** https://help.topstep.com/en/articles/14434175-topstepx: TopstepX: Price Alerts
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,600.00 / $800.00 / $1,262.38
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 2 Signature 5K 7 payouts / 3 Signature 20K 6 payouts
- **Tradeify** https://tradeify.co: Trade 24/7 with static drawdown and uncapped payouts. Use code “LAUNCH” / Inter Miami Static drawdown • Daily payouts / Hit 3 approved payouts to qualify for Tradeify Elite - the best live program in prop. Real, live capital with performance rewards up to $18,
- **Earn2Trade** https://help.earn2trade.com/en/articles/3292356-what-is-a-trailing-drawdown: How Does Drawdown Work on an Access LiveSim® Account?
- **Elite Trader Funding** https://elitetraderfunding.com/help/how-the-dtf-plan-works: ATDs don’t need to be consecutive: any qualifying day counts, even with days off in between. Before you can request a Reward, you need the A / DTF accounts are subject to a maximum total reward of $25,000, which applies per trader across all of your accounts combined (not per accoun
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with 
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12916577-ascent-account-specs-rules-targets: Drawdown Types: EOD vs. Trailing Explained
- **Traders Launch** https://traderslaunch.com/crypto: Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Get Funded Evaluation and funded accounts operate in a simulated trading environment. Payouts are real. / Get Funded Evaluation and funded accounts operate in a simulated trading environment. Payouts are real.

## Page changes today: 935

- Topstep (firm) https://www.topstep.com/: +185 / -202 lines
- MyFundedFutures (firm) https://myfundedfutures.com/: +1 / -2 lines
- Tradeify (firm) https://tradeify.co/: +3 / -3 lines
- TradeDay (firm) https://www.tradeday.com/: +2 / -2 lines
- Alpha Futures (firm) https://alpha-futures.com/: +1 / -1 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +14 / -14 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +53 / -106 lines
- FTMO (firm) https://ftmo.com/en/: +3 / -3 lines
- FTMO (firm) https://ftmo.com/en/faq/: +3 / -3 lines
- Breakout (firm) https://breakoutprop.com/: +2 / -2 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +14 / -14 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- Maven Trading (firm) https://maventrading.com/: +7 / -19 lines
- Alpha Capital Group (firm) https://alphacapitalgroup.uk/: +7 / -1 lines
- Fintokei (firm) https://fintokei.com/: +4 / -4 lines
- BrightFunded (firm) https://brightfunded.com/: +53 / -53 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +8 / -9 lines
- The Trading Pit (firm) https://thetradingpit.com/: +5 / -5 lines
- City Traders Imperium (firm) https://citytradersimperium.com/: +0 / -3 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +174 / -175 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +62 / -60 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +6 / -2 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +48 / -1 lines
- Morpho (docs) https://docs.morpho.org/: +8 / -7 lines
- Kamino (docs) https://docs.kamino.finance/: +18 / -18 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +3 / -4 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +1 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +3 / -3 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +6 / -6 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +3 / -4 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +15 / -20 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +3 / -3 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +3 / -3 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +1 / -1 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +3 / -4 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +10 / -18 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +5 / -5 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 11

### Extreme funding (2)
- BERA: funding -398%/yr, open interest $2,205,846 https://app.hyperliquid.xyz/trade/BERA
- XTEN: funding +122%/yr, open interest $5,529,759 https://app.hyperliquid.xyz/trade/XTEN

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- arbitrum: Rewarding Active Delegates - November 2026 Results https://forum.arbitrum.foundation/t/rewarding-active-delegates-november-2026-results/31798
- lido: 2027 Ecosystem Grant Request (EGG) of $35M Baseline: Executing GOOSE-4 https://research.lido.fi/t/2027-ecosystem-grant-request-egg-of-35m-baseline-executing-goose-4/12237

### Perp-venue volume surges (2)
- BYDFi (Futures): 24h volume $7,163,662,136, 12.0x the level 7+ days ago 
- Helix (Futures): 24h volume $45,726,722, 2.6x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (4)
- 1inch Fusion resolvers: changed: How to Delegate your voting power for governance / Execute Fusion, Fusion+, and Limit Orders https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home
- CoW solver rewards (docs source): changed: - Gnosis Chain, Avalanche, Polygon, Linea, Ink, Plasma, and Robinhood: $$\beta = 100\%$$ / - Robinhood: $$1 \;\textrm{bps}$$ https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/reference/core/auctions/rewards.md

### Source health
- N1 stablecoins: 470
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 633 transfers, COW price 0.09950089799999999, $749,215 to 52 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $60607.74
- N10 wick paper (#389 S2c): 0 fills since 2026-12-01 (179 live perps checked)
- N10b wick paper (#520 S2c): 0 fills since 2026-12-01
- N10c minute check: no fills in the last 3 days
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 0 trades since 2026-12-01
- N15 Paradex wick paper (#636): 0 fills since 2026-12-01 (66 Paradex perps)
- N16 dTAO snapshots (#627/#626): 1 days logged (today already done)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 0 fills since 2026-12-01
- N19 #529 on Luno MY (D5): 0 fills since 2026-12-01 (53 MYR pairs)
- N20 HyperEVM gaps (NF29 S2): trades logged 13763, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 85
- N22 DEX new-pool bids (NF42): pools known 815, scored today 20, fills today 0
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 1 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 2 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 5 on pages today, 5 new
- NEW Topstep: 50% off   https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions
- NEW Topstep: 50% off  until December 7, 2026 https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions
- NEW Topstep: 15% off   https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions
- NEW Topstep: 20% off   https://help.topstep.com/en/articles/14289835-topstep-pricing-and-payment-questions
- NEW Topstep: 20% off   https://www.topstep.com/affiliate-terms-and-conditions
