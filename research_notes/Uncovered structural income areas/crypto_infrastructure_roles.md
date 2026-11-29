# Paid blockchain infrastructure roles for a small technical entrant (late 2026)

Scope: ZK proving markets, oracle node / publisher roles, keeper / automation networks, ERC-4337 bundlers, cross-chain
message roles, restaking (AVS) operators. Researched 2026-11-29 with web search. **Network limits:** the sandbox could
not fetch docs.boundless.network, docs.succinct.xyz or blockeden.xyz (DNS blocked), so the figures from those sites come from
search-engine extracts of the pages, not full reads. Page dates were often not visible; older material is flagged.
Repo cross-check: `docs/NICHE_SWEEP_20261124.md` (#380, #381) already dismissed ZK provers and UMA proposing on 2026-11-24.

## 1. Mechanism and payer: who pays, and is it sustainable or subsidy?

### Takeaway
Almost every open role here is paid mainly in the protocol's own token (emissions) plus a thin layer of real user fees. Where
real fees exist (bundler gas spread, LayerZero DVN fees, ZK proof auctions), reverse auctions or competition push them toward
marginal cost. Where pay is generous, it is a token subsidy that is falling (Boundless, EigenLayer, Powerloom).

### Cited Findings
**ZK proving**
- Succinct: provers earn fees from proof auctions ("proof contests"). The rewards page says there are no extra subsidies at the moment. The same page still calls rewards "testnet PROVE", which conflicts with the August 2025 mainnet launch, so the page is probably stale — [Succinct docs: rewards](https://docs.succinct.xyz/docs/provers/running-a-prover/rewards); [The Block, 2025-08-05](https://www.theblock.co/news/ecosystems/2025-08-05-succinct-mainnet-prove-token-365606)
- Succinct's docs compare proving to mining or staking and say taking part "does not guarantee a return" — [Succinct docs: provers intro](https://docs.succinct.xyz/docs/provers/introduction)
- Boundless (RISC Zero) pays two ways: (a) requestor fees set in a reverse auction for each proof request; (b) Proof-of-Verifiable-Work (PoVW) ZKC emissions. Each PoVW epoch lasts 2 days (182.5 per year) — [Boundless docs: PoVW claiming](https://docs.boundless.network/zkc/povw-claiming-rewards); [Boundless on X, "The Real Economics of Proving"](https://x.com/boundless_xyz/status/2008896304810807584)
- Boundless says its median market-clearing price is under $0.04 per billion cycles, later about $0.03 per billion cycles. This is the vendor's own claim — [Boundless on X](https://x.com/boundless_xyz/status/2008896304810807584)
- Third-party commentary: the same proof cost about $1 a year earlier, and Cysic reports about $0.02 per Ethereum block proof on 16× RTX 5090 — [BlockEden, 2026-01-14](https://blockeden.xyz/blog/2026/01/14/boundless-risc-zero-decentralized-proof-market-zk/); [bex.co on Cysic Venus, 2026-04-17](https://bex.co/blog/2026/04/17/cysic-venus-multi-gpu-zk-proving-real-time-verification-bottleneck)
- Boundless's early-phase blog said provers could earn up to 6.66% of their stake in a single 2-day epoch during the first two weeks. This was a launch figure, not a steady-state rate — [Boundless blog: Proving is the new mining](https://boundless.network/blog/proving-is-the-new-mining)
- A 2026 report says Boundless is repurposing a roughly 4,000-GPU network for AI inference. The cost claims in it come from Boundless's own benchmarks — [AINave](https://ainave.com/tech-news/boundless-taps-idle-crypto-gpus-to-cut-ai-inference-costs)
- Repo note (third-party sourced, not re-verified today): Boundless reportedly pausing its core protocol (2026-11-05) and ending emissions in Q4 2026, with job fees "near zero". A search today for that announcement found nothing either way — `docs/NICHE_SWEEP_20261124.md` row #380

**Restaking / AVS operators**
- EigenLayer: operators originally took a flat 10% commission on AVS rewards. Rewards v2 lets each operator set its own fee per AVS — [EigenLayer docs: rewards overview](https://docs.eigenlayer.xyz/eigenlayer/rewards-claiming/rewards-claiming-overview); [Kiln](https://kiln.fi/post/eigenlayer-unveils-rewards-v2-and-slashing-for-2025)
- Third-party analysis (April 2026): only about three AVSs (EigenDA, EigenAI, EigenCompute) generate real fees. The rest pay in EIGEN emissions, points and airdrop expectations — [BlockEden, 2026-04-20](https://blockeden.xyz/blog/2026/04/20/eigenlayer-avs-revenue-reality-check-15b-restaking/)
- EIGEN programmatic emissions go mostly to operators and stakers who support more AVSs — [EigenCloud blog](https://blog.eigencloud.xyz/p/e95f7b9d-48a3-47fb-895b-180d051f546e/)
- Symbiotic: each network pays rewards split between stakers and operators. Operator shares follow stake or Relay voting power, and may be adjusted for performance — [Symbiotic docs: rewards](https://docs.symbiotic.fi/get-started/what/components/rewards)

**Cross-chain messaging**
- LayerZero: each application (OApp) pays its chosen DVNs per message (`DVNFeePaid` event). DVNs set their own prices per destination (`DstConfig`) and withdraw fees from the worker contract — [LayerZero docs: build DVNs](https://docs.layerzero.network/v2/workers/off-chain/build-dvns); [DVN technical reference](https://docs.layerzero.network/v2/workers/off-chain/dvn-technical-reference)
- DefiLlama shows LayerZero taking 0% of messaging fees, so the fees go to the workers (DVNs and executors) — [DefiLlama LayerZero v2](https://defillama.com/protocol/layerzero-v2)
- Hyperlane: validators in the default ISM earn a commission from the HYPER staking reward pool (a token subsidy). Stakers get the rest pro rata, paid monthly. "Expansion Rewards" go to the accounts that send fee-generating messages, not to relayers — [Hyperlane docs: protocol economics](https://docs.hyperlane.xyz/docs/protocol-economics/intro); [Gate Learn (third-party)](https://www.gate.com/learn/articles/hyper-sthyper-staking-rewards-slashing)
- Hyperlane relayers carry validator signatures on-chain. Search found no dedicated HYPER reward for relayers — [Hyperlane docs](https://docs.hyperlane.xyz/docs/protocol-economics/intro)

**Oracles**
- Pyth publishers: the application form describes a revenue share ("data publishers ... share in our success") — [Pyth publisher application (Tally)](https://tally.so/r/mZxGR0); [Pyth publishers page](https://www.pyth.network/publishers)
- UMA / Polymarket proposers: most proposals need a $750 bond and pay about a $5 reward (older guide: $2). A wrong proposal loses the bond — [Polymarket guide](https://polymarketguide.gitbook.io/polymarketguide-archive/basics/why-you-probably-shouldnt-propose); [Polymarket docs: UMA](https://docs.polymarket.com/developers/resolution/UMA)
- Chainlink: node-operator stakers stake 1,000–75,000 LINK, and a node operator can be slashed 700 LINK under v0.2 — [Chainlink staking](https://chain.link/economics/staking); [Chainlink staking v0.2 overview](https://blog.chain.link/chainlink-staking-v0-2-overview)

**Keepers / bundlers**
- ERC-4337 bundlers earn the spread between the fees on user operations (UserOps) and the gas they pay on-chain — [BundleBear 2024 review](https://bundlebear-app.vercel.app/year-in-review/2024)
- Keep3r: jobs pay preset KP3R rewards to bonded keepers. An early-era piece put total keeper earnings at only $15K–30K, and a 2020 user report cites about $15 for one job (both old) — [OpenZeppelin Defender guide](https://docs.openzeppelin.com/defender/v1/guide-keep3r); [webthreecon Substack](https://webthreecon.substack.com/p/andres-next-frontier-the-keep3r-network)
- Powerloom snapshotters are paid in POWER tokens. One month into mainnet, about 1.5M POWER had been paid in total (≈1,408 per node, recent daily average 34 POWER per node). Telegram post, about January 2025 — [Powerloom Telegram](https://t.me/s/powerloomprotocol/201)

### Inferences
- Real user fees exist for DVNs, bundlers and proof auctions, but in each case the market is either a price-cutting auction or controlled by whoever owns the app relationship (bundlers, DVNs). A newcomer with no clients gets almost nothing.
- Token-emission pay (PoVW, EIGEN, HYPER, POWER) is the kind of subsidy that draws crowds and then shrinks, the same pattern the repo measured for points campaigns (#764–766, `docs/CANDIDATES.md`).

### Gaps
- Gelato executor pay, Chainlink Automation and CCIP node pay, and Brevis and Aligned prover/operator pay: no sources found in this session.
- Exact ZKC and PROVE emission totals per epoch and current token prices: not retrieved (docs sites blocked).

## 2. Entry: permissionless or approval? Stake or bond? Hardware?

### Takeaway
Only a few roles are truly open to a newcomer: Succinct and Boundless provers (stake plus GPUs), running your own LayerZero DVN (open but with no demand unless apps choose you), ERC-4337 bundling, Keep3r jobs and Powerloom snapshotting. The higher-paying roles are curated or permissioned: Pyth, Chronicle, Wormhole, Hyperlane default-ISM validators, the Axelar active set, Chainlink feeds and Polymarket UMA proposals.

### Cited Findings
| Role | Entry | Stake / bond | Hardware | Source |
|---|---|---|---|---|
| Succinct prover | Docs call it "open and permissionless"; a 2026 roadmap summary lists permissionless proving as a *future* goal, so the two conflict | ≥1,000 PROVE (own or delegated; "may change"). More stake lets a prover join more auctions at once. FAQ says slashing is not enabled; other pages describe a 50 PROVE slash | GPU provers | [quickstart](https://docs.succinct.xyz/docs/provers/running-a-prover/quickstart); [FAQ](https://docs.succinct.xyz/docs/provers/setup/faq); [intro](https://docs.succinct.xyz/docs/provers/introduction); [Binance Square summary](https://www.binance.com/cs/square/post/35855727678913) |
| Boundless prover | Open. PoVW rewards require staked ZKC, and work done before staking earns nothing | Reward cap per epoch = stake ÷ 15 (150 ZKC → max 10 ZKC per epoch); stake can be slashed for failed delivery | GPUs | [PoVW claiming](https://docs.boundless.network/zkc/povw-claiming-rewards); [staking](https://docs.boundless.network/zkc/staking) |
| Lagrange prover (EigenLayer AVS) | Launched June 2024 with 20+ institutional operators (Coinbase, OKX, Kraken, P2P, Nethermind…); self-registration was "planned" | Collateralised commitments, slashing or non-payment for missed deadlines | Provers | [Lagrange blog](https://www.lagrange.dev/blog/lagrange-deploys-first-production-ready-zk-prover-network-powered-by-coinbase-kraken-and-okx); [YieldNest screen (undated): ~55 operators, "operator limits: none"](https://hackmd.io/@YieldNestRisk/lagrange-zk-prover-screen) |
| EigenLayer / Symbiotic / Karak operator | Registration is open, but income depends on attracting delegated stake | Delegated stake from others | Servers per AVS | [EigenLayer docs](https://docs.eigenlayer.xyz/eigenlayer/rewards-claiming/rewards-claiming-overview); [Symbiotic docs](https://docs.symbiotic.fi/get-started/what/components/rewards); [DEXTools Karak guide](https://www.dextools.io/tutorials/what-is-karak-network-universal-restaking-guide-2026-ko) |
| LayerZero DVN | "Anyone can run a DVN"; each app picks its own DVNs | None at protocol level | Nodes or RPC for each chain served | [LayerZero blog](https://layerzero.network/blog/layerzero-v2-explaining-dvns); [docs](https://docs.layerzero.network/v2/concepts/verification-execution-services) |
| Hyperlane validator (paid) | Must be selected into the default ISM: fill in the Validator Survey, register as a Symbiotic operator, wait for an opening; self-stake is the main selection criterion | HYPER self-stake | Validator node | [Hyperlane docs](https://docs.hyperlane.xyz/docs/protocol-economics/intro) |
| Wormhole guardian | Fixed set of 19 (13-of-19 signatures); the set is changed by guardian governance; members are large validator companies | — | A full node for every connected chain | [Wormhole docs](https://wormhole.com/docs/learn/infrastructure/guardians) |
| Axelar validator | Must out-stake the 75th validator (Figment). Coinbase said top 50 as of Sept 2022, so the two sources conflict | Stake above the active-set cutoff | Validator node | [Figment](https://docs.figment.io/docs/axelar); [Coinbase guide](https://www.coinbase.com/developer-platform/discover/protocol-guides/guide-to-axelar) |
| Chainlink node operator | Stake band 1,000–75,000 LINK. Community staking was reported full (40.875M LINK) in May 2026 (third-party) | LINK; 700 LINK slash | Node | [chain.link staking](https://chain.link/economics/staking); [Everstake, May 2026](https://everstake.one/resources/blog/chainlink-staking-multi-chain-guide) |
| Pyth publisher | Application form; publishers are exchanges, market makers and trading firms that submit their own prices; "no capital or hardware requirements" | — | — | [Pyth publishers](https://www.pyth.network/publishers); [Pyth forum (community)](https://forum.pyth.network/t/what-institutional-buyers-actually-check-before-signing-an-oracle-contract/2609) |
| Chronicle validator | Curated "reputable, battle-tested organizations" (e.g. Bitcoin Suisse, Steakhouse, Block Analitica, Infura, Etherscan) | — | — | [Chronicle docs](https://docs.chroniclelabs.org/validators/); [The Block](https://www.theblock.co/post/338141/bitcoin-suisse-steakhouse-financial-block-analitica-validators-oracle-chronicle-protocol) |
| RedStone provider / AVS operator | Each provider runs `redstone-node`; there is also a RedStone AVS operator guide | Not found | Node | [GitHub](https://github.com/redstone-finance/redstone-node); [RedStone AVS docs](https://docs.redstone.finance/docs/network-tokenomics/restaking-avs/running-avs-operator-mainnet/) |
| API3 | First-party oracle: data providers run their own nodes, so it is not open to third parties | — | — | [Chainstack comparison (third-party)](https://chainstack.com/learn/compare/defi-oracle-tools-comparison/) |
| UMA proposer (Polymarket) | Now whitelisted (Managed Optimistic Oracle V2, UMIP-189) | $750 bond | — | [The Block](https://www.theblock.co/post/366507/polymarket-uma-oracle-update) |
| Keep3r keeper | Bond KP3R, 3-day delay; some low-risk jobs are open to anyone | KP3R bond | Bot | [OpenZeppelin](https://docs.openzeppelin.com/defender/v1/guide-keep3r) |
| Powerloom snapshotter | Stake 10K POWER (later rule); originally a node-NFT mint | 10K POWER | Light node | [Powerloom Telegram](https://t.me/s/PowerLoomProtocol/198); [NodeOps](https://docs.nodeops.xyz/nodes-info/powerloom) |
| ERC-4337 bundler | Open software, but volume follows the apps that send their UserOps to a given bundler | ETH for gas float | Server | [BundleBear](https://bundlebear-app.vercel.app/year-in-review/2024) |

- Boundless says GPU hardware for Base-scale rollup proving can exceed $6.5M. That is a rollup's in-house comparison, not a small prover's entry cost — [Boundless on X](https://x.com/boundless_xyz/status/2008896304810807584)

### Inferences
- Paid roles fall into two groups. Open roles (provers, bundlers, keepers, DVNs) pay little or need customers. Well-paid seats (Wormhole, Pyth, Chronicle, Hyperlane default ISM, top Axelar or Chainlink) are handed out on reputation or stake ranking. USD 15–60K buys neither the reputation nor a top-75 stake rank in most of these networks.

### Gaps
- Chainlink Automation and CCIP node-operator onboarding, Gelato executor onboarding, Brevis ProverNet and Aligned operator rules: not found in this session (the repo radar notes Gelato docs were unreachable in earlier runs too).
- Current Succinct minimum stake beyond the 1,000 PROVE stated in the docs: no 2026 changelog found.

## 3. Evidence of earnings: dashboards, operator counts, concentration, small-operator figures

### Takeaway
No source gives median or small-operator earnings for any of these roles. Public dashboards exist (Succinct explorer, BundleBear, EigenLayer and Symbiotic on-chain claims, Chronicle dashboard, LayerZero `DVNFeePaid` events), but the figures found so far are totals or market shares, and they point to heavy concentration.

### Cited Findings
- Succinct explorer has Trends and Provers pages (proofs fulfilled, prover success rates), but the cached pages showed only placeholder zeros. Reported totals at mainnet launch: over 5M proofs fulfilled across 35+ protocols (2025) — [Succinct explorer](https://explorer.succinct.xyz/); [Succinct blog](https://blog.succinct.xyz/network/the-succinct-network-explorer-is-live/); [TechBullion](https://techbullion.com/succinct-the-first-decentralized-prover-network-launches-on-mainnet/)
- Boundless: about 4,000 GPUs on the network (2026 report). The repo note says 1,500+ provers — [AINave](https://ainave.com/tech-news/boundless-taps-idle-crypto-gpus-to-cut-ai-inference-costs); `docs/NICHE_SWEEP_20261124.md`
- EigenLayer: about $18B TVL and about 1,900 operators (third-party, February 2026, unverified) — [Coinpaprika](https://coinpaprika.com/education/eigenlayer-restaking-how-ethereum-restaking-unlocks-extra-eth-yield/). Earlier reporting flagged centralisation risk and operators "in the red", and a solo staker said small operators were not practical (more than two years old) — [Blockworks](https://blockworks.com/news/eigenlayer-at-risk-of-centralization); [DL News](https://www.dlnews.com/articles/defi/why-eigenlayer-operators-are-in-the-red/)
- Lagrange: 20+ operators at launch (2024), about 55 later (undated screen) — [Lagrange](https://www.lagrange.dev/blog/lagrange-deploys-first-production-ready-zk-prover-network-powered-by-coinbase-kraken-and-okx); [hackmd](https://hackmd.io/@YieldNestRisk/lagrange-zk-prover-screen)
- ERC-4337 bundler shares (third-party estimates, method unclear): Q1 2026 — Pimlico about 38% of UserOps, Coinbase about 22%, Stackup about 15%, Alchemy about 12%. Q1 2025 estimate: Pimlico 45%, Stackup about 25%, Alchemy about 15% — [eco.com](https://eco.com/support/en/articles/14797818-bundler-networks-mempool-for-smart-accounts); [Chainscore](https://www.chainscorelabs.com/blog/account-abstraction-fixing-crypto-ux/bundler-economics-and-mev/why-bundlers-are-the-new-rent-seekers)
- BundleBear 2024 on-chain revenue for the whole year (search extract, not checked against the page): Particle ≈ $302K, Coinbase ≈ $154K, Biconomy ≈ $130K, Pimlico ≈ $98K, Alchemy ≈ $80K — [BundleBear 2024](https://bundlebear-app.vercel.app/year-in-review/2024)
- Powerloom: 5,200–5,300+ snapshotter lite nodes (date unclear). About 34 POWER per node per day in early mainnet (about January 2025) — [Coinspeaker](https://www.coinspeaker.com/powerloom-tops-one-billion-data-snapshots-ahead-of-mainnet-launch); [Powerloom Telegram](https://t.me/s/powerloomprotocol/201)
- Keep3r: forum reports of "too many keepers" for some jobs (old) — [OpenZeppelin forum](https://forum.openzeppelin.com/t/multiple-keep3r-network-transaction-failures/4653)
- UMA: the repo note records 98.6% of requests settling undisputed, so there is little dispute income (third-party, 2026-11-24) — `docs/NICHE_SWEEP_20261124.md` #381

### Inferences
- Bundling: the top bundlers by revenue made only about $80K–300K a year in 2024, and those are the leaders with app relationships. An independent newcomer would get a share near zero.
- LayerZero DVN revenue can be measured exactly from `DVNFeePaid` events, but no published per-DVN figure was found.

### Gaps
- Median or small-operator earnings for any role: **not found**.
- Top-N shares of Succinct and Boundless prover earnings: not found (explorer pages would not render; docs blocked).
- Per-DVN LayerZero revenue, per-validator Hyperlane commission, and per-operator EigenLayer or Symbiotic revenue: not found.

## 4. Malaysia: jurisdiction restrictions or KYC

### Takeaway
No source found in this session names a Malaysia restriction or a KYC requirement for any of these operator roles. Several are curated or institutional (Pyth, Chronicle, Wormhole, Hyperlane default ISM), which in practice means an identity or entity check.

### Cited Findings
- Hyperlane validators must fill in a Validator Survey before selection (contents not seen) — [Hyperlane docs](https://docs.hyperlane.xyz/docs/protocol-economics/intro)
- Pyth publisher entry is through an application form — [Tally form](https://tally.so/r/mZxGR0)
- Repo note: 1inch Fusion resolvers need KYC and are capped at 10 (shown here as an example of how open bot roles can be gated) — `docs/NICHE_SWEEP_20261124.md` #372
- EigenLayer's Season 1 airdrop had region exclusions (this applied to the airdrop, not to the operator role) — `docs/PREREG_AIRDROP_20261123.md`

### Inferences
- Permissionless on-chain roles (Succinct and Boundless proving, DVNs, bundling, Keep3r) need no KYC at the protocol level. Tax and Securities Commission Malaysia treatment of token income is a separate question that was not researched.

### Gaps
- Malaysia-specific terms for each network: not found. Hyperlane survey and Pyth form contents: not seen.

## 5. Free data to measure it

### Takeaway
Most of these roles can be measured from free on-chain data, so a pre-registered stage 1 pilot is possible without paying for data. The cheapest ones to measure are LayerZero DVN fees, ERC-4337 bundler spreads, and Boundless/Succinct auction prices.

### Cited Findings
- LayerZero emits `PacketSent` and `DVNFeePaid` events naming the paid DVNs and amounts, which gives per-DVN revenue from logs — [LayerZero docs](https://docs.layerzero.network/v2/workers/off-chain/build-dvns)
- Succinct explorer (proofs, provers, success rates) and the prover Network API; the docs tell users to check the Base Fee and Price per bPGU of recent fulfilled requests — [explorer](https://explorer.succinct.xyz/trends); [Network APIs](https://docs.succinct.xyz/docs/provers/building-a-prover/api)
- Boundless publishes market pricing, and PoVW rewards are claimed on-chain per epoch — [Boundless on X](https://x.com/boundless_xyz/status/2008896304810807584); [PoVW docs](https://docs.boundless.network/zkc/povw-claiming-rewards)
- BundleBear dashboards (UserOps, revenue per bundler); Basescan labels ERC-4337 bundler addresses — [BundleBear](https://bundlebear-app.vercel.app/year-in-review/2024); [Basescan label](https://basescan.org/accounts/label/erc-4337-bundler)
- Symbiotic Rewards v2 publishes Merkle roots that operators claim against (operator payouts are visible on-chain) — [Symbiotic docs](https://docs.symbiotic.fi/get-started/what/components/rewards)
- Chronicle validator dashboard — [Chronicle docs](https://docs.chroniclelabs.org/validators/)
- LayerZero aggregate fees — [DefiLlama](https://defillama.com/protocol/layerzero-v2)

### Inferences
- Under the repo's staged-test rule, a stage 1 pilot could pull 2 months of `DVNFeePaid` logs on 2 chains, plus Boundless or Succinct fulfilled-request prices, through the GitHub Actions fetch job (`scripts/fetch_public.py`), because these docs and explorer hosts are blocked from the sandbox.

### Gaps
- Whether the Succinct and Boundless explorers have documented public JSON APIs suitable for bulk download: not confirmed.

## 6. Realistic annual profit for a small entrant (USD 15–60K capital, programming skills)

### Takeaway
No official or third-party source shows a small independent operator making money in any of these roles. The evidence points to roughly zero to a few thousand USD a year, and it is negative for GPU proving once hardware and price risk on the staked token are counted. This is an inference, not a measured figure. The only roles with real fees (bundling, DVNs) need business relationships rather than capital or code.

### Cited Findings
- Official: Succinct says proving "does not guarantee a return" and offers no extra incentives at the moment — [Succinct docs](https://docs.succinct.xyz/docs/provers/introduction)
- Official / vendor: Boundless prices are under $0.04 per billion cycles in a marginal-cost reverse auction, and PoVW rewards are capped at stake ÷ 15 per epoch — [Boundless on X](https://x.com/boundless_xyz/status/2008896304810807584); [PoVW docs](https://docs.boundless.network/zkc/povw-claiming-rewards)
- Third-party: only about three EigenLayer AVSs pay real fees — [BlockEden](https://blockeden.xyz/blog/2026/04/20/eigenlayer-avs-revenue-reality-check-15b-restaking/)
- Third-party: bundler market led by Pimlico, Coinbase, Stackup and Alchemy; 2024 leader revenue $80K–300K per year each — [eco.com](https://eco.com/support/en/articles/14797818-bundler-networks-mempool-for-smart-accounts); [BundleBear](https://bundlebear-app.vercel.app/year-in-review/2024)
- Anecdotal: Polymarket guide warns new proposers that it is not "free money" and that they often lose the $750 bond, for a $5 reward — [Polymarket guide](https://polymarketguide.gitbook.io/polymarketguide-archive/basics/why-you-probably-shouldnt-propose)
- Anecdotal: Keep3r keeper earnings capped and thin (old); Powerloom about 34 POWER per node per day (early 2025, USD value not found) — [webthreecon](https://webthreecon.substack.com/p/andres-next-frontier-the-keep3r-network); [Powerloom Telegram](https://t.me/s/powerloomprotocol/201)

### Inferences (assumed, not measured)
- **ZK proving (Succinct, Boundless):** a likely range of −USD 5K to +5K a year on USD 15–60K (GPU rig plus stake). Reverse auctions push fees to marginal cost against operators with about 4,000 GPUs; emissions are falling or (per the repo note) ending. Main risk: drawdown on the PROVE or ZKC stake. Fails the repo's "someone else pays / not crowded" shape.
- **EigenLayer, Symbiotic or Karak operator:** close to USD 0 without outside delegation. Commission × delegated stake × mostly-emission AVS yield; delegators choose established operators. Fails.
- **LayerZero DVN or executor:** USD 0 unless apps pick you. Fees are real, but the business is selling to integrators, not a bot edge. Fails the structural test, though the fee events are worth one cheap measurement of concentration.
- **ERC-4337 bundler:** close to USD 0 for an independent; leaders with app relationships made five to six figures a year in 2024. Fails.
- **Hyperlane, Wormhole, Axelar, Chainlink, Pyth, Chronicle, API3:** not reachable for a newcomer with this capital (curated, institutional or stake-ranked).
- **UMA proposing:** whitelisted now, $5 per $750 at risk. Fails (already dismissed in repo #381).
- **Keep3r and Powerloom:** small token rewards with crowded keepers or nodes; at most hundreds to low thousands of USD a year, with token-price risk. Fails.
- Compared with the repo benchmark (Topstep recycling, $3,689 a year net), none of these roles has evidence of beating it with the stated capital. The best evidence quality is "official mechanism + vendor pricing"; no realised small-operator P&L exists in any source found.

### Gaps
- Realised P&L of any small prover, operator, DVN or keeper: **not found**.
- Current PROVE, ZKC, HYPER and POWER prices and per-epoch emission totals: not retrieved, so USD reward yields cannot be computed from sources here.
- Verification of the reported Boundless pause / emission end (2026-11-05): not confirmed or refuted in this session.
