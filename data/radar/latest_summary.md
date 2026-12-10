# Radar summary 2026-12-10

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9220
- S1 reward pools: 1225
- S3 Merkl live: 725
- S4 governance hits: 57
- pages fetched ok: 1965
- pages total: 2012
- candidates surviving to ranking: 78
- of which all five filter parts verified: 19
- near-miss rows total: 29050

## Near-miss by stage/reason (top)

- first_pass / below threshold: 27867
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 303
- quality / DefiLlama outlier flag: 301
- filter / F4 price exposure, needs hedge: 192
- filter / F5 TVL < $1,000,000: 132
- deep / F2 not long-lived: 60
- deep / F1 reward not persistent: 58
- quality / implausible APR > 1000%: 36
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 15
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-22): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,717 | 9,614,288 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 946 | 2,071,732 | 16.7 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 6,288 | 16,682,986 | 13.8 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 641 | 1,728,454 | 13.5 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 728 | 2,725,463 | 9.7 | pass | unverified | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 331 | 1,369,341 | 8.8 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 487 | 2,075,978 | 8.6 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 698 | 3,031,438 | 8.4 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,526 | 6,639,759 | 8.4 | fail | fail | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 515 | 2,268,301 | 8.3 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 735 | 3,244,473 | 8.3 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 6,490 | 29,612,387 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 8,203 | 37,425,244 | 8.0 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 546 | 2,611,785 | 7.6 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 241 | 1,157,605 | 7.6 | pass | pass | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,273 | 6,404,662 | 7.3 | fail | fail | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 19,896 | 103,743,247 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Xlayer | GTUSDCE nan reward tokens ['0xb6ceceab302e2e494895 | 2,385 | 12,505,651 | 7.0 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 487 | 2,611,787 | 6.8 | fail | fail | True | True | unverified-onchain |
| current | Sui | USDC MainMarket reward tokens ['0x0000000000000000 | 2,465 | 13,372,546 | 6.7 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 556 | 3,031,762 | 6.7 | pass | pass | True | True | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 23,911 | 131,010,815 | 6.7 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 962 | 5,690,985 | 6.2 | pass | pass | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,001 | 5,957,062 | 6.1 | fail | fail | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 226 | 1,391,503 | 5.9 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.14%/yr over 90 d, TVL $1,157,605, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.53%/yr over 90 d, TVL $8,497,546, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.99%/yr over 90 d, TVL $2,075,978, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Allocate 150k in stables from treasury to grants council msig for current and future audit payments https://snapshot.org/#/sdcrv-gov.eth/proposal/0xd9fb291272a7362b8285658af2664b12fc3c749b68aa5b148184a8d5a5713128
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
- cowgrants.eth: [closed] Grant Application: CoW BYOS Security Audit https://snapshot.org/#/cowgrants.eth/proposal/0x3357a1a4f928a337883e7fbbe01d2235067c3e7a2a2e4a2696bb9aaebfce9038
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswap-NG pool: DOLA/sinvUSD [ https://snapshot.org/#/sdcrv-gov.eth/proposal/0xb6192d05068cf9ebecb2c52057c267e3f3817a1dda8f89e2db623122c68de76e
- sdcrv-gov.eth: [closed] Update gauge implementations on the stableswap-ng, twocrypto-ng and tricrypto-ng factories and on the https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3c0e84ef6ae492abe2b54aede41e4555ca7907f364aad46f0f613540ecfe7410
- sd-yieldbasis.eth: [closed] 63# Move 2.5M YB to a multisig managing incentives for the YB/crvUSD pair https://snapshot.org/#/sd-yieldbasis.eth/proposal/0xefe4c53029244c091751001b65b884cefc6199cb0ec6a7a2dddb64c5a9f0f97f

## Prop-firm rule/price changes today: 426 pages

- **Topstep** https://www.topstep.com/: $2B+ / $4,480 / $1,629
- **Breakout** https://breakoutprop.com/: $100M+ / $100M+
- **FXIFY** https://fxify.com/: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **Elite Trader Funding** https://elitetraderfunding.com/: Elite Trader Funding is a futures prop firm that helps traders get funded to trade. Choose from six trading evaluations, prove your strategy / The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **E8 Markets** https://e8markets.com/: $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,675+ traders
- **Crypto Fund Trader** https://cryptofundtrader.com/: ��h��hV�:��:��Q�9�M �4��hA ��΋r Q�z{N�6DiVj��(|�V.�ѭ�A3@�񿰸cА���W�x+z���>����{����ԍY��Ӟ�����lM]��~4y�.d��Ǽ�K~$1 sٳ$�l�I�*Huwx=�m}�k�oq{
- **blueberry-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/blueberry-futures: Overview Challenges 8 Reviews 4 Offers 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **finotive-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/finotive-futures: Overview Challenges 8 Reviews 3 Offers 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Overview Challenges 20 Reviews 27 Offers 0 Announcements 3 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Overview Challenges 17 Reviews 29 Offers 1 Announcements 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ / at each payout request, at least 70% of closed trades and at least 70% of net profit in the cycle must come from trades held longer than 1 m
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Overview Challenges 8 Reviews 8 Offers 0 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **trade-the-pool (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/trade-the-pool: Overview Challenges 11 Reviews 5 Offers 2 Announcements 3 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Overview Challenges 27 Reviews 75 Offers 0 Announcements 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ / No consistency requirement.
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Overview Challenges 18 Reviews 9 Offers 3 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: Overview Challenges 12 Reviews 22 Offers 2 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: Overview Challenges 8 Reviews 0 Offers 1 Announcements 1 Payouts New Discussions 0
- **the5ers-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the5ers-futures: Overview Challenges 4 Reviews 9 Offers 1 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: 35% off all Instant accounts + Free $5K CFD Instant Account after first reward / 35% off all Instant accounts + Free $5K CFD Instant Account after first reward / Overview Challenges 5 Reviews 11 Offers 2 Payouts New Discussions 0
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Overview Challenges 24 Reviews 88 Offers 1 Announcements 4 Payouts New Discussions 0 / Firm Overview Instruments and Assets Leverage Commissions Consistency Rules Firm Rules Challenges Payout Policy Restricted Countries AI Summ
- **Goat Funded Futures** https://goatfundedfutures.com/: $64 / $85 / $136
- **Traders Launch** https://traderslaunch.com/: Largest Payout Shown $5,723.12 / $5,723.12 / $567.66
- **Topstep** https://help.topstep.com/en/articles/15520357-topstep-labs: New! The $25K, $50K, $100K, and $150K Static Trading Combines, and $250K Freedom Trading Combine, are all now available for purchase any tim / ​ 👉 All Payouts, whether earned through Labs accounts or not, are subject to the 90/10 Profit Split. Learn more here: Payout Policy / Drop #014 features five account sizes. A static Maximum Loss Limit that never moves, even after requesting a Payout. No Daily Loss Limit, no
- **Topstep** https://www.topstep.com/topstep-prop: How do payouts work? Topstep gives you two paths to get paid. In a Challenge, hit your profit target twice, get paid up to $9,000, and keep  / What makes Topstep the leading futures prop firm? Topstep is a leading futures prop firm built to help traders become funded traders and get / Why do traders choose Topstep for futures prop trading? For 16 years, Topstep has funded traders, paid out billions, and built a trading pla
- **Topstep** https://help.topstep.com/en/articles/8284215-express-funded-account-parameters: You passed the Trading Combine® . Now it's time to trade for real Payouts . The Express Funded Account® (XFA) is the simulated funded-level 
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 1 Signature 20K 15 payouts / 2 Signature 20K 10 payouts / 3 Signature 10K 8 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $3,600.00 / $1,570.45 / $328.09
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Daily payouts. 90/10 split. Pass in as little as two days. Zero activation fees. The Rapid plan is built for active traders who don't want t / Same rules. Same 90/10 split. Same daily cadence. Pick the size that matches the contracts you actually trade. / Profit Target $3,000 for 50K
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: Rapid EOD Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,053.00 / $1,590.66
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Pro Plan — Up to $100K total Sim Funded payouts per user, Defined Path to Live Capital | MFFU / $4,630.40 / $5,870.88
- **Blue Guardian** https://www.blueguardian.com/payouts: $873.00 / $873.00 / $873.00
- **FundedNext Futures** https://fundednext.com/terms-of-service: 1.6. In the event of any conflict, discrepancy or inconsistency between (i) these Terms (main text) and (ii) any Policies, Rules, Annexes, F
- **FundedNext Futures** https://fundednext.com/privacy-policy: 9. Automated Processing, Profiling and Significant Decisions / This Privacy Notice (the "Notice") explains how FundedNext, together with its relevant affiliates and operating entities involved in the pro / complete identity verification, onboarding, due diligence, compliance screening or payout verification procedures;
- **FundedNext Futures** https://fundednext.com/cookie-policy: Cookies are small files that are stored on your device and that help us collect information about your activities. In particular, cookies al / Most browsers automatically accept cookies by default. You can get more information about setting up cookies for the most common browsers he / These cookies allow you to browse the Website and use its functionalities. Through these cookies, we also ensure the security and administra
- **FundedNext Futures** https://fundednext.com/aml-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **FXIFY** https://fxify.com/fast-payouts/: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/fast-payouts: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **Elite Trader Funding** https://elitetraderfunding.com/terms-of-service: (s) engage or hold both long and short trade positions simultaneously, whether through one Account, multiple Accounts, or in conjunction wit / Approved Trade Copiers. An ETF-approved trade copier may be used only to copy trades between ETF Accounts that are owned and controlled by t
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: Static Drawdown Prop Firm Accounts (10K-50K) | ETF / The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: Earn up to $25,000 per trader per SIM round / The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/elite: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: Sim payout cap $25,000 per trader per SIM round / Sim payout cap $25,000 per trader per SIM round / Sim payouts are capped at $25,000 per trader per SIM round. Traders qualify for LIVE ELITE consideration after 1 Reward, 5 Active Trade Days
- **Elite Trader Funding** https://elitetraderfunding.com/active-trade-days: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: Futures Drawdown Calculator: Trailing, EOD & Static | ETF / The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Prop Firm Cost Calculator: True Price to Get Funded | ETF / The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/evaluations: Choose the evaluation that fits your style, on an account from 10K to 150K. Hit the profit target over a short minimum of trading days witho / Traders qualify for LIVE ELITE consideration after 1 Reward, 5 Active Trade Days, or $1,000 in total Rewards, with promotion at our discreti / One evaluation phase and a live trailing drawdown that follows your highest unrealized profit. Built for experienced day traders who hit the
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: Pass a single futures evaluation phase to earn an Elite Sim-Funded account. Live trailing drawdown, no daily loss limit, 50K, 100K, and 150K / Balance $150,000 / Live trailing drawdown $5,000
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,167 per payout. We provide top-notch support and superb trading conditions. Tr / 4h ago $10,000 Perpetual +$478 / 6h ago $25,000 Classic Markets +$208
- **HyroTrader** https://hyrotrader.com/transparency/: $10,000,341 / $1,902,135 / $1,498
- **Goat Funded Futures** https://help.goatfundedfutures.com/en: Everything for 1-Day-Pass (archived) 25K, 50K and 100K: profit target, trailing drawdown with lock, daily loss limits, the profit split, pay / No restrictions during the EOD, Flex and 1-Day-Pass (archived) evaluations. A 2 minute buffer applies on all funded accounts, and on GOAT Da
- **Goat Funded Futures** https://goatfundedfutures.com/daily-payout-futures-prop-firm: 95% of current price / 95% of current price / 95% of current price
- **DayTraders** https://daytraders.com/payouts: $2,000 / $800 / $600
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,415,607 / Dec 26 $5,415,607 paid to date / Requested $1,120
- **Traders Launch** https://traderslaunch.com/results: Largest Payout Shown $5,723.12 / $5,723.12 / $567.66
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/5515039-how-many-accounts-can-i-apply-for-at-once: E8 Classic = $100,000 allocation per market
- **FuturesElite** https://faq.futureselite.com/en/articles/17585173-elite-credits: Where the Elite Credits option applies to your programme, an approved Programme Payment is recorded as Elite Credits in your dashboard. Thes / Elite Credits are worth $1.10 when used at checkout and $1.00 when cashed out, before the 3% processing fee. When you use available Elite Cr
- **FuturesElite** https://faq.futureselite.com/en/articles/17585327-commissions-exchange-fees-and-market-data: Level 1 data is included at no additional charge during the Evaluation and Elite Account stages, both of which use simulated accounts. It co / Level 2 data is an optional USD 39 monthly upgrade available in your dashboard. It adds depth of market, order sizes and price ladders.
- **DayTraders** https://daytraders.com/help/articles/17684753-s2f-consistency: S2L Consistency
- **DayTraders** https://daytraders.com/help/articles/17684700-trail-payouts: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/8284223-what-is-the-scaling-plan: Your XFA (or Pro Account) starts at a $0 balance
- **Topstep** https://help.topstep.com/en/articles/13613539-risk-adjustments-high-risk-high-volatility: In the Best Trading Combine ($5K / $10K / $20K / $25K / $50K), MCL and MGC are limited to 12/18/25/25/30 lots. CL, GC, HO, QM, and RB are li / $5K Best Trading Combine / $20,000
- **Topstep** https://help.topstep.com/en/articles/13747178-live-funded-account-call-up-and-call-down-process: Your starting balance is 20% of your cumulative XFA balance, capped at your Account Size. If 20% of the capped amount is less than $10,000, 
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans: Get funded with My Funded Futures Rapid — fast daily payouts and a clear path from evaluation to funded. / Simple rules. Payouts on your schedule. / Our simplest futures prop plan: fewer rules to track, pass the evaluation in a single trade, and request a payout the same day you qualify.
- **MyFundedFutures** https://myfundedfutures.com/coupons: $4,630.40 / $5,870.88 / $960.00
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/18925761-studio-instant-004-and-005-comprehensive-guides: 40% of the amount requested, up to $1,000 / $200 (#004) or $400 (#005). It is static. If it is reached, the account is closed.
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 20K 15 payouts / 2 Signature 20K 10 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Flex Plan - $25,000 / A Comprehensive Guide
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810135-verification-and-kyc: Applies to: CFD and Futures KYC verification: what you need and when When identity verification is required, which documents are accepted an
- **FXIFY** https://fxify.com/faqs/all-faqs: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/general: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/instant-funded-faq: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/crypto-accounts: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/dxtrade: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/educational-course: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **FXIFY** https://fxify.com/faqs/getting-started: HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT / HOLIDAY SALE: 30% OFF ALL PROGRAMS + FREE 90% SPLIT
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: The main downside? Too many micro-rules that change depending on the account. Elite should streamline rules, like making the 30% consistency
- **BrightFunded** https://help.brightfunded.com/en/articles/18450315-how-do-payouts-work-on-instant: How do payouts work on 2-Step Bright?
- **City Traders Imperium** https://citytradersimperium.com/category/prop-trading/: Quick Look at CTI’s Account Metrix: Real-time rule-breach prevention tracks drawdown limits, profit targets, and risk metrics across all CTI
- **FuturesElite** https://faq.futureselite.com/en/articles/17584256-elite-checkout-options: For every account size in the Elite plan, you choose two settings at checkout: the daily loss limit and the Evaluation consistency rule. Tho / Soft lock: $600 (25K), $1,200 (50K), $1,800 (100K) or $2,700 (150K), at a lower price. If your equity reaches it, trading is locked for 24 h / 50%: more room and a minimum of 2 trading days, at a slightly higher purchase price. On a 25K your best day can be $625; on a 50K, $1,500.
- **FuturesElite** https://faq.futureselite.com/en/articles/17584702-scalping-rules: Evaluation: if your simulated profit from scalps is more than 50% of the profit target, the upgrade is held for a manual review. / Elite Account: scalping is never a breach. Simulated profit from scalps increases the target for a Programme Payment by the same amount. It  / New Instant: simulated profit from scalps doesn't count toward the profit target for a Programme Payment.
- **FuturesElite** https://faq.futureselite.com/en/articles/17584731-high-frequency-and-automated-trading: It strains the platform, slows execution and data for every trader, and does not let us assess your own trading method. Automated detection 
- **FuturesElite** https://faq.futureselite.com/en/articles/17584598-old-instant-drawdown-and-staying-active: The drawdown is End of Day: based on your closing virtual balance, unchanged after a losing day and raised only after a profitable day. Once
- **FuturesElite** https://faq.futureselite.com/en/articles/17584380-prime-drawdown-and-daily-loss-limit: Maximum decline permitted in your simulated account balance: $1,000 (25K), $2,000 (50K), $3,000 (100K) or $4,500 (150K). It is checked on yo
- **FuturesElite** https://faq.futureselite.com/en/articles/17583611-how-futureselite-works: Quantum SRL, trading as FuturesElite, is your contractual seller. The Product consists of limited rights of access to the third-party Tradin / Complete the one-phase Evaluation. Reach the simulated profit target without hitting the loss limits, and meet the minimum trading-day and c / Your dashboard shows each account’s remaining loss allowance, daily loss limit, distance from the target and consistency figure.
- **FuturesElite** https://faq.futureselite.com/en/articles/17585480-countries-we-don-t-serve: We do not supply Products or Services in: Afghanistan, Albania, Algeria, Angola, Bahamas, Barbados, Belarus, Belize, Bosnia & Herzegovina, B
- **FuturesElite** https://faq.futureselite.com/en/articles/17585494-about-futureselite-and-support: FuturesElite is operated by Quantum SRL in Latina, Italy, under Italian law. Quantum buys limited rights of access to the third-party Tradin
- **FuturesElite** https://faq.futureselite.com/en/articles/17586011-credits-and-pack-rules: Ultra 50K Elite works like the 50K Elite with these differences: the cap is up to $4,000 per Programme Payment (instead of $2,000); the $1,2
- **FuturesElite** https://faq.futureselite.com/en/articles/17586075-the-skill-tree-and-using-skills: Upgrade Boost and Step Up require the account to show at least $1 in simulated profit.
- **Goat Funded Futures** https://help.goatfundedfutures.com/1-day-pass.html: 1-Day-Pass (archived): specifications, rules and payouts / Everything for 1-Day-Pass (archived) 25K, 50K and 100K: profit target, trailing drawdown with lock, daily loss limits, the profit split, pay / The 1-Day-Pass (archived) Challenge is a one-phase evaluation built for faster payouts. It uses end of day trailing drawdown, pays 80/20 by 
- **Goat Funded Futures** https://help.goatfundedfutures.com/drawdown.html: Used on EOD, 1-Day-Pass (archived), Flex and Instant accounts (Instant Lite included), and on GOAT Daily during the evaluation. The drawdown / EOD, 1-Day-Pass (archived), Flex and Instant Classic all lock at the starting balance, with no $100 added. Instant and Instant Lite use the  / On EOD funded accounts, hitting the daily loss limit is a soft breach, not a hard one. Your open positions are closed and the account is pau
- **Goat Funded Futures** https://help.goatfundedfutures.com/trading-rules.html: All positions must be closed before the end of the trading session. This applies to every account type: EOD, 1-Day-Pass (archived), Instant, / EOD Challenge, 1-Day-Pass (archived), Instant Classic and Instant Lite: profit from trades closed within 2 minutes is no longer deducted tra / On EOD, 1-Day-Pass (archived), Flex and Instant Classic, your own automated strategies and EAs are allowed, as long as they reflect your own
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: For EOD, 1-Day-Pass (archived) and Flex funded accounts, you can request your first payout after completing the required winning days and me / 1-Day-Pass (archived) No consistency rule 35% / 1-Day-Pass (archived) accounts use a 50% payout structure. For each request, 50% of your available profit is paid out and the remaining 50% 
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: 2. 1-Day-Pass (archived). One-phase evaluation with end of day trailing drawdown. An optional daily loss limit, chosen at checkout, applies  / News trading is unrestricted during the evaluation phase on EOD, 1-Day-Pass (archived) and Flex. GOAT Daily applies the 2 minute buffer in b / Traders may upgrade an EOD, 1-Day-Pass (archived), Flex Challenge, Instant or GOAT Daily purchase to a 90/10 profit split for an additional 
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Leading Futures Prop Firm | Get Funded Up to $750K Today
- **DayTraders** https://daytraders.com/help/articles/17704139-giveaway-rules: Before activating a funded account or receiving any payout, every winner completes the same Veriff identity check as all traders: a governme
- **DayTraders** https://daytraders.com/help/articles/17704078-terms-of-use: DT Wallet. Eligible Users may choose to receive an approved simulated payout of $500 or more as DT Wallet credit instead of a bank payout. D / Payouts. Payouts are sent through our third-party payout provider, Plane. To receive payouts, you create a Plane account, sign the payout co

## Page changes today: 250 with real text changes (187 navigation-only)

- Topstep (firm) https://www.topstep.com/: +115 / -115 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +1 / -1 lines
- FundedNext (firm) https://fundednext.com/: +1 / -1 lines
- Breakout (firm) https://breakoutprop.com/: +2 / -2 lines
- FXIFY (firm) https://fxify.com/: +43 / -40 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +4 / -8 lines
- The5ers (firm) https://the5ers.com/: +4 / -4 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +59 / -85 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +123 / -179 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +17 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +5 / -9 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +5 / -9 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +4 / -8 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +25 / -89 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -5 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +7 / -12 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +12 / -11 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +5 / -9 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +9 / -15 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +6 / -11 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +10 / -14 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +21 / -21 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +9 / -16 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +27 / -29 lines
- Traders Launch (firm) https://traderslaunch.com/: +59 / -90 lines
- FuturesElite (firm) https://faq.futureselite.com/en/collections/11652239-payouts-fees-and-billing: +0 / -1 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17684752-s2f-payouts: +0 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +0 / -1 lines
- Topstep (firm) https://help.topstep.com/en/articles/15520357-topstep-labs: +67 / -5 lines
- Topstep (firm_sub) https://www.topstep.com/topstep-prop: +5 / -5 lines
- Topstep (firm_sub) https://help.topstep.com/en/articles/8284215-express-funded-account-parameters: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +8 / -8 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 10

### New CoW solver recipients (1)
- CoW solver payouts: new recipient 0x110025a613e90c427c34a0cc12c9d326a255d79b paid $1,920 in the last 21 days https://etherscan.io/address/0x110025a613e90c427c34a0cc12c9d326a255d79b

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (4)
- compound: Comp Incentives Season 1 Concluded, Merkl Claim Campaign is Live & Season 2 Started https://www.comp.xyz/t/comp-incentives-season-1-concluded-merkl-claim-campaign-is-live-season-2-started/8337
- lido: LEGO Grant Proposal: lido-csm-mcp — Non-Custodial MCP Server & CLI for CSM v3 (0x01 & 0x02) https://research.lido.fi/t/lego-grant-proposal-lido-csm-mcp-non-custodial-mcp-server-cli-for-csm-v3-0x01-0x02/12280
- sky: $14.8m is sitting unclaimed in liquidated legacy CDPs/Vaults https://forum.skyeco.com/t/14-8m-is-sitting-unclaimed-in-liquidated-legacy-cdps-vaults/28594
- frax: Why are almost all Frax staking pools at 0% rewards? https://gov.frax.finance/t/why-are-almost-all-frax-staking-pools-at-0-rewards/4212

### Malaysia access / bot-role docs / market-maker programme changes (4)
- BNM financial consumer alert list: changed:  https://www.bnm.gov.my/financial-consumer-alert-list
- Chainlink Automation: changed:  https://docs.chain.link/chainlink-automation
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 706 transfers, COW price 0.08174861950000001, $1,481,669 to 46 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 2}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $47596.174272000004
- N10 wick paper (#389 S2c): 189 fills since 2026-12-01; mean net -3.28%; paper P&L $-206; new today 2
- N10b wick paper (#520 S2c): 162 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 351 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 3 fills since 2026-12-01; mean net -6.52%
- N14 hourly cascade paper (#569 S2c): 237 trades since 2026-12-01; mean net -1.55%
- N15 Paradex wick paper (#636): 20 fills since 2026-12-01; mean net 3.27%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 10 days logged; 137 subnets today (block 9693334)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 952 fills since 2026-12-01; mean net -3.96%; by venue {'aster': 516, 'extended': 255, 'backpack': 77, 'pacifica': 61, 'dydx': 43}
- N19 #529 on Luno MY (D5): 73 fills since 2026-12-01; mean net 0.99%
- N20 HyperEVM gaps (NF29 S2): trades logged 35148, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 323
- N22 DEX new-pool bids (NF42): pools known 1760, scored today 30, fills today 1
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 8 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 0 new
