# Radar summary 2026-12-11

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9233
- S1 reward pools: 1234
- S3 Merkl live: 762
- S4 governance hits: 58
- pages fetched ok: 1961
- pages total: 2009
- candidates surviving to ranking: 80
- of which all five filter parts verified: 19
- near-miss rows total: 29873

## Near-miss by stage/reason (top)

- first_pass / below threshold: 28668
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 306
- quality / DefiLlama outlier flag: 304
- filter / F4 price exposure, needs hedge: 194
- filter / F5 TVL < $1,000,000: 133
- deep / F2 not long-lived: 62
- deep / F1 reward not persistent: 60
- quality / implausible APR > 1000%: 40
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 15
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-12-08): 7
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-22): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 6,719 | 9,617,969 | 25.5 | fail | fail | True | True | unverified-onchain |
| ipor | Base | POOL Deposit USDC in Tokenized Stocks Yield Fusion | 946 | 2,071,896 | 16.7 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 6,348 | 17,017,348 | 13.6 | pass | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 642 | 1,731,127 | 13.5 | pass | fail | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 708 | 2,833,388 | 9.1 | pass | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 247 | 1,013,694 | 8.9 | pass | fail | True | True | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 332 | 1,369,538 | 8.9 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 491 | 2,091,129 | 8.6 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 695 | 3,030,709 | 8.4 | pass | fail | True | False | unverified-onchain |
| lista-lending | Robinhood Chain | USDG nan reward tokens ['coingecko:lista'] | 516 | 2,274,295 | 8.3 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,774 | 62,845,347 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 10,981 | 50,101,945 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 723 | 3,365,042 | 7.8 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,397 | 6,500,559 | 7.8 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 232 | 1,112,647 | 7.6 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 534 | 2,709,781 | 7.2 | fail | fail | True | True | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 21,225 | 110,670,728 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| morpho-blue | Xlayer | GTUSDCE nan reward tokens ['0xb6ceceab302e2e494895 | 2,555 | 13,434,600 | 6.9 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Xlayer | SATUSDC nan reward tokens ['0xb6ceceab302e2e494895 | 2,823 | 15,167,963 | 6.8 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | EVAUSDT-EVAUSDC nan reward tokens ['0xD533a949740b | 551 | 3,031,075 | 6.6 | pass | pass | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 228 | 1,272,280 | 6.5 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | DOLA-SWANUSD nan reward tokens ['0xD533a949740bb33 | 472 | 2,709,783 | 6.4 | fail | fail | True | True | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 931 | 5,550,185 | 6.1 | fail | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 952 | 5,862,619 | 5.9 | pass | pass | True | False | unverified-onchain |
| aave | Avalanche | LEND Lend USDt on Aave V4 | 426 | 10,980,495 | 5.9 | unverified | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.03%/yr over 90 d, TVL $1,112,647, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.52%/yr over 90 d, TVL $8,581,724, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 9.01%/yr over 90 d, TVL $2,091,129, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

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
- cowgrants.eth: [closed] Grant Application: CoW BYOS Security Audit https://snapshot.org/#/cowgrants.eth/proposal/0x3357a1a4f928a337883e7fbbe01d2235067c3e7a2a2e4a2696bb9aaebfce9038
- sdcrv-gov.eth: [closed] Add a gauge for the following stableswap-NG pool: DOLA/sinvUSD [ https://snapshot.org/#/sdcrv-gov.eth/proposal/0xb6192d05068cf9ebecb2c52057c267e3f3817a1dda8f89e2db623122c68de76e
- sdcrv-gov.eth: [closed] Update gauge implementations on the stableswap-ng, twocrypto-ng and tricrypto-ng factories and on the https://snapshot.org/#/sdcrv-gov.eth/proposal/0x3c0e84ef6ae492abe2b54aede41e4555ca7907f364aad46f0f613540ecfe7410

## Prop-firm rule/price changes today: 323 pages

- **Topstep** https://www.topstep.com/: $1,500 / $1,500 / $1,629
- **Top One Futures** https://www.toponefutures.com/: 🎁 Gift 6: Unlimited Resets at $35 on Elite Access Until Dec 31 w. code: / 🎁 Gift 6: Unlimited Resets at $35 on Elite Access Until Dec 31 w. code: / 🎁 Gift 6: Unlimited Resets at $35 on Elite Access Until Dec 31 w. code:
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $33M+ paid to traders as of Dec 2026. Plans currently from $8.95 a month on TruTik with code FFONE. / Pick a plan, then a size. Prices include code FFONE. Copy code / $33M+ paid as of Dec 2026.
- **Goat Funded Trader** https://goatfundedtrader.com/: $207,500
- **E8 Markets** https://e8markets.com/: 30% OFF $5K $48 $34 30% OFF $10K $88 $62 30% OFF $25K $188 $132 30% OFF $50K $288 $202 30% OFF $100K Recommended $488 $342 30% OFF $200K $79 / $488 $342 / Save $146 with code E8BF
- **Crypto Fund Trader** https://cryptofundtrader.com/: Crypto Fund Trader - ﻿ Best Trading Prop Firm | Up to $300.000 / stocks, building your trading skills in a simulated setup. Pass our challenge, and access up to $300,000 in / CFT Prop trading benefits Trade with up to $300,000
- **QT Funded** https://qtfunded.com/: QT Two Two steps. Up to $200K and an 80% split. / QT Instant No evaluation. Funded from day one, 100% split. / QT Power New Two steps at the lowest fee. 6% target, 80% split.
- **blueberry-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/blueberry-futures: Pick one of the Blueberry Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and req
- **finotive-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/finotive-futures: Pick one of the Finotive Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and requ
- **futureselite (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/futureselite: Pick one of the FuturesElite evaluations by account size, pass it without breaching the drawdown, then move to a funded account and request 
- **goat-funded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: Goat Funded Futures - Goat Daily - 1-Step 150K $206.10 / Goat Funded Futures - Goat Daily - 1-Step 100K $143.10 / Goat Funded Futures - Goat Daily - 1-Step 50K $89.10
- **hola-prime-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: Pick one of the Hola Prime Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and re / Hola Prime Futures is a real prop firm listed on PropFirmMatch, operating since 2025 and based in Hong Kong. Traders rate it 3.1 from 8 revi
- **trade-the-pool (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/trade-the-pool: Pick one of the Trade The Pool evaluations by account size, pass it without breaching the drawdown, then move to a funded account and reques
- **traders-launch (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/traders-launch: Pick one of the Traders Launch evaluations by account size, pass it without breaching the drawdown, then move to a funded account and reques
- **ylos-trading (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/ylos-trading: Pick one of the Ylos Trading evaluations by account size, pass it without breaching the drawdown, then move to a funded account and request  / Ylos Trading is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.9 from 9 review
- **e8-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/e8-futures: Pick one of the E8 Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and request pa / E8 Futures is a real prop firm listed on PropFirmMatch, operating since 2024 and based in United States. Traders rate it 4.7 from 22 reviews
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: 30% off + free account at payout - all accounts / 30% off + free account at payout - all accounts / BrightFunded Futures - BrightCore - 1 Step 150K $322.00
- **the5ers-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the5ers-futures: Pick one of the The5ers Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and reque
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: Pick one of the The Trading Pit Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account a
- **aquafunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: Pick one of the AquaFunded Futures evaluations by account size, pass it without breaching the drawdown, then move to a funded account and re
- **Goat Funded Futures** https://goatfundedfutures.com/: $60 / $57 / $80
- **AquaFunded Futures** https://aquafunded.com/: One account · Pro Instant 100K $392 was $560 One-time fee • 100% refundable
- **Traders Launch** https://traderslaunch.com/: $4,030.59 / $2,756.80 / $1,500.40
- **DayTraders** https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: Traders with Pro Accounts or S2F accounts may be invited to a live account at the firm's discretion. There's no fixed milestone: performance / If you're called to live when you request a payout, all payout requests you submit that day are added together. You then choose one of two o / Cash and live: whole accounts are paid to your Payout Method, largest first, up to half of the day's total. The rest goes to your live accou
- **Topstep** https://help.topstep.com/en/articles/15520357-topstep-labs: Standard (5 winning days of $1,000+) / In your XFA, request a Payout any time your profit is $125 or more. There is no daily limit, no per-Payout cap, and no profit buffer. An 80/
- **Topstep** https://www.topstep.com/affiliate-terms-and-conditions: The standard discount for an eligible purchase made with an Affiliate Code is 20% off (the " Affiliate Discount "). From time to time, Topst
- **Topstep** https://help.topstep.com/en/articles/8284099-topstep-program-overview: Do not let your Account Balance reach or go below $1,000
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 2 Signature 20K 14 payouts / 3 Signature 20K 12 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $1,770.84 / $2,595.17 / $2,598.30
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,770.84 / $2,595.17 / $2,598.30
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $5,121.60 / $2,521.47 / $1,839.20
- **Blue Guardian** https://www.blueguardian.com/payouts: $51M+ / $51M+ / $51M+
- **Earn2Trade** https://www.earn2trade.com/blog/how-funded-trading-accounts-work/: How it works at Earn2Trade: Stages, rules and payouts Approved trading times
- **FundedNext Futures** https://fundednext.com/privacy-policy: or get $1,000 extra / $ 306.9 $ 0.0 M+ / $ 306.9 $ 0.0 M+
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,156 per payout. We provide top-notch support and superb trading conditions. Tr / 6h ago $10,000 Perpetual +$102 / 6h ago $25,000 Classic Markets +$480
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: 30% OFF $5K $48 $34 30% OFF $10K $88 $62 30% OFF $25K $188 $132 30% OFF $50K $288 $202 30% OFF $100K Recommended $488 $342 30% OFF $200K $79 / $488 $342 / Save $146 with code E8BF
- **Audacity Capital** https://audacitycapital.co.uk/terms-and-conditions/: Merely ceasing to visit the Website shall not automatically terminate an active trading account. However, accounts remain subject to the ina
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $1,158 / $526 / $2,465
- **HyroTrader** https://hyrotrader.com/transparency/: $10,016,013 / $1,913,981 / $1,494
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: (���b��;wEF��:�'�O70d��$7" =�$�1�8�y��t���I�1���D`��G��P�
- **DayTraders** https://daytraders.com/payouts: $700 / $2,650 / $1,500
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,420,516 / Dec 26 $5,420,516 paid to date / Requested $1,763
- **Traders Launch** https://traderslaunch.com/results: $4,030.59 / $2,756.80 / $1,500.40
- **Topstep** https://help.topstep.com/en/articles/8284108-how-to-identify-the-futures-front-month-contract: Staying Outside the 2% Price Limit Zone
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans: Get funded with My Funded Futures Rapid — fast daily payouts and a clear path from evaluation to funded. / Simple rules. Payouts on your schedule. / Our simplest futures prop plan: fewer rules to track, pass the evaluation in a single trade, and request a payout the same day you qualify.
- **MyFundedFutures** https://myfundedfutures.com/coupons: $5,121.60 / $2,521.47 / $1,839.20
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/9558251-permitted-times-to-trade: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/14290805-builder-plan-50k-a-comprehensive-guide: Flex Plan - $50,000 / A Comprehensive Guide
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: If your Live application is not approved by our partner FCM, your Reserves or Live allocation will be paid out in accordance with the applic
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: MyFundedFutures Signature Plan: Payouts Anytime / 2 Signature 20K 14 payouts / 3 Signature 20K 12 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Guide to Your First Payout: Quick and Easy Process
- **Earn2Trade** https://www.earn2trade.com/blog/trailing-drawdown-explained/: The three types of prop firm drawdown Intraday trailing drawdown / The consistency rule: demonstrating sustainable performance At Earn2Trade / How drawdown works at Earn2Trade
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: How do LiveSim® withdrawals and the 90% profit split work on Access?
- **Audacity Capital** https://audacitycapital.co.uk/tr/terms-and-conditions/: You may not use our services for any illegal or unauthorized purpose nor may you, in the use of the Service, violate any laws in your jurisd / You may only use the Services if you: (a) are an individual aged eighteen (18) or over; (b) are not resident in a country where we do not of / All descriptions of products or product pricing are subject to change at any time without prior notice, at our sole discretion. Such price c
- **Audacity Capital** https://audacitycapital.co.uk/fr/terms-and-conditions/: « Centre de connaissances » fait référence aux informations et règles officielles publiées sur https://audacity.capital/knowledge-center/ , 
- **Audacity Capital** https://audacitycapital.co.uk/pt/terms-and-conditions/: "Payout" refers to a performance-based payment that a Trader may be eligible to receive in accordance with the applicable program rules and  / You may not use our services for any illegal or unauthorized purpose nor may you, in the use of the Service, violate any laws in your jurisd / You may only use the Services if you: (a) are an individual aged eighteen (18) or over; (b) are not resident in a country where we do not of
- **Audacity Capital** https://audacitycapital.co.uk/ar/terms-and-conditions/: "Payout" refers to a performance-based payment that a Trader may be eligible to receive in accordance with the applicable program rules and  / Trading rules, risk management requirements, and payout conditions shall apply according to the trader's respective program and trading envi
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $526 / $822 / $526
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $1.158 / $526 / $2.465
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $1,158 / $526 / $2,465
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $1,158 / $1,158
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12909698-what-is-blackarrow: Rise Payouts: The Complete Setup Guide
- **Goat Funded Futures** https://goatfundedfutures.com/blog/prop-futures-trading-explained-how-traders-get-funded: Learn how prop futures trading works, from passing an evaluation to receiving a funded account, following trading rules and earning profit p / This guide breaks down exactly how futures prop firms operate. You will get to understand every common prop firm evaluation format, earning  / Split between trader and firm, typically 50-100%
- **AquaFunded Futures** https://www.aquafunded.com: One account · Pro Instant 100K $392 was $560 One-time fee • 100% refundable
- **AquaFunded Futures** https://www.aquafunded.com/: One account · Pro Instant 100K $392 was $560 One-time fee • 100% refundable

## Page changes today: 225 with real text changes (107 navigation-only)

- Topstep (firm) https://www.topstep.com/: +113 / -113 lines
- Tradeify (firm) https://tradeify.co/: +1 / -2 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +1 / -0 lines
- Top One Futures (firm) https://www.toponefutures.com/: +45 / -0 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +4 / -4 lines
- FXIFY (firm) https://fxify.com/: +5 / -4 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +13 / -13 lines
- The5ers (firm) https://the5ers.com/: +3 / -3 lines
- E8 Markets (firm) https://e8markets.com/: +51 / -51 lines
- Maven Trading (firm) https://maventrading.com/: +1 / -1 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +85 / -59 lines
- QT Funded (firm) https://qtfunded.com/: +61 / -143 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +31 / -29 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +1 / -1 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +6 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +8 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +6 / -0 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +6 / -0 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +6 / -0 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +22 / -16 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +8 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +6 / -0 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +8 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +8 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +14 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +21 / -12 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +14 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +7 / -0 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +8 / -2 lines
- E8 Futures (firm) https://helpfutures.e8markets.com/: +1 / -1 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +55 / -56 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +8 / -6 lines
- Funded Futures Network (firm) https://fundedfuturesnetwork.com/: +1 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +72 / -54 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +12 / -12 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +7 / -7 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 5

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (2)
- aave: Where to look for a currently active merit rewards https://governance.aave.com/t/where-to-look-for-a-currently-active-merit-rewards/26730
- morpho: [RFC] KORS Grant Request: Open Liquidation Monitor and Guaranteed Liquidation Coverage for Morpho Markets on 6 Networks https://forum.morpho.org/t/rfc-kors-grant-request-open-liquidation-monitor-and-guaranteed-liquidation-coverage-for-morpho-markets-on-6-networks/2564

### Malaysia access / bot-role docs / market-maker programme changes (2)
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 477
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 659 transfers, COW price 0.0805147302, $1,224,842 to 45 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:escalations_ended': 2}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 0; BTC $46800.2011066
- N10 wick paper (#389 S2c): 191 fills since 2026-12-01; mean net -3.27%; paper P&L $-287; new today 2
- N10b wick paper (#520 S2c): 162 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 353 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 5 fills since 2026-12-01; mean net -5.44%
- N14 hourly cascade paper (#569 S2c): 238 trades since 2026-12-01; mean net -1.56%
- N15 Paradex wick paper (#636): 21 fills since 2026-12-01; mean net 3.36%; paper P&L $-102
- N16 dTAO snapshots (#627/#626): 11 days logged; 137 subnets today (block 9700918)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 980 fills since 2026-12-01; mean net -3.84%; by venue {'aster': 539, 'extended': 260, 'backpack': 77, 'pacifica': 61, 'dydx': 43}
- N19 #529 on Luno MY (D5): 75 fills since 2026-12-01; mean net 1.11%
- N20 HyperEVM gaps (NF29 S2): trades logged 37576, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 25 today, rows 348
- N22 DEX new-pool bids (NF42): pools known 1820, scored today 36, fills today 2
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 8 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 8 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 11 on pages today, 1 new
- NEW Topstep: 20% off   https://www.topstep.com/affiliate-terms-and-conditions
