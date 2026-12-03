# Radar summary 2026-12-03

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9170
- S1 reward pools: 1239
- S3 Merkl live: 678
- S4 governance hits: 60
- pages fetched ok: 1890
- pages total: 1938
- candidates surviving to ranking: 80
- of which all five filter parts verified: 17
- near-miss rows total: 23647

## Near-miss by stage/reason (top)

- first_pass / below threshold: 22603
- quality / DefiLlama outlier flag: 292
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 274
- filter / F4 price exposure, needs hedge: 180
- filter / F5 TVL < $1,000,000: 110
- deep / F2 not long-lived: 52
- deep / F1 reward not persistent: 50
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
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 986 | 1,558,328 | 23.1 | fail | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,629 | 4,533,120 | 21.2 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,823 | 14,063,025 | 20.3 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 9,447 | 19,794,646 | 17.4 | pass | fail | True | True | unverified-onchain |
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 4,459 | 9,577,050 | 17.0 | fail | fail | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 11,579 | 26,414,870 | 16.0 | unverified | pass | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 835 | 2,281,442 | 13.4 | fail | fail | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,631 | 5,417,739 | 11.0 | unverified | unverified | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 919 | 3,476,498 | 9.6 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,961 | 7,460,297 | 9.6 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 466 | 1,828,181 | 9.3 | pass | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 946 | 3,833,386 | 9.0 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 272 | 1,205,337 | 8.2 | pass | pass | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 259 | 1,151,516 | 8.2 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 294 | 1,321,122 | 8.1 | pass | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,478 | 61,495,088 | 8.0 | unverified | pass | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 335 | 1,567,461 | 7.8 | pass | fail | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 812 | 3,896,883 | 7.6 | unverified | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 829 | 4,047,031 | 7.5 | pass | fail | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 16,158 | 79,174,575 | 7.4 | fail | fail | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,348 | 6,846,686 | 7.2 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 721 | 3,726,220 | 7.1 | fail | fail | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,929 | 98,700,657 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 568 | 3,016,999 | 6.9 | fail | fail | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 495 | 2,646,743 | 6.8 | fail | unverified | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.24%/yr over 90 d, TVL $1,151,516, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- ember (Sui) USDC R25 Treasury reward tokens ['0xdba34672e30cb065b1f93e3a: 11.57%/yr over 90 d, TVL $8,366,684, pool 0ce62070-5201-47d1-84d5-f76d7e0cf5c0
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.89%/yr over 90 d, TVL $1,828,181, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263
- beets-gauges.eth: [pending] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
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

## Prop-firm rule/price changes today: 679 pages

- **Topstep** https://www.topstep.com/: $3,000 / $6,000 / $4,480
- **Alpha Futures** https://alpha-futures.com/: +$20 / +$20 / +$40
- **Blue Guardian** https://www.blueguardian.com/: Skip evaluation. Start trading with a $50K simulated account. / PAYOUT CAP $2,500 From payout #1 / $50M+ Paid Out.
- **FTMO** https://ftmo.com/en/: Special deal on $100K 1-Step Challenge / $100K Special Offer
- **FTMO** https://ftmo.com/en/faq/: Special deal on $100K 1-Step Challenge
- **E8 Markets** https://e8markets.com/: $81M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,822+ traders
- **BrightFunded** https://brightfunded.com/: $18M+ / $18M+ / $18M+
- **brightfunded-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: BrightFunded Futures - BrightCore - 1 Step 150K $276.00 / BrightFunded Futures - BrightCore - 1 Step 100K $204.00 / BrightFunded Futures - BrightCore - 1 Step 50K $114.00
- **AquaFunded Futures** https://aquafunded.com/: Bolt can be passed in a single trading day. Flex and Daily take a few days depending on the consistency option you choose. Instant accounts 
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops On Sale Now / Example Account $25,000 / Profit Target $1,500
- **The Trading Pit Futures** https://thetradingpit.com/futures: $2,000 CAP / $100,000 account: / $3,000 CAP
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $716.90
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: Rapid Plan — Daily Payouts, 90/10 Split | My Funded Futures / $1,982.70 / $550.67
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $1,982.70 / $550.67 / $1,987.20
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: Hit the profit target across at least two trading days. Stay under the EOD trailing drawdown. / Trade with no daily loss limit and no consistency rule. Payouts unlock 14 days from your first trade, with a $1,000 minimum and up to $100,0 / What's the difference between Pro and Rapid? Rapid is available in four sizes ($25K–$150K) and pays daily on sim with a 90/10 split using in
- **Blue Guardian** https://www.blueguardian.com/payouts: $50M+ / $50M+ / $50M+
- **FundedNext** https://fundednext.com/cookie-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **FTMO** https://ftmo.com/en/trading-objectives/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/terms-and-policies/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/privacy-policy/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-to-start/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/i-have-successfully-passed-what-to-do-now/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/can-i-trade-news/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/who-is-an-ftmo-trader-and-how-do-i-become-one/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/can-i-modify-my-platform-or-account-type/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/can-i-hold-positions-overnight-or-over-the-weekend/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/is-the-entry-fee-refunded/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-the-legal-relationship-between-an-ftmo-trader-and-ftmo-after-signing-the-ftmo-account-terms-conditions/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-does-your-consistency-rule-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-requirements-for-an-affiliate-payout/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-key-promotional-rules-i-must-follow/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/why-should-i-join-ftmo/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/why-is-there-a-fee/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-ftmo/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/who-can-join-ftmo/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/is-ftmo-a-trustworthy-company/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/where-is-your-office-how-do-i-contact-you/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-fees-do-you-charge-and-are-they-recurrent/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-payment-methods-are-available/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/i-paid-for-my-order-when-will-i-get-the-account/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-the-different-accounts-provided-by-ftmo-differ/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-the-swing-account-type-and-how-does-it-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-long-does-it-take-to-become-an-ftmo-trader/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-ftmo-identity-and-when-do-i-complete-it/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-withdraw-my-profits/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-trading-objectives/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-the-difference-between-balance-and-equity/: Special deal on $100K 1-Step Challenge
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,193 per payout. We provide top-notch support and superb trading conditions. Tr / 13h ago $10,000 Classic Markets +$126 / 13h ago $50,000 Futures +$984
- **BrightFunded** http://www.brightfunded.com/: $18M+ / $18M+ / $18M+
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $1,807 / $1,850 / $1,004
- **HyroTrader** https://hyrotrader.com/transparency/: $9,819,833 / $1,811,328 / $1,511
- **DayTraders** https://daytraders.com/payouts: $3,000 / $3,000 / $800
- **DayTraders** https://daytraders.com/help/: Evaluation Accounts Evaluation Process | Profit Targets | Account Resets | Risk Management
- **Funded Futures Network** https://fundedfuturesnetwork.com/faq: FFN FAQ – Rules, Payouts & Accounts | Funded Futures Network
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,361,053 / Dec 26 $5,361,053 paid to date / Requested $2,700
- **Topstep** https://help.topstep.com/en/articles/13350348-topstep-holiday-trading-hours: Staying Outside the 2% Price Limit Zone
- **DayTraders** https://daytraders.com/help/articles/17684700-trail-payouts: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/14645398-what-is-a-pro-account: Size is based on the average of open Express Funded Account (XFA) sizes that have taken a Payout, rounded up to the nearest standard size.
- **Topstep** https://help.topstep.com/en/articles/18515544-topstep-limited-products: Just like regular Trading Combines, you can purchase the $500K Trading Combine, but you cannot trade or activate an Express Funded Account i / What if I'm moved to Live after I already purchased a $500K Trading Combine? / If you purchase a $500K Trading Combine before being moved to Live, you may keep the account, pass and activate an Express Funded Account, a
- **Topstep** https://help.topstep.com/en/articles/8284179-quantower-connection-instructions: If you can’t sign in, reset your TopstepX password here: https://topstepx.com/forgot-password
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: 39.2% of participants who reached the simulated Funded Stage earned at least one payout²; / Testimonials: Testimonials reflect the personal experiences of the individuals involved and are not necessarily typical or indicative of wha / $2,963.20
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/15072271-flex-plan-50-000-a-comprehensive-guide: $0 to $1,000: 1 minis or 10 micros / $1,000 to $1,999: 2 minis or 20 micros
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Guide to Your First Payout: Quick and Easy Process
- **TradeDay** https://www.tradeday.com/pt/cookie-policy: Os cookies funcionais são cookies que permitem que um Website se lembre das escolhas que fez no passado e da forma como utiliza o Website. P
- **Alpha Futures** https://alpha-futures.com/posts/alpha-futures-plans-compared-zero-vs-advanced-vs-premium-2026: Zero has no evaluation consistency rule, so one strong session may meet the profit target if all other rules are satisfied. Zero has a Daily
- **Blue Guardian** https://www.blueguardian.com/faq/collections/19810141-futures-plans: Applies to: Futures Reserve account rules Reserve Futures plan: profit target, consistency, optional daily loss limit, EOD trailing drawdown
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Futures minimums (crypto or Rise): Zero, Elite, Reserve, Direct and Instant Reserve: $500. Express: $250 on $25K and $50K accounts, $500 on  / After any approved payout, your drawdown floor locks at starting balance + $100 (for example, $50,100 on a $50,000 account). Instant Reserve / After 7 qualifying days. No consistency rule. Each payout needs 7 new qualifying days.
- **Earn2Trade** https://help.earn2trade.com/en/articles/3849975-what-is-the-maintain-consistency-rule: What is the Maximum Drawdown on The Trader Career Path® and The Gauntlet Mini™ Challenges?
- **Earn2Trade** https://www.earn2trade.com/blog/earn2trade-access/: News trading is allowed, and all positions are automatically closed at the applicable trading cutoff. / Access LiveSim® traders continue trading without a daily loss limit or consistency rule. The drawdown threshold trails your end-of-day balan
- **FTMO** https://ftmo.com/en/terms-and-conditions/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/cookies/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/privacy-policy/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/privacy-policy/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/privacy-policy/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/jak-zacit/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/como-empezar/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/wie-beginnt-man/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/como-comecar/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/bat-dau-thu-thach-ftmo-nhu-the-nao/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/can-i-trade-on-the-weekend/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/can-i-travel-or-use-vpn-vps/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/can-i-merge-my-accounts/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-many-accounts-can-i-have/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-the-discipline-score/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-trading-according-to-a-real-market/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/which-platforms-can-i-use-for-trading/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/uspesne-jsem-splnila-ftmo-challenge-co-dal/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/he-pasado-con-exito-que-debo-hacer-ahora/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/ich-habe-erfolgreich-bestanden-was-ist-nun-zu-tun/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/passei-com-sucesso-o-que-faco-agora/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/toi-da-vuot-qua-thanh-cong-bay-gio-phai-lam-gi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/how-does-the-ftmo-technical-infrastructure-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-account-specifications/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-log-in-to-mt4/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-log-in-to-mt5/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-log-in-to-ctrader/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-log-in-to-tradingview/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/besides-an-ftmo-account-do-you-provide-any-other-value-for-traders/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/mohu-obchodovat-makroekonomicke-zpravy/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/puedo-operar-durante-las-noticias/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/darf-ich-news-traden/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/posso-negociar-noticias/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/toi-co-the-giao-dich-theo-tin-tuc-trade-news-duoc-khong/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/do-you-offer-a-free-trial/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-about-trading-psychology-any-help-here/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-ftmo-points-and-how-can-i-use-them/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-qualify-for-the-prime-status/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-benefits-of-prime-status/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-qualify-for-the-supreme-status/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-are-the-benefits-of-the-supreme-status/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/once-im-in-the-premium-programme-do-i-keep-it-permanently/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/kdo-je-ftmo-trader-a-jak-se-jim-stanu/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/quien-es-un-ftmo-trader-y-como-me-convierto-en-uno/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/wer-ist-ein-ftmo-trader-und-wie-werde-ich-einer/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quem-e-um-ftmo-trader-e-como-me-torno-um/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/nha-giao-dich-ftmo-la-ai-va-lam-the-nao-de-dat-duoc-danh-hieu-nay/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/is-the-premium-programme-compatible-with-the-scaling-plan/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/are-there-any-specific-account-sizes-required-in-order-to-apply-for-prime-status/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/is-there-anything-that-would-disqualify-me-from-joining-the-premium-programme/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-does-the-ftmo-affiliate-programme-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-the-application-and-approval-process/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/are-there-country-restrictions-for-affiliates-and-referred-clients/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-i-earn-commissions-as-an-affiliate/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-does-the-affiliate-levels-system-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/mohu-zmenit-svou-platformu-nebo-typ-uctu/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/puedo-modificar-mi-plataforma-o-tipo-de-cuenta/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/kann-ich-meine-plattform-oder-meinen-kontotyp-aendern/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/posso-modificar-a-minha-plataforma-ou-o-tipo-de-conta/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/toi-co-the-thay-doi-nen-tang-hoac-loai-tai-khoan-cua-minh-khong/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/how-do-ftmo-futures-commissions-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/what-is-my-affiliate-code-and-how-do-traders-use-it/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-does-attribution-work-for-ftmo-futures-referrals/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/do-traders-i-referred-before-the-ftmo-futures-launch-earn-me-futures-commissions/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-does-the-commission-approval-process-work/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/in-which-currency-are-my-commissions-calculated-and-paid/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/en/faq/how-do-the-ftmo-and-ftmo-us-affiliate-programmes-differ/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/mohu-drzet-pozice-pres-noc-nebo-pres-vikend/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/puedo-mantener-posiciones-abiertas-durante-la-noche-o-el-fin-de-semana/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/kann-ich-positionen-ueber-nacht-oder-ueber-das-wochenende-halten/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/posso-manter-posicoes-abertas-durante-a-noite-ou-no-fim-de-semana/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/toi-co-the-giu-vi-the-qua-dem-hoac-qua-cuoi-tuan-khong/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/vraci-se-vstupni-poplatek/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/se-reembolsa-el-costo-de-inscripcion/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/wird-die-teilnahmegebuehr-zurueckerstattet/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/a-taxa-de-inscricao-e-reembolsada/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/phi-tham-gia-co-duoc-hoan-tra-khong/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/jaky-je-pravni-vztah-mezi-ftmo-traderem-a-ftmo-po-podpisu-vseobecnych-obchodnich-podminek-ftmo-accountu/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/cual-es-la-relacion-legal-entre-un-ftmo-trader-y-ftmo-tras-firmar-los-terminos-y-condiciones-de-la-ftmo-account/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/welche-rechtliche-beziehung-besteht-zwischen-einem-ftmo-trader-und-ftmo-nach-der-unterzeichnung-der-ftmo-account-terms-conditions/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/qual-e-a-relacao-juridica-entre-um-ftmo-trader-e-a-ftmo-apos-a-assinatura-dos-termos-e-condicoes-da-ftmo-account/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/moi-quan-he-phap-ly-giua-nha-giao-dich-ftmo-va-ftmo-sau-khi-ky-ket-cac-dieu-khoan-dieu-kien-cua-tai-khoan-ftmo-la-gi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/jak-funguje-vase-pravidlo-konzistence/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/como-funciona-su-regla-de-consistencia/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/wie-funktioniert-ihre-konsistenzregel/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/como-funciona-a-vossa-regra-de-consistencia/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/quy-tac-nhat-quan-hoat-dong-nhu-the-nao/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/ktere-instrumenty-a-jake-strategie-jsou-povoleny/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/welche-instrumente-kann-ich-handeln-und-welche-strategien-darf-ich-verwenden/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/que-instrumentos-posso-negociar-e-que-estrategias-posso-utilizar/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/cs/faq/jake-jsou-pozadavky-pro-vyplatu-provize-affiliate-partnerum/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/cuales-son-los-requisitos-para-recibir-un-pago-de-afiliado/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/was-sind-die-voraussetzungen-fuer-eine-affiliate-auszahlung/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quais-sao-os-requisitos-para-um-pagamento-de-afiliado/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jaka-zakladni-pravidla-promovani-musim-dodrzovat/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/cuales-son-las-reglas-promocionales-clave-que-debo-seguir/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/was-sind-die-wichtigsten-werberichtlinien-die-ich-beachten-muss/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quais-sao-as-principais-regras-promocionais-que-devo-seguir/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/proc-bych-se-mel-pripojit-k-ftmo/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/proc-vybirate-poplatek/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/co-je-ftmo/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/kdo-se-muze-stat-ftmo-traderem/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/je-ftmo-seriozni-spolecnost/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/kde-mate-kancelar-a-jak-vas-mohu-kontaktovat/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jake-poplatky-si-uctujete-a-jsou-opakovane/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jake-jsou-dostupne-zpusoby-platby/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/zaplatil-jsem-objednavku-kdy-dostanu-ucet/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jak-se-jednotlive-ucty-od-ftmo-lisi/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/co-je-swingovy-typ-uctu-a-jak-funguje/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jak-dlouho-trva-nez-se-stanete-ftmo-traderem/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/co-je-ftmo-identity-a-kdy-ji-dokoncim/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jak-si-vyberu-sve-zisky/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/cs/faq/jaka-jsou-pravidla-obchodovani/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/hay-algo-que-me-descalifique-para-unirme-al-premium-programme/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/por-que-deberia-unirme-a-ftmo/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/por-que-hay-una-tarifa/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/what-is-ftmo/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/quien-puede-unirse-a-ftmo/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/es-ftmo-una-empresa-seria/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/where-is-your-office-how-do-i-contact-you/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/que-tarifas-cobran-y-son-recurrentes/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/what-payment-methods-are-available/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/he-pagado-mi-orden-cuando-recibire-la-cuenta/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/en-que-se-diferencian-las-distintas-cuentas-que-ofrece-ftmo/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/que-es-el-tipo-de-cuenta-swing-y-como-funciona/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/how-long-does-it-take-to-become-an-ftmo-trader/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/que-es-ftmo-identity-y-cuando-lo-completo/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/es/faq/como-puedo-retirar-mi-recompensa/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/warum-sollte-ich-ftmo-beitreten/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/warum-gibt-es-eine-gebuehr/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/was-ist-ftmo/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/wer-kann-ftmo-beitreten/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/ist-ftmo-ein-vertrauenswuerdiges-unternehmen/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/wo-haben-sie-ihr-buero-wie-kann-ich-sie-kontaktieren/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/welche-gebuehren-erheben-sie-und-fallen-sie-wiederkehrend-an/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/welche-zahlungsmethoden-gibt-es/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/ich-habe-meine-bestellung-bezahlt-wann-bekomme-ich-das-konto/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/worin-unterscheiden-sich-die-verschiedenen-konten-von-ftmo/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/was-ist-der-kontotyp-swing-und-wie-funktioniert-er/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/wie-lange-dauert-es-um-ein-ftmo-trader-zu-werden/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/was-ist-ftmo-identity-und-wann-schliesse-ich-sie-ab/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/wie-kann-ich-meine-belohnung-erhalten/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/de/faq/was-sind-die-handelsziele/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/porque-devo-aderir-a-ftmo/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/porque-existe-uma-taxa/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/o-que-e-a-ftmo/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quem-pode-aderir-a-ftmo/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/a-ftmo-e-uma-empresa-seria/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/onde-fica-vosso-escritorio-como-posso-vos-contactar/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/que-taxas-cobram-e-sao-recorrentes/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quais-os-metodos-de-pagamento-disponiveis/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/paguei-a-minha-ordem-quando-vou-receber-a-conta/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/em-que-diferem-as-varias-contas-disponibilizadas-pela-ftmo/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/o-que-e-o-tipo-de-conta-swing-e-como-funciona/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quanto-tempo-demora-a-tornar-se-um-ftmo-trader/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/o-que-e-a-ftmo-identity-e-quando-devo-conclui-la/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/como-posso-resgatar-a-minha-recompensa/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/quais-sao-os-objetivos-de-trading/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/tai-sao-nen-tham-gia-ftmo/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/tai-sao-phai-tra-phi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/ftmo-la-gi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/nhung-ai-co-the-tham-gia-ftmo/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/vi-cac-nhan-xet-danh-gia/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/where-is-your-office-how-do-i-contact-you/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/nhung-loai-phi-nao-duoc-tinh-va-chung-co-phai-la-phi-dinh-ky-khong/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/nhung-phuong-thuc-thanh-toan-nao-co-the-duoc-su-dung/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/toi-da-thanh-toan-cho-don-hang-khi-nao-toi-se-nhan-duoc-tai-khoan/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/cac-loai-tai-khoan-khac-nhau-do-ftmo-cung-cap-co-gi-khac-nhau/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/loai-tai-khoan-swing-la-gi-va-hoat-dong-ra-sao/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/how-long-does-it-take-to-become-the-ftmo-trader/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/danh-tinh-ftmo-la-gi-va-khi-nao-toi-phai-hoan-thanh-no/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/lam-the-nao-de-toi-rut-phan-thuong-cua-minh/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/vi/faq/cac-muc-tieu-giao-dich-la-gi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **FTMO** https://ftmo.com/en/faq/what-is-the-legal-relationship-between-an-ftmo-trader-and-ftmo-after-signing-the-ftmo-account-agreement/: Special deal on $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/que-son-los-objetivos-de-trading/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/cs/faq/jaky-je-rozdil-mezi-zustatkem-balance-a-equity/: 20% sleva na $100K 1-Step Challenge
- **FTMO** https://ftmo.com/es/faq/cual-es-la-diferencia-entre-el-balance-y-el-equity/: 20% de descuento en el 1-Step Challenge de $100K
- **FTMO** https://ftmo.com/de/faq/was-ist-der-unterschied-zwischen-balance-kontostand-und-equity/: auf die $100K 1-Step Challenge
- **FTMO** https://ftmo.com/pt/faq/qual-e-a-diferenca-entre-saldo-e-equidade/: 20% de Desconto no $100K 1-Step Challenge
- **FTMO** https://ftmo.com/vi/faq/su-khac-biet-giua-so-du-va-von-chu-so-huu-la-gi/: giảm 20% cho Thử thách FTMO 1-Bước $100K
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: Minimum withdrawal amount: $100 for funded account rewards and affiliate withdrawals. Rise payouts on funded accounts need at least $150 in  / Reward requests can be initiated from your dashboard and will be processed within 2 business days. A minimum withdrawal amount of $100 is re / These amounts are per payout . Each payout request must be for the full profit amount in your account (GFT does not offer partial withdrawal
- **BrightFunded** https://www.brightfunded.com/: $18M+ / $18M+ / $18M+
- **BrightFunded** https://brightfunded.com/futures: $18M+ / $18M+ / $18M+
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $975 / $975
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $1.807 / $1.850 / $1.004
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $1,807 / $1,850 / $1,004
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $1,004 / $1,004
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $1,807 / $1,850 / $1,004
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: How much does an Account Reset cost? (Evaluation & Funded)
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/9448420-how-much-money-can-i-earn-via-the-affiliate-program: 85% off each new customer's first order, up to $300, for 90 days. This is for newly registered affiliates; after 90 days, if you are not pro / 10% off all repeat orders and resets - On every later purchase and reset, for as long as the customer buys with the code. / $200
- **Goat Funded Futures** https://help.goatfundedfutures.com/flex-challenge.html: The Flex Challenge is a one-phase evaluation with no time limit, an optional daily drawdown chosen at checkout, and no consistency rule once / Optional daily drawdown, chosen at checkout. Hitting it is a hard breach / 80/20 profit split. The 90/10 add-on is only available when the daily drawdown is on
- **Goat Funded Futures** https://help.goatfundedfutures.com/eod-challenge.html: Funded reset : $499 (1st) / $599 (2nd) / $599 (1st) / $699 (2nd) / Not available / Funded reset $499 (1st) / $599 (2nd) $599 (1st) / $699 (2nd) Not available / Two resets are available per challenge. You can hold up to 5 funded accounts. The None consistency option costs extra at checkout and has a 
- **Goat Funded Futures** https://help.goatfundedfutures.com/drawdown.html: What is the 2% price limit rule? / What is the 2% price limit rule? / You can't open or hold a position while an instrument is within 2 percentage points of its CME price limit.
- **Goat Funded Futures** https://help.goatfundedfutures.com/trading-rules.html: Every plan uses the 1 minute rule, checked when you pass an evaluation and at each payout request: at least 70% of your closed trades and at / On funded accounts, you can't open or hold a position while an instrument is within 2 percentage points of its CME price limit. Profit from 
- **Goat Funded Futures** https://help.goatfundedfutures.com/payouts.html: The optional 90/10 Profit Share Add-On costs an additional 20% of the challenge price. The 90/10 add-on is only available when the daily dra
- **Goat Funded Futures** https://help.goatfundedfutures.com/plans.html: Optional daily drawdown, chosen at checkout: $1,000 (50K), $1,500 (100K), $2,500 (150K). Hitting it is a hard breach / 80/20 split. The 90/10 add-on, for 20% of the challenge price, is only available when the daily drawdown is on / Daily loss limit, evaluation None Optional $1,000 at checkout, closes the account if hit N/A Optional $1,000 at checkout, closes the account
- **AquaFunded Futures** https://www.aquafunded.com: Bolt can be passed in a single trading day. Flex and Daily take a few days depending on the consistency option you choose. Instant accounts 
- **AquaFunded Futures** https://www.aquafunded.com/: Bolt can be passed in a single trading day. Flex and Daily take a few days depending on the consistency option you choose. Instant accounts 

## Page changes today: 494 with real text changes (199 navigation-only)

- Topstep (firm) https://www.topstep.com/: +101 / -101 lines
- Tradeify (firm) https://tradeify.co/: +3 / -3 lines
- Alpha Futures (firm) https://alpha-futures.com/: +59 / -8 lines
- Blue Guardian (firm) https://www.blueguardian.com/: +26 / -14 lines
- FTMO (firm) https://ftmo.com/en/: +7 / -5 lines
- FTMO (firm) https://ftmo.com/en/faq/: +2 / -1 lines
- FXIFY (firm) https://fxify.com/: +5 / -5 lines
- The5ers (firm) https://the5ers.com/: +4 / -9 lines
- E8 Markets (firm) https://e8markets.com/: +43 / -43 lines
- BrightFunded (firm) https://brightfunded.com/: +4 / -8 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +57 / -88 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +151 / -44 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +1 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +47 / -4 lines
- Hyperliquid (docs) https://hyperliquid.gitbook.io/hyperliquid-docs: +1 / -1 lines
- Morpho (docs) https://docs.morpho.org/: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- blueberry-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/blueberry-futures: +2 / -2 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +2 / -2 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- hola-prime-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/hola-prime-futures: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +12 / -12 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +1 / -1 lines
- Funded Futures Network (firm) https://fundedfuturesnetwork.com/: +0 / -1 lines
- Traders Launch (firm) https://traderslaunch.com/: +33 / -4 lines
- The Trading Pit Futures (firm) https://thetradingpit.com/futures: +3 / -3 lines
- DayTraders (firm) https://daytraders.com/help/collections/19788884-trading-rules-and-guidelines: +1 / -1 lines
- E8 Futures (firm) https://helpfutures.e8markets.com/en/collections/10983843-products-rules: +1 / -1 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +10 / -10 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Aster docs (mm_program) https://docs.asterdex.com/: +3 / -1 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +6 / -6 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 12

### Stablecoin depegs (1)
- USDO: OpenDollar USDO at $0.9810, circulating $12,514,617 https://defillama.com/stablecoin/opendollar%20usdo

### Extreme funding (2)
- APE: funding +136%/yr, open interest $2,253,976 https://app.hyperliquid.xyz/trade/APE
- MEME: funding -4380%/yr, open interest $2,239,771 https://app.hyperliquid.xyz/trade/MEME

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- sky: SAEP-27: Update SubProxy Management to fund stSPK staking rewards from SPK buybacks https://forum.skyeco.com/t/saep-27-update-subproxy-management-to-fund-stspk-staking-rewards-from-spk-buybacks/28563

### Malaysia access / bot-role docs / market-maker programme changes (5)
- 1inch Fusion resolvers: changed: Updated this week https://help.1inch.io/en/articles/6796085-what-is-1inch-fusion-and-how-does-it-work
- Across relayers: changed: Introduction API Reference Contracts https://docs.across.to/relayers/running-a-relayer
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Aster docs: changed: What is Aster? | Asterdex / Skip to content Asterdex https://docs.asterdex.com/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### New Korean KRW listings (#395 forward log) (2)
- upbit: new KRW listing MEME2 (on Hyperliquid: False) — #395 paper short 
- upbit: new KRW listing RITUAL (on Hyperliquid: False) — #395 paper short 

### Source health
- N1 stablecoins: 475
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 527 transfers, COW price 0.10008787599999999, $611,703 to 50 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $59246.35
- N10 wick paper (#389 S2c): 2 fills since 2026-12-01; mean net 4.70%; paper P&L $-15; new today 1
- N10b wick paper (#520 S2c): 2 fills since 2026-12-01; mean net 4.43%
- N10c minute check: 4 fills checked; minute-confirmed with >= 10x size below bid: 100% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 0 fills since 2026-12-01
- N14 hourly cascade paper (#569 S2c): 4 trades since 2026-12-01; mean net 2.55%
- N15 Paradex wick paper (#636): 0 fills since 2026-12-01 (66 Paradex perps)
- N16 dTAO snapshots (#627/#626): 3 days logged; 133 subnets today (block 9638033)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 27 fills since 2026-12-01; mean net 7.94%; by venue {'aster': 17, 'extended': 9, 'dydx': 1}
- N19 #529 on Luno MY (D5): 1 fills since 2026-12-01; mean net -8.81%
- N20 HyperEVM gaps (NF29 S2): trades logged 17513, HL minutes 7805 today
- N21 Akash GPU (NF41 S2): models 26 today, rows 138
- N22 DEX new-pool bids (NF42): pools known 1055, scored today 50, fills today 1
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 4 logged since start, 0 on Hyperliquid; new today 2
- N12b Upbit frenzy signals (#551): 4 signals since 2026-12-01; new today 0

## Prop-firm promos (data/radar/prop_promos.md): 9 on pages today, 1 new
- NEW Funded Futures Network: 70% off   https://fundedfuturesnetwork.com/
