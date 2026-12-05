# Radar summary 2026-12-05

Baseline date: 2026-11-21

## Counts
- S2 protocols: 9185
- S1 reward pools: 1219
- S3 Merkl live: 676
- S4 governance hits: 65
- pages fetched ok: 1886
- pages total: 1933
- candidates surviving to ranking: 75
- of which all five filter parts verified: 17
- near-miss rows total: 25246

## Near-miss by stage/reason (top)

- first_pass / below threshold: 24150
- quality / DefiLlama outlier flag: 294
- filter / F4 price exposure, needs hedge; F5 TVL < $1,000,000: 290
- filter / F4 price exposure, needs hedge: 187
- filter / F5 TVL < $1,000,000: 117
- deep / F2 not long-lived: 52
- deep / F1 reward not persistent: 50
- quality / implausible APR > 1000%: 29
- filter / F3 single pool/venue on one chain (no reused setup); F4 price exposure: 13
- gone / disappeared from source (last seen 2026-12-03): 8
- gone / disappeared from source (last seen 2026-11-25): 7
- gone / disappeared from source (last seen 2026-12-04): 6
- gone / disappeared from source (last seen 2026-11-23): 6
- gone / disappeared from source (last seen 2026-11-26): 5
- gone / disappeared from source (last seen 2026-11-29): 5

## Top 25 by money per competitor (reward APR on competing capital)

| venue | chain | what pays | $/day | capital | reward APR % | F1 | F2 | stable | new | Malaysia |
|---|---|---|---|---|---|---|---|---|---|---|
| morpho | Ethereum | LEND Supply USDC on USD3l/USDC 86% | 1,473 | 2,688,317 | 20.0 | unverified | unverified | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | PYUSD-CRVUSD Curve reward tokens ['0x5D29949F8e64f | 7,161 | 14,472,608 | 18.1 | pass | fail | True | True | unverified-onchain |
| morpho-blue | Arbitrum | SARGT nan reward tokens ['0x133ddc6a198cea0e0591d9 | 4,465 | 9,588,318 | 17.0 | fail | fail | True | True | unverified-onchain |
| mento-v3 | Monad | AUSD-USDM nan reward tokens ['0xBC69212B8E4d445b23 | 833 | 1,796,838 | 16.9 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | EVAUSDT-EVAUSDC Curve reward tokens ['0xD533a94974 | 923 | 3,042,522 | 11.1 | pass | fail | True | False | unverified-onchain |
| morpho-blue | Base | RE7VENICEUSDC nan reward tokens ['0xacfe6019ed1a7d | 1,112 | 3,806,525 | 10.7 | fail | fail | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | BOLD-USDC Curve reward tokens ['0x6440f144b7e50D6a | 273 | 1,022,549 | 9.7 | pass | fail | True | True | unverified-onchain |
| morpho-blue | Ethereum | RE7COUSDC nan reward tokens ['0xa12cc123ba206d4031 | 1,724 | 6,496,982 | 9.7 | fail | fail | True | False | unverified-onchain |
| morpho-blue | Base | BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5 | 414 | 1,636,871 | 9.2 | pass | pass | True | True | unverified-onchain |
| convex-finance | Ethereum | FRXUSD-MSUSD nan reward tokens ['0xd533a949740bb33 | 720 | 2,861,535 | 9.2 | pass | unverified | True | False | unverified-onchain |
| morpho | Ethereum | LEND Supply USDT on USD3/USDT 91.5% | 1,132 | 4,767,577 | 8.7 | unverified | unverified | True | True | unverified-onchain |
| lista-lending | BSC | USDT nan reward tokens ['0xFceB31A79F71AC9CBDCF853 | 294 | 1,280,684 | 8.4 | fail | fail | True | False | unverified-onchain |
| upshift | Stellar | HOLD Supply PYUSD in Upshift sentPYUSD | 979 | 4,464,546 | 8.0 | unverified | pass | True | True | unverified-onchain |
| upshift | Stellar | HOLD Supply USDC in Upshift sentUSDC | 10,458 | 47,714,172 | 8.0 | unverified | pass | True | False | unverified-onchain |
| curve-dex | Ethereum | PMUSD-CRVUSD nan reward tokens ['0xD533a949740bb33 | 229 | 1,049,199 | 8.0 | pass | pass | True | False | unverified-onchain |
| flying-tulip-ftusd | Ethereum | SFTUSD staked ftUSD (FT rewards bought on open mar | 335 | 1,531,373 | 8.0 | pass | fail | True | False | unverified-onchain |
| dolomite | Ethereum | USDC nan reward tokens ['0xdA5e1988097297dCdc1f90D | 319 | 1,523,855 | 7.6 | pass | pass | True | True | unverified-onchain |
| dolomite | Ethereum | LEND Lend USDC on Dolomite | 491 | 2,349,879 | 7.6 | unverified | pass | True | False | unverified-onchain |
| loopscale-lending | Solana | USD.INFRA nan reward tokens ['dawn7ZUF7h7anFuEsDdA | 1,275 | 6,144,485 | 7.6 | fail | fail | True | True | unverified-onchain |
| stake-dao-yield | Ethereum | FRXUSD-MSUSD Curve reward tokens ['0xD533a949740bb | 656 | 3,216,163 | 7.4 | pass | fail | True | False | unverified-onchain |
| curve-dex | Ethereum | BOLD-USDC nan reward tokens ['0x6440f144b7e50D6a84 | 1,295 | 6,408,790 | 7.4 | pass | pass | True | False | unverified-onchain |
| aave | Ethereum | LEND Supply RLUSD to the Aave V4 Sentora Hub | 17,862 | 93,136,959 | 7.0 | unverified | unverified | True | False | unverified-onchain |
| stake-dao-yield | Ethereum | DOLA-SWANUSD Curve reward tokens ['0xD533a949740bb | 447 | 2,477,808 | 6.6 | fail | fail | True | True | unverified-onchain |
| bluefin-spot | Sui | USDSUI-USDC 0.01% reward tokens ['0x00000000000000 | 221 | 1,274,739 | 6.3 | pass | pass | True | False | unverified-onchain |
| sky-lending | Ethereum | USDS GROVE Farming Pool reward tokens ['0xb30FE1CF | 12,966 | 79,288,487 | 6.0 | fail | fail | True | False | unverified-onchain |

## Test queue (addendum 3: top 3 venues by 90-day mean of base + 0.9 x reward APR)

- ember (Sui) USDC Ember Concentrated Liquidity reward tokens ['0x00000000: 15.97%/yr over 90 d, TVL $1,334,915, pool 0a3c5663-73bd-4d8a-bdcc-5e529a8b741d
- bluefin-spot (Sui) USDSUI-USDC 0.01% reward tokens ['0x000000000000000000000000: 14.24%/yr over 90 d, TVL $1,274,739, pool e3887972-24e6-45a9-8ef5-bcc22b6b5739
- morpho-blue (Base) BITMXNBP nan reward tokens ['0xF197FFC28c23E0309B5559e7a166f: 8.92%/yr over 90 d, TVL $1,636,871, pool 0fce1c82-7429-451f-a41f-301fb9b28075

## Governance proposals mentioning incentives (last 45d, newest 25)

- grants.ssvnetwork.eth: [active] Grant Milestone Approval — [Anchor Client/Milestone (#3)] https://snapshot.org/#/grants.ssvnetwork.eth/proposal/0x51fe3a0dc5aec723cc0e318436dc06c17aa03082c439e92a66486f1c25be50c4
- sdfxn.eth: [active] Gauge vote FXN - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xa827026b9e5ce5252b3b61cdc747943fd69bceeca5ff8523c0540ed979297421
- sd-yieldbasis.eth: [active] Gauge vote YB - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sd-yieldbasis.eth/proposal/0x0f0e0cba6a92e1365c031951d9269a8e2f1c1c54936c0809100c1facc5d049eb
- sdfxs.eth: [active] Gauge vote FXS - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdfxs.eth/proposal/0x9686740a5db66a5f5d4f320469de6ad0afd108b459c0d2e8faf6600a5937cc2c
- sdcrv.eth: [active] Gauge vote CRV - 10/12/2026 - 23/12/2026 https://snapshot.org/#/sdcrv.eth/proposal/0x4825930cb11145143278c45cdc450b619ea0c643918f4ef61da3194f9d10c0b7
- sdcrv-gov.eth: [active] Activate sUSG/frxUSD LlamaLend V2 on Ethereum: set a 370,000 frxUSD borrow cap and 10% admin fee, and https://snapshot.org/#/sdcrv-gov.eth/proposal/0x627449d86a0427c71936c8a60d4670cb6529597f3532129f36dd767982f89263
- beets-gauges.eth: [active] Beets Sonic gauge vote (Round 50) https://snapshot.org/#/beets-gauges.eth/proposal/0x6a08ad6893105adf97a20ed009b00f07dcea5dc7285cab8c9e52430b515a737b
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
- assangedao.eth: [closed] AIP-22: Perpetual Fund grants, paid in $JUSTICE https://snapshot.org/#/assangedao.eth/proposal/0x08acb047d8f67bdfd35ba35df1b501238f8440f2cf2b72a76be2d2d3b42a8fa5
- sdfxn.eth: [closed] Gauge vote FXN - 26/11/2026 - 9/12/2026 https://snapshot.org/#/sdfxn.eth/proposal/0xe7837bf1209b388558d4e2beed0160f73cde4fad79a7fe4012849c93195614b3

## Prop-firm rule/price changes today: 475 pages

- **Topstep** https://www.topstep.com/: $3,000 / $3,000 / $2,400
- **Earn2Trade** https://www.earn2trade.com/: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE
- **Elite Trader Funding** https://elitetraderfunding.com/: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **E8 Markets** https://e8markets.com/: Average First Payout $5,824 / $82M+ in payouts processed since 2021, verified independently on PropFirmMatch, and PayoutJunction. Our Discord community of 42,956+ traders
- **HyroTrader** https://hyrotrader.com/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **Crypto Fund Trader** https://cryptofundtrader.com/: CFT’s 4th Anniversary!!!!! Buy 1, get 1 FREE upon payout. Use code 4YEARS (10% discount) — Until Dec 6
- **the-trading-pit-futures (via propfirmmatch)** https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: 50K accounts: $2000 / 100K accounts: $2500 / 150K accounts: $3000
- **Funded Futures Network** https://fundedfuturesnetwork.com/: $61.20 / $153 / $73.20
- **Topstep** https://www.topstep.com/live-funded-account-rules: Example : 2×$50K + $100K + $150K → $87.5K average → rounds to $100K Live size .
- **MyFundedFutures** https://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 20K 11 payouts / 2 Signature 10K 9 payouts
- **MyFundedFutures** https://myfundedfutures.com/plans/builder: $1,600.00 / $1,600.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid: $580.86 / $477.00 / $477.00
- **MyFundedFutures** https://myfundedfutures.com/plans/rapid-eod: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/plans/pro: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **Blue Guardian** https://www.blueguardian.com/payouts: $120.43 / $199.53 / $102.82
- **Earn2Trade** https://www.earn2trade.com/access: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE / How long does Access last, and is there an activation fee? Access is a one-time payment of $109 for 25K, $165 for 50K, $265 for 100K or $369 / How much does an evaluation reset cost? A reset costs $5 less than the price you paid for that evaluation, on every account size. The price 
- **Earn2Trade** https://www.earn2trade.com/terms-and-conditions: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE
- **Earn2Trade** https://www.earn2trade.com/customer-support-policy: Access 40% OFF Access 40% OFF + TCP and GAU 50% OFF Introducing Access: Simpler Rules. One-Time Payment. $0 Activation Fee. Use code GETACCE
- **FundedNext Futures** https://fundednext.com/terms-of-service: FundedNext Labs - Limited Slots. Real Experiments. / or get $1,000 extra / $ 306.9 $ 0.0 M+
- **Elite Trader Funding** https://elitetraderfunding.com/static-drawdown: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/direct-to-funded: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/elite: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/payouts: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/active-trade-days: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/drawdown-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/cost-to-get-funded-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/1-step-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/end-of-day-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/diamond-hands-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Elite Trader Funding** https://elitetraderfunding.com/fast-track-evaluation: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **E8 Markets** https://e8markets.com/e8-traders-stories: E8 Markets maintains one of the highest average payouts at $3,182 per payout. We provide top-notch support and superb trading conditions. Tr / 13h ago $50,000 Classic Markets +$358 / 13h ago $50,000 Classic Markets +$649
- **E8 Markets** https://e8markets.com/compare-simfi-funded-accounts: Average First Payout $5,824
- **Audacity Capital** https://audacitycapital.co.uk/funded-trader-program/: $960 / $4,077 / $1,225
- **HyroTrader** https://hyrotrader.com/start-trading/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/trading-rules/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/evaluations/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/transparency/: $9,900,633 / $1,846,556 / $1,506
- **HyroTrader** https://hyrotrader.com/faq/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/privacy-policy/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/terms-and-conditions/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/affiliate-terms-and-conditions/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **Crypto Fund Trader** https://cryptofundtrader.com/faq: CFT’s 4th Anniversary!!!!! Buy 1, get 1 FREE upon payout. Use code 4YEARS (10% discount) — Until Dec 6 / Both 1-phase and 2-phase evaluations have no minimum trading days requirement. Traders can complete each phase as soon as they reach the pro
- **Crypto Fund Trader** https://cryptofundtrader.com/refund-policy/: �.Q�4l>� ώ�f�C���Mh�d"�m�i ��s� �[�U%@��n@ d\w�v�S����& �( � �T������~!�>��$��)�q��2$r�����o^o!�e�$9n����fSU�Y Q#������\�2?
- **DayTraders** https://daytraders.com/payouts: $6,800 / $500 / $600
- **Funded Futures Network** https://fundedfuturesnetwork.com/payouts: $5,395,691 / Dec 26 $5,395,691 paid to date / Requested $600
- **DayTraders** https://daytraders.com/help/articles/17684724-static-drawdown: S2F Drawdown
- **Topstep** https://help.topstep.com/en/articles/13350348-topstep-holiday-trading-hours: Staying Outside the 2% Price Limit Zone
- **DayTraders** https://daytraders.com/help/articles/17704121-how-to-request-a-payout: S2F Payouts
- **Topstep** https://help.topstep.com/en/articles/14434175-topstepx: 👉 Important: Exchange rules limit live market data to one device or browser at a time. If you open TopstepX on a second device or in a secon
- **MyFundedFutures** https://myfundedfutures.com/plans/signature/leaderboard: ² Payouts are based on simulated account profits and are subject to rules compliance, trading day requirements, and firm review. See program / Permitted Instruments: Participants may trade, within the simulated environment only, standardized futures contracts listed on regulated U.S / 39.2% of participants who reached the simulated Funded Stage earned at least one payout²;
- **MyFundedFutures** https://myfundedfutures.com/coupons: $1,768.80 / $1,800.80 / $4,115.20
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12011241-hedging-what-you-should-know: 2% Price Limit Rule
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/10101257-understanding-live-funded-account-at-myfunded-futures: Flex Plan - $25,000 / A Comprehensive Guide
- **MyFundedFutures** http://myfundedfutures.com/plans/signature: Signature: Payouts Anytime | MyFundedFutures / 1 Signature 20K 11 payouts / 2 Signature 10K 9 payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/17573707-comprehensive-look-into-redesigned-pro-plan: Payout Policy Overview, Best and Fastest Prop-Firm Payouts
- **MyFundedFutures** https://help.myfundedfutures.com/en/articles/12879226-pro-plan-1day-addon: Guide to Your First Payout: Quick and Easy Process
- **TradeDay** https://www.tradeday.com/pt/cookie-policy: Os cookies funcionais são cookies que permitem que um Website se lembre das escolhas que fez no passado e da forma como utiliza o Website. P
- **Blue Guardian** https://www.blueguardian.com/faq/articles/18426605-how-payouts-work: Eligible payout requests are processed within 24 business hours. Business hours are 9 AM to 5 PM Dubai time, UTC+4, Monday to Friday, so thi
- **Earn2Trade** https://www.earn2trade.com/blog/trailing-drawdown-explained/: Does a trailing drawdown ever stop trailing? It depends on the firm’s rules. Some trailing drawdowns stop moving once the floor reaches the 
- **Elite Trader Funding** https://elitetraderfunding.com/risk-of-ruin-calculator: Elite Trader Funding has consistently accommodated my requests, even when the mistakes were entirely my own. Their willingness to work with  / I been with elite for over 3 years but never got a payout, I been close so many times but just couldn't cross over to 8th day,once when I di / Elite Trader Funding has serious top-5 prop firm potential. The customer bot solves problems fast, and email support is incredibly quick and
- **Goat Funded Trader** https://help.goatfundedtrader.com/rewards.html: Maximum overall loss: 12%. It is fixed from the starting balance, so on a $100,000 account your equity must stay above $88,000.
- **Alpha Capital Group** https://help.alphacapitalgroup.uk/en/articles/9293522-can-i-trade-news: To clarify, we define executing a trade as opening or closing a trade, either through a pending order (including a stop-loss or take-profit)
- **BrightFunded** https://futures-help.brightfunded.com/en/articles/17507316-brightplus-vs-brightcore-which-plan-is-right-for-me: First payout: 24 hours after your first trade, and balance above the buffer (start + MLL + $100). After each payout: 1% fresh profit of the 
- **Audacity Capital** https://audacitycapital.co.uk/tr/funded-trader-program/: $920 / $920
- **Audacity Capital** https://audacitycapital.co.uk/pt/funded-trader-program/: $960 / $4.077 / $1.225
- **Audacity Capital** https://audacitycapital.co.uk/tl/funded-trader-program/: $960 / $4,077 / $1,225
- **Audacity Capital** https://audacitycapital.co.uk/ar/funded-trader-program/: $4,077 / $1,225 / $4,077
- **Audacity Capital** https://audacitycapital.co.uk/hi/funded-trader-program/: $960 / $4,077 / $1,225
- **HyroTrader** https://hyrotrader.com/faq/evaluation-process/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/rules/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/hyrotrader-account/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/getting-started/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/trading-restrictions/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/platform/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/bybit-platform/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/tealstreet-terminal/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/hyro-platform/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/blofin-platform/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/orders-billing-taxes/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/certificates/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **HyroTrader** https://hyrotrader.com/faq/crypto-prop-firms/: All trading on HyroTrader takes place on simulated (demo) accounts that run on real exchange market data. There is no real-capital stage at 
- **Blueberry Futures** http://help.blueberryfutures.com/en/articles/12891015-drawdown-types-eod-vs-trailing-explained: How much does an Account Reset cost? (Evaluation & Funded)
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/6463833-is-verification-required: Verification is done through our KYC partner, Veriff. It is automated and usually takes only a few minutes. You can start it in your Dashboa
- **E8 Futures** https://helpfutures.e8markets.com/en/articles/5514278-accepted-countries: Payout availability. Can you verify with one of our payout providers? / All three must apply for you to trade and receive Payouts. / Our payout providers (WorkMarket and Rise) run their own verification under their own rules. Passing E8's KYC does not guarantee you can ver
- **DayTraders** https://daytraders.com/help/articles/18688099-payout-rules-for-all-accounts: S2F Payouts
- **E8 Futures** https://help.e8markets.com/en/articles/18310577-e8-classic-v-2: Minimum profit for payout is $100.

## Page changes today: 201 with real text changes (286 navigation-only)

- Topstep (firm) https://www.topstep.com/: +111 / -111 lines
- Alpha Futures (firm) https://alpha-futures.com/: +3 / -47 lines
- Earn2Trade (firm) https://www.earn2trade.com/: +3 / -3 lines
- Funded Futures Family (firm) https://www.fundedfuturesfamily.com/: +1 / -1 lines
- FXIFY (firm) https://fxify.com/: +5 / -5 lines
- Elite Trader Funding (firm) https://elitetraderfunding.com/: +20 / -18 lines
- The5ers (firm) https://the5ers.com/: +6 / -6 lines
- E8 Markets (firm) https://e8markets.com/: +44 / -44 lines
- HyroTrader (firm) https://hyrotrader.com/: +1 / -1 lines
- Crypto Fund Trader (firm) https://cryptofundtrader.com/: +5 / -4 lines
- propfirmmatch (directory) https://propfirmmatch.com/: +45 / -47 lines
- saveonpropfirms (directory) https://saveonpropfirms.com/: +18 / -17 lines
- Polymarket (docs) https://docs.polymarket.com/changelog: +10 / -1 lines
- Kalshi (docs) https://docs.kalshi.com/changelog: +6 / -2 lines
- Kamino (docs) https://docs.kamino.finance/: +1 / -1 lines
- Jupiter (docs) https://station.jup.ag/docs: +1 / -1 lines
- finotive-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/finotive-futures: +5 / -5 lines
- futureselite (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/futureselite: +2 / -2 lines
- traders-launch (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/traders-launch: +2 / -2 lines
- ylos-trading (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/ylos-trading: +2 / -2 lines
- e8-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/e8-futures: +2 / -2 lines
- brightfunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/brightfunded-futures: +2 / -2 lines
- the5ers-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the5ers-futures: +2 / -2 lines
- the-trading-pit-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/the-trading-pit-futures: +6 / -6 lines
- aquafunded-futures (via propfirmmatch) (directory_firm) https://propfirmmatch.com/futures/prop-firms/aquafunded-futures: +2 / -2 lines
- E8 Futures (firm) https://helpfutures.e8markets.com/: +1 / -1 lines
- Funded Futures Network (firm) https://fundedfuturesnetwork.com/: +17 / -17 lines
- Immunefi (contest) https://immunefi.com/bug-bounty/: +11 / -11 lines
- CoW solver onboarding (docs source) (bot_docs) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md: +1 / -2 lines
- Bebop (bot_docs) https://docs.bebop.xyz/: +1 / -1 lines
- CoW services (release) https://github.com/cowprotocol/services/releases.atom: +5 / -5 lines
- Orderly docs (mm_program) https://orderly.network/docs/home: +1 / -1 lines
- edgeX docs (mm_program) https://edgex-1.gitbook.io/edgeX-documentation: +1 / -0 lines
- DayTraders (firm) https://daytraders.com/help/articles/17697925-moving-from-pro-or-s2f-to-live: +1 / -0 lines
- Topstep (firm_sub) https://www.topstep.com/live-funded-account-rules: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/signature: +6 / -6 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/builder: +7 / -7 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid: +9 / -8 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/rapid-eod: +16 / -22 lines
- MyFundedFutures (firm_sub) https://myfundedfutures.com/plans/pro: +16 / -28 lines

## Non-prop leads (docs/PREREG_RADAR_NONPROP_20261124.md): new today 19

### Extreme funding (3)
- kPEPE: funding -104%/yr, open interest $8,441,302 https://app.hyperliquid.xyz/trade/kPEPE
- SAGA: funding +227%/yr, open interest $2,061,395 https://app.hyperliquid.xyz/trade/SAGA
- ALGO: funding -140%/yr, open interest $5,712,108 https://app.hyperliquid.xyz/trade/ALGO

### Audit contest prizes (1)
- Immunefi: page changed; largest amount in added text $500,000 https://immunefi.com/bug-bounty/

### Governance: incentives / bot programmes (1)
- balancer: KPK x Balancer DAO: Mandate Retrospective, February 2023 to September 2026 https://forum.balancer.fi/t/kpk-x-balancer-dao-mandate-retrospective-february-2023-to-september-2026/7327

### Perp-venue volume surges (10)
- Variational Omni: 24h volume $2,701,689,927, 2.7x the level 7+ days ago 
- LBank (Futures): 24h volume $6,893,766,465, 2.5x the level 7+ days ago 
- QFEX: 24h volume $381,217,226, 3.0x the level 7+ days ago 
- BTSE (Futures): 24h volume $1,885,509,619, 2.9x the level 7+ days ago 
- SoDEX (Futures): 24h volume $583,609,576, 2.1x the level 7+ days ago 
- Ondo Perps: 24h volume $405,432,595, 5.7x the level 7+ days ago 
- Pacifica: 24h volume $734,154,891, 2.4x the level 7+ days ago 
- Orderly (Derivatives): 24h volume $43,611,768, 3.6x the level 7+ days ago 
- Globe (Derivatives): 24h volume $38,078,046, 2.6x the level 7+ days ago 
- gTrade (Arbitrum): 24h volume $42,727,675, 2.4x the level 7+ days ago 

### Malaysia access / bot-role docs / market-maker programme changes (4)
- CoW solver onboarding (docs source): changed: - The [rules of the solver competition](/cow-protocol/reference/core/auctions/competition-rules) https://raw.githubusercontent.com/cowprotocol/docs/main/docs/cow-protocol/tutorials/solvers/onboard.md
- Bebop: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Bebop API Docs","colors":{"primary":"#0 https://docs.bebop.xyz/
- Orderly docs: changed: {"docsConfig":{"theme":"mint","$schema":"https://mintlify.com/docs.json","name":"Orderly","colors":{"primary":"#aa5cf8", https://orderly.network/docs/home
- edgeX docs: changed: EDGE ($EDGE) Token https://edgex-1.gitbook.io/edgeX-documentation

### Source health
- N1 stablecoins: 476
- N2 Hyperliquid perps: 235
- N3 CoW payouts (21d): 624 transfers, COW price 0.08189115735000001, $645,125 to 51 recipients
- N5 forums answering: 22/23
- N4 Cantina item keys: allowedSeverities,cantinaTriaged,company,createdAt,currencyCode,id,instructions,joined,kind,kycRequired,name,status,timeframe,totalFindings,totalRewardPot,url
- N4 statuses: {'cantina:complete': 144, 'sherlock:FINISHED': 30, 'cantina:judging': 1, 'cantina:escalations_ended': 1}
- N4 contests listed: 30 Sherlock, 146 Cantina
- N7 derivatives venues (CoinGecko): 100; BTC $43984.758996
- N10 wick paper (#389 S2c): 177 fills since 2026-12-01; mean net -3.48%; paper P&L $-149; new today 166
- N10b wick paper (#520 S2c): 158 fills since 2026-12-01; mean net -1.70%
- N10c minute check: 331 fills checked; minute-confirmed with >= 10x size below bid: 97% (bar 75%)
- N13 Aster listing paper (#541): 0 trades
- N13 Aster listing paper (#542): 0 trades
- N13 Aster new-perp wick paper (#536 S2c): 2 fills since 2026-12-01; mean net -8.80%
- N14 hourly cascade paper (#569 S2c): 75 trades since 2026-12-01; mean net -1.23%
- N15 Paradex wick paper (#636): 17 fills since 2026-12-01; mean net 2.85%; paper P&L $-104
- N16 dTAO snapshots (#627/#626): 5 days logged; 134 subnets today (block 9655469)
- N17 new-listing hourly bids (#682/#683): 0 fills since 2026-12-01
- N18 #529 other venues (NF35): 816 fills since 2026-12-01; mean net -4.48%; by venue {'aster': 443, 'extended': 231, 'backpack': 69, 'dydx': 39, 'pacifica': 34}
- N19 #529 on Luno MY (D5): 56 fills since 2026-12-01; mean net -0.44%
- N20 HyperEVM gaps (NF29 S2): trades logged 22590, HL minutes 7804 today
- N21 Akash GPU (NF41 S2): models 27 today, rows 192
- N22 DEX new-pool bids (NF42): pools known 1198, scored today 48, fills today 2
- N23 SC alert watch: weekly (Mondays)
- N12 Korea listings (#395): 5 logged since start, 0 on Hyperliquid; new today 0
- N12b Upbit frenzy signals (#551): 5 signals since 2026-12-01; new today 1

## Prop-firm promos (data/radar/prop_promos.md): 9 on pages today, 1 new
- NEW Funded Futures Network: 60% off code NEXUS  https://fundedfuturesnetwork.com/
