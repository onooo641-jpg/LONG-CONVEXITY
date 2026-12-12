# Radar summary 2026-12-12

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9237
- S1 reward pools: 1244
- S3 Merkl live: 765
- S4 governance hits: 60
- pages fetched ok: 1978
- pages total: 2026
- candidates surviving to ranking: 83
- of which all five filter parts verified: 21
- near-miss rows total: 30646

## Near-miss by stage/reason (top)

- first_pass / below threshold: 29430
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 309
- quality / DefiLlama outlier flag: 306
- filter / F4 price exposure, needs hedge: 194
- filter / F5 TVL < $1,000,000: 136
- deep / F2 not long-lived: 62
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
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,723 | 9,623,627 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 946 | 2,072,868 | 16.7 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 6,373 | 16,951,561 | 13.7 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,730,323 | 13.5 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 282 | 1,031,889 | 10.0 | pass | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 701 | 2,839,553 | 9.0 | pass | unverified | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 531 | 2,174,827 | 8.9 | fail | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 331 | 1,369,538 | 8.8 | pass | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 677 | 3,007,103 | 8.2 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 499 | 2,232,646 | 8.2 | pass | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,777 | 62,858,357 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,984 | 50,113,077 | 8.0 | unverified | pass | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,402 | 6,601,319 | 7.8 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 713 | 3,372,344 | 7.7 | pass | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 237 | 1,144,044 | 7.6 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 526 | 2,710,737 | 7.1 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 21,362 | 111,388,764 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Xlayer | GTUSDCE nan reward tokens ['0xb6ceceab302e2e494895 | 2,776 | 14,604,798 | 6.9 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 937 | 5,058,121 | 6.8 | pass | pass | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 234 | 1,272,827 | 6.7 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 542 | 3,032,450 | 6.5 | pass | pass | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 469 | 2,710,738 | 6.3 | fail | fail | True | True | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 931 | 5,550,160 | 6.1 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | SATCUSDC nan reward tokens ['0xa12cc123ba206d4031d | 701 | 4,187,533 | 6.1 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | USDC-RLUSD nan reward tokens ['0xd533a949740bb3306 | 2,165 | 13,015,548 | 6.1 | pass | unverified | True | True | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 13.95%/yr over 90 d, TVL $1,144,044, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.53%/yr over 90 d, TVL $8,586,940, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.01%/yr over 90 d, TVL $2,232,646, pool 0fce1c82-7429-451f-a41f-301fb9b28075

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

## Prop-firm rule/price changes today: 176 pages

- **Topstep** https://www.topstep.com/: $7,000 / $2,400 / $3,000
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $33M+ paid to traders as of Dec 2026. Plans currently from $17.90 a month on TruTik with code FFONE. / Get funded from $17.90 See how it works / Up to 90% off, with sale prices on TruTik, WealthCharts and Tradovate.
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 43,247+ traders
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 26 Offers 0 Announcements 3 Payouts New Discussions 0
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Overview Challenges 5 Reviews 12 Offers 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries Firm Ov
- **Traders Launch** https://traderslaunch.com/: $1,016.80 / $464.36 / $450
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: Accounts purchased before Dec 10, 2026: if every account in that day's requests was purchased before Dec 10, 2026 and the day's total is les
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $1,531.86
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S
- **Blue Guardian** https://www.blueguardian.com/payouts: $1,746.00 / $1,746.00 / $1,746.00
- **FundedNext Futures** https://fundednext.com/cookie-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,153 per payout. We provide top-notch support and superb trading conditions. Tr / 12h ago $50,000 Classic Markets +$100 / 17h ago $10,000 Perpetual +$103
- **HyroTrader** https://hyrotrader.com/transparency/: $10,027,314 / $1,923,397 / $1,491
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: �pj�y2���Q��n��T Y6pa!�z�x��ғ�J��OR ̆e�v�ud�.`5$0j��
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/: 2 How Do I Request a Payout? / 5 Max Daily Drawdown (MDD)
- **City Traders Imperium** https://citytradersimperium.com/what-is-a-funded-trader-program-all-you-need-to-know/: Trade with a firm’s capital, not your own. If you’ve got the skill — but not the bankroll — these programs are your shortcut to a profession / Profit split can reach 90%—and in some programs 100%—once evaluation targets are met. / Breaching max-drawdown or banned-strategy rules ends funding instantly, so tight risk control is critical.
- **DayTraders** https://daytraders.com/payouts: $1,000 / $3,500 / $3,000
- **Traders Launch** https://traderslaunch.com/results: $1,016.80 / $464.36 / $450
- **DayTraders** https://daytraders.com/help/articles/17704089-trading-hours-holidays-and-overnight-positions: Getting Started: From Sign-Up to First Payout
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,209.86 / $2,398.40 / $1,238.78
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12109396-comprehensive-faq-live-accounts-at-myfunded-futures: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: You need to pass identity verification (KYC) before you can request a payout, and you sign the Trader Agreement before your first payout. Se / You need to pass identity verification (KYC) before you can submit a payout request. We email you the invite shortly before your payout date / If your payout is past the window, the cause is almost always a pending review with our risk team. You will have been contacted, so check yo
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $1,158 / $526 / $2,465
- **City Traders Imperium** https://citytradersimperium.com/optimizing-payouts-scaling/: Optimizing Payouts And Scaling With The 1-Step Challenge | CTI / › Optimizing Payouts and Scaling with the 1-Step Challenge / Optimizing Payouts and Scaling with the 1-Step Challenge
- **City Traders Imperium** https://citytradersimperium.com/how-to-pass-a-funded-account-challenge/: Step 10: When to Request Verification & Payout / What if you could eliminate that pressure? Some prop firms (such as City Traders Imperium) offer unlimited time to pass their challenges , s / Follow our exact 10-step system that consistently gets traders funded.
- **City Traders Imperium** https://citytradersimperium.com/helpcenter/articles/12879000-how-do-i-request-a-payout/: Standard first payout on the 1-Step and 2-Step Challenges.
- **City Traders Imperium** https://citytradersimperium.com/terms-conditions-of-service: Skill assessment programs and simulated demo trading services are provided exclusively by City Traders Imperium Limited, a company incorpora / Legal Disclosure: City Traders Imperium Limited provides access to simulated trading skill assessment programs designed solely for the evalu / No Client Funds / No Live Trading: Neither CTI FZCO nor City Traders Imperium Limited is a broker, dealer, exchange, or investment adviser, 
- **City Traders Imperium** https://citytradersimperium.com/meet-uger/: Recent Earnings $5,000 in 5 days / By January 2022, Uger had gained a deeper understanding of the market, leading to consistent profitability from spring 2022 onwards. He refi
- **City Traders Imperium** https://citytradersimperium.com/meet-vil/: › Vil’s Journey: From Hospitality to 10K Weeks. A Path to Consistency and Success / Vil’s Journey: From Hospitality to 10K Weeks. A Path to Consistency and Success / Account Size $100,000
- **City Traders Imperium** https://citytradersimperium.com/category/funded-traders/page/2/: Field Details Program CTI Evaluation Result PASSED ✅ Risk-to-Reward Strict 1:3 Target Relative Drawdown Under 4% (maintained over 11 months) / March 5, 2023 · 2 Min Read Roy: Letting Go of the P&L Helped Bounce Back from Drawdown / February 24, 2023 · 2 Min Read Nev: How He Automated His Way to Consistency and Success
- **City Traders Imperium** https://citytradersimperium.com/category/funded-traders/page/3/: October 8, 2022 · 4 Min Read Emmanuel Reveals His Secret to Making $7,000 in 30 Minutes / September 10, 2022 · 3 Min Read Funded Trader Blew 15 Accounts, Now He’s Managing $20K
- **FuturesElite** https://faq.futureselite.com/en/articles/17584947-consistency-rules-explained: Elite drawdown, daily loss limit and contracts
- **FuturesElite** https://faq.futureselite.com/en/articles/18424947-instant-rules-at-a-glance: 3 below $6,000 · 6 from $6,000 · 8 from $7,000 / 3 below $6,000 · 6 from $6,000 · 8 from $7,500 · 12 from $9,000
- **FuturesElite** https://faq.futureselite.com/en/articles/18424957-instant-payouts-and-cushion: Trading days restart from zero. You can request again after at least 1 day. Profit split: 90%, or 100% if you select the profit split add-on

## Page changes today: 106 with real text changes (79 navigation-only)

- Topstep (firm) https://www.topstep.com/: +114 / -114 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +35 / -35 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- The5ers (firm) https://the5ers.com/: +5 / -5 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +4 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +31 / -31 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +7 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +6 / -6 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +1 / -1 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +1 / -1 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +9 / -10 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Traders Launch (firm) https://traderslaunch.com/: +78 / -66 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +10 / -10 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +16 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +16 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +16 / -33 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +14 / -14 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +16 / -16 lines
- MyFundedFutures (firm_sub) https://help.myfundedfutures.com/en/articles/8230009-news-trading-policy: +0 / -1 lines
- Blue Guardian (firm_sub) https://www.blueguardian.com/payouts: +17 / -17 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cfds: +0 / -4 lines
- FundedNext Futures (firm_sub) https://fundednext.com/cookie-policy: +44 / -18 lines
- E8 Markets (firm_sub) https://e8markets.com/e8-traders-stories: +73 / -73 lines
- Audacity Capital (firm_sub) https://audacitycapital.co.uk/funded-trader-program/: +20 / -20 lines
- HyroTrader (firm_sub) https://hyrotrader.com/transparency/: +17 / -17 lines
- Crypto Fund Trader (firm_sub) https://cryptofundtrader.com/refund-policy/: +60 / -51 lines
- City Traders Imperium (firm_sub) https://citytradersimperium.com/helpcenter/: +6 / -7 lines
- City Traders Imperium (firm_sub) https://citytradersimperium.com/what-is-a-funded-trader-program-all-you-need-to-know/: +31 / -2 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 4

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Malaysia access / bot-role docs / market-maker programme changes (3)
- BNM financial consumer alert list: changed: Perlindungan Tenang / Perlindungan Tenang https://www.bnm.gov.my/financial-consumer-alert-list
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 50 transfers, COW price 0.0808575275, $597,799 to 22 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 2}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47875.271152999994
- N10 wick paper (#389 S2c): 193 fills since 2026-12-01; mean net -3.22%; paper P&L $-226; new today 2
- N10b wick paper (#520 S2c): 162 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 355 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 6 fills since 2026-12-01; mean net -6.07%
- N14 hourly cascade paper (#569 S2c): 240 trades since 2026-12-01; mean net -1.52%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 12 days logged; 138 subnets today (block 9707694)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 1003 fills since 2026-12-01; mean net -3.79%; by venue {'aster': 555, 'extended': 264, 'backpack': 77, 'pacifica': 64, 'dydx': 43}
- N19 #529 on Luno MY (D5): 76 fills since 2026-12-01; mean net 1.15%
- N20 HyperEVM gaps (NF29 S2): trades logged 39739, HL minutes 7803 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 373
- N22 DEX new-pool bids (NF42): pools known 1881, scored today 19, fills today 10
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 9 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
