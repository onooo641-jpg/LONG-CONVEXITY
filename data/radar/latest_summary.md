# Radar summary 2026-11-30

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9135
- S1 reward pools: 1244
- S3 Merkl live: 693
- S4 governance hits: 57
- pages fetched ok: 1822
- pages total: 1867
- candidates surviving to ranking: 79
- of which all five filter parts verified: 17
- near-miss rows total: 20223

## Near-miss by stage/reason (top)

- first_pass / below threshold: 19230
- quality / DefiLlama outlier flag: 288
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 261
- filter / F4 price exposure, needs hedge: 172
- filter / F5 TVL < $1,000,000: 95
- deep / F2 not long-lived: 50
- deep / F1 reward not persistent: 48
- quality / implausible APR > 1000%: 24
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 12
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-29): 5
- gone / disappeared from source (last seen 2026-11-26): 5
- gone / disappeared from source (last seen 2026-11-22): 5
- filter / F3 single pool/venue on one chain (no reused setup): 4

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| curve-dex | Ethereum | BOLD-LUSD nan reward tokens ['0x6440f144b7e50D6a84 | 987 | 1,544,191 | 23.3 | fail | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 11,432 | 18,949,134 | 22.0 | pass | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 2,627 | 4,598,248 | 20.9 | pass | fail | True | True | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 7,812 | 14,257,923 | 20.0 | pass | pass | True | False | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 830 | 2,277,957 | 13.3 | fail | fail | True | False | unverified-onchain |
| dolomite | Ethereum | USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D | 1,788 | 6,118,340 | 10.7 | pass | pass | True | False | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 850 | 2,915,391 | 10.6 | unverified | pass | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 819 | 3,105,417 | 9.6 | pass | unverified | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 435 | 1,713,698 | 9.3 | fail | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,976 | 7,873,089 | 9.2 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 946 | 3,828,965 | 9.0 | pass | fail | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 336 | 1,471,104 | 8.3 | pass | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 13,292 | 60,642,798 | 8.0 | unverified | pass | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 3,648 | 16,643,903 | 8.0 | unverified | pass | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 869 | 4,029,399 | 7.9 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 784 | 3,642,274 | 7.9 | fail | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 289 | 1,404,863 | 7.5 | pass | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-FRXUSD nan reward tokens ['0xD533a949740bb33 | 268 | 1,305,135 | 7.5 | pass | pass | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 564 | 2,771,446 | 7.4 | fail | fail | True | True | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 17,195 | 84,903,092 | 7.4 | fail | fail | True | False | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 346 | 1,729,550 | 7.3 | fail | fail | True | False | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 254 | 1,291,740 | 7.2 | pass | pass | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 18,629 | 97,135,478 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-DUSD nan reward tokens ['0xd533a949740bb330 | 489 | 2,643,117 | 6.8 | fail | unverified | True | False | unverified-onchain |
| morpho-blue | Stable | GPYUSDSE nan reward tokens ['0x28f1f38a9f7db1f769a | 15,213 | 84,320,579 | 6.6 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.87%/yr over 90 d, TVL $1,316,541, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.36%/yr over 90 d, TVL $1,291,740, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- dolomite (Ethereum) USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D4dFE7909e8: 7.61%/yr over 90 d, TVL $6,118,340, pool 20e45c3e-7de7-4d34-89e7-20858ecdf252

## Governance proposals mentioning incentives (last 45d, newest 25)

- sdcrv-gov.eth: [active] Activate USD3/frxUSD LlamaLend V2 on Ethereum: set a 2,500,000 frxUSD borrow cap and 10% admin fee, a https://snapshot.org/#/sdcrv-gov.eth/proposal/0x58180ee0462779cfe2addf37e96f033f6797c5e00b33a0406f23949d01164598
- pantherprotocol.eth: [active] PIP-45: Activating Internal Transfers, Updating the Token Whitelist and Rewards for the Polygon Zone, https://snapshot.org/#/pantherprotocol.eth/proposal/0x5af096b01a8703c292569e564a17e800c54315b0b2ce1900e6c01ca0d506ef72
- sdcrv-gov.eth: [closed] Add a gauge for the following FXSwap pool on Ethereum mainnet: fynd-pilot wethusdc https://snapshot.org/#/sdcrv-gov.eth/proposal/0xbb27d57f03759035c305a479580c30500d4d3a1c983d675044ce600a1081b28f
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

## Prop-firm rule/price changes today: 536 pages

- **Blue Guardian** https://www.blueguardian.com/: $676.00 / $1,040.00
- **Funded Futures Family** https://www.fundedfuturesfamily.com/: $32M+ paid to traders as of Nov 2026. Plans currently from $17.90 one time on TruTik with code FFONE. / $91.80 $204 one time for Prime $50K / $17.90 $179 one time for $25K
- **The5ers** https://the5ers.com/: 16י Avg Payout Time / Monthly zero-fuss payouts
- **E8 Markets** https://e8markets.com/: Over $81M paid out to traders who trained impulse into discipline / E8 One Most customizable product · Pass in one day · Uncapped earnings E8 Pro Daily payouts · Static drawdown · No payout caps E8 Classic Da / 30% OFF $5K $48 $34 30% OFF $10K $88 $62 30% OFF $25K $188 $132 30% OFF $50K $288 $202 30% OFF $100K Recommended $488 $342 30% OFF $200K $79
- **Audacity Capital** https://audacitycapital.co.uk/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Goat Funded Futures** https://goatfundedfutures.com/: $57 / $76 / $122
- **AquaFunded Futures** https://aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **Traders Launch** https://traderslaunch.com/: Premium $100K–$300K Static #1 on PropScore TL Drops Limited Drops / Get Premium from $99 / TL Drops are how we launch new account types: numbered drops, each on sale for a limited time at a launch price. Get an email the moment the
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: 1 Signature 5K 4 payouts / 2 Signature 5K 4 payouts / 3 Signature 20K 3 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $320.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $676.80 / $808.20 / $813.60
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: $676.80 / $808.20 / $813.60
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: $3,829.50 / $5,715.84 / $3,040.80
- **Blue Guardian** https://www.blueguardian.com/payouts: $191.06 / $824.50 / $188.87
- **FundedNext Futures** https://fundednext.com/privacy-policy: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **The5ers** https://the5ers.com/faqs/: Bootcamp 6 Articles FAQ 29 Articles General 17 Articles High Stakes 13 Articles Hyper Growth 8 Articles New Program: ProGrowth 5 Articles NE
- **E8 Markets** https://e8markets.com/e8-traders-stories: in earnings paid to E8 traders. Over $81M in earnings paid to E8 traders. / E8 Markets maintains one of the highest average payouts at $3,202 per payout. We provide top-notch support and superb trading conditions. Tr / 2h ago $50,000 Classic Markets +$513
- **E8 Markets** https://e8markets.com/e8-markets-privacy-policy: Your payment information, and other identifying information may be collected by E8 Funding and / or through its third-party vendors, includi / We collect and use your Personal Data when we have a legitimate purpose to do so, including but not limited to the following reasons:
- **E8 Markets** https://e8markets.com/e8-markets-cookies-policy: We use both session and persistent Cookies for the purposes set out below: / Targeting and Advertising Cookies
- **E8 Markets** https://e8markets.com/legal/affiliate: These Terms and Conditions (the “Agreement”) govern the relationship between the participant of this Affiliate Program (the “Affiliate”) and / This Agreement supersedes and replaces all prior affiliate program agreements, including but not limited to the previous Forex Affiliate Pro / (d) Discount Code: A code assigned to the Affiliate which generates commission on any order or reset purchased using that code.
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: E8 One Most customizable product · Pass in one day · Uncapped earnings E8 Pro Daily payouts · Static drawdown · No payout caps E8 Classic Da / 30% OFF $5K $48 $34 30% OFF $10K $88 $62 30% OFF $25K $188 $132 30% OFF $50K $288 $202 30% OFF $100K Recommended $488 $342 30% OFF $200K $79 / $5K
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $8,500 / $1,570 / $3,416
- **HyroTrader** https://hyrotrader.com/transparency/: $9,780,160 / $1,785,673 / $1,517
- **Traders Launch** https://traderslaunch.com/results: Results & Payouts | Traders Launch
- **Traders Launch** https://traderslaunch.com/payout-rules: Payout Rules | Traders Launch
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/15935817-e8-zero-starter-and-max: Built for Futures traders who want minimal payout restrictions. The consistency rule is only in the challenge stage, which means that trader / Free reset every time after achieving 4 payouts on a single account. / $150,000 - $1,995
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/11755943-e8-signature: Unlimited Trading Days - There is no time limit but you need to place and close at least one trade each 7 days. / Unlimited Trading Days – There is no time limit but you need to place and close at least one trade every 7 days. / On E8 Signature, for your current payout, only profit earned during the current cycle is eligible. Meaning Unused profits from previous cycl
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $3,829.50 / $5,715.84 / $3,040.80
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12011241-hedging-what-you-should-know: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $25,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: 1 Signature 5K 4 payouts / 2 Signature 5K 4 payouts / 3 Signature 20K 3 payouts
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: Traders on funded accounts can generate a maximum profit of $4,000 per trading day. / Traders on funded accounts can generate a maximum profit of $4,000 per trading day.
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17568582-what-changes-between-evaluation-and-sim-funded: BrightCore: why can't I request a payout?
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $825 / $825 / $2.920
- **Audacity Capital** https://audacitycapital.co.uk/es/funded-trader-program/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/fr/funded-trader-program/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/it/funded-trader-program/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $8.500 / $1.570 / $3.416
- **Audacity Capital** https://audacitycapital.co.uk/de/funded-trader-program/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $8,500 / $1,570 / $3,416
- **Audacity Capital** https://audacitycapital.co.uk/ru/funded-trader-program/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $3,416 / $3,416 / $2,350
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $8,500 / $1,570 / $3,416
- **Audacity Capital** https://audacitycapital.co.uk/ja/funded-trader-program/: $5K アカウント 35 % OFF / $32 （通常$49） / $10K アカウント 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/wissam/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/hari-prakash-ramasamy/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **Audacity Capital** https://audacitycapital.co.uk/success/funded-trader-story/shahin/: $5K 35 % OFF / $32 $49 / $10K 35 % OFF
- **AquaFunded Futures** https://www.aquafunded.com: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable
- **AquaFunded Futures** https://www.aquafunded.com/: One account · Pro Instant 100K $364 was $560 One-time fee • 100% refundable

## Page changes today: 547

- Blue Guardian (firm) https://www.blueguardian.com/: +2 / -6 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +11 / -13 lines
- FundedNext Futures (firm) https://fundednext.com/futures: +1 / -1 lines
- FundedNext (firm) https://fundednext.com/: +1 / -1 lines
- FTMO (firm) https://ftmo.com/en/: +3 / -3 lines
- FTMO (firm) https://ftmo.com/en/faq/: +1 / -1 lines
- FXIFY (firm) https://fxify.com/: +2 / -2 lines
- Goat Funded Trader (firm) https://goatfundedtrader.com/: +7 / -7 lines
- The5ers (firm) https://the5ers.com/: +11 / -11 lines
- E8 Markets (firm) https://e8markets.com/: +93 / -44 lines
- Audacity Capital (firm) https://audacitycapital.co.uk/: +31 / -31 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +9 / -9 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +18 / -18 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +4 / -4 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +12 / -2 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +1 / -1 lines
- Kamino (docs) https://docs.kamino.finance/: +18 / -18 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- goat-funded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/goat-funded-futures: +2 / -2 lines
- trade-the-pool (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/trade-the-pool: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +3 / -3 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- Goat Funded Futures (firm) https://goatfundedfutures.com/: +16 / -16 lines
- AquaFunded Futures (firm) https://aquafunded.com/: +8 / -10 lines
- Traders Launch (firm) https://traderslaunch.com/: +9 / -31 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +8 / -8 lines
- BNM financial consumer alert list (regulator_my) https://www.bnm.gov.my/financial-consumer-alert-list: +0 / -2 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +23 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +27 / -27 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +23 / -16 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +6 / -6 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 8

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (4)
- morpho: [RFC] punkquidity Grant Request: Monthly Morpho Vault Withdrawal Report https://forum.morpho.org/t/rfc-punkquidity-grant-request-monthly-morpho-vault-withdrawal-report/2539
- morpho: Grant Proposal: Floor, automatic cap cuts for Morpho vaults when a collateral's bridge setup breaks https://forum.morpho.org/t/grant-proposal-floor-automatic-cap-cuts-for-morpho-vaults-when-a-collaterals-bridge-setup-breaks/2537
- cow: Grant Application - Independently checkable GPv2Order hash and signer recovery https://forum.cow.fi/t/grant-application-independently-checkable-gpv2order-hash-and-signer-recovery/3833
- cow: Grant Application - GrantScope: Verified Grant Discovery & Funding Transparency for Ethereum and CoW DAO https://forum.cow.fi/t/grant-application-grantscope-verified-grant-discovery-funding-transparency-for-ethereum-and-cow-dao/3832

### Malaysia access / bot-role docs / market-maker programme changes (3)
- BNM financial consumer alert list: changed:  https://www.bnm.gov.my/financial-consumer-alert-list
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home

### Source health
- N1 stablecoins: 470
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 633 transfers, COW price 0.0967913755, $728,813 to 52 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,entryFee,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:live': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $59213.5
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
- N20 HyperEVM gaps (NF29 S2): trades logged 8119, HL minutes 7802 today
- N21 Akash GPU (NF41 S2): models 29 today, rows 58
- N22 DEX new-pool bids (NF42): pools known 552, scored today 0, fills today 0
- N23 SC alert watch: 2 watch-term matches; new this check 0
- N12 Korea listings (#395): 1 logged since start, 0 on Hyperliquid; new today 0
