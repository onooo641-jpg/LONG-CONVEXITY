# Ethical MEV-adjacent and validator/staking-operator opportunities for a small entrant (as of late 2026)

Research date: 2026-11-29. Method: web search only. Direct page fetches failed because this sandbox blocks
arxiv.org, solana.org and forum.arbitrum.foundation. So most figures below come from search-result summaries
of the named sources, not from reading the full documents. Treat exact numbers as "reported by" the cited source,
not as verified. No on-chain measurement was run for these notes.

Repo context (verified from repo files, 2026-11-29): this repo already dismissed MEV backrunning/atomic arbitrage
at desk (#36, "latency race won by specialist searchers", `docs/AUDIT_ALL_AREAS_20261124.md`) and Arbitrum Timeboost
(U14, `docs/IDEAS_UNCHARTED_20261125.md`). Lending liquidations on smaller Aave-style venues (#100, workstream B)
PASSED its pre-registered test at 7 venues (`docs/CANDIDATES.md`). That is the closest MEV-adjacent idea that has
shown measured outside-top-3 earnings in this repo. The findings below mostly support the earlier dismissals.

## 1. Atomic arbitrage / backrunning on L2s and fast chains: profit concentration, competition, infra

### Takeaway
On every chain with data, arbitrage value goes to a few searchers, and blockspace is crowded with spam from thousands
of bots. Ordering on the main L2s has moved to priority-fee auctions: Base has had 200 ms Flashblocks since July 2025,
and an Arbitrum DAO vote in June 2026 replaced Timeboost with priority gas auctions. These auctions reward speed and
fee-bidding scale. No source gives a median searcher profit, and nothing found shows that a small new searcher earns
reliably.

### Cited Findings
**Arbitrum / Timeboost**
- Timeboost earned about 2,442.84 ETH for the Arbitrum DAO from about January 2025 to April 2026. Express-lane access became concentrated as competition fell, which lowered clearing prices. The study counts 32 auction winners and 40 bidders — [arXiv 2509.22143v2, "The Express Lane to Spam and Centralization"](https://arxiv.org/html/2509.22143v2)
- An earlier version of the same study (April to July 2025) found two entities dominated express-lane access — [arXiv 2509.22143v1](https://arxiv.org/html/2509.22143v1)
- A secondary summary says three entities won 99.74% of auctions. This figure was not confirmed in the primary excerpts — reported via search summary of [arXiv 2509.22143](https://arxiv.org/html/2509.22143)
- In late February 2026 Kairos, a secondary marketplace for the express lane, became the dominant express-lane controller. Competitive bidding fell further — [arXiv 2509.22143v2](https://arxiv.org/html/2509.22143v2)
- Timeboost earned about $7.46M in cumulative fees. Kairos pushed annualised revenue down to about $2M — [Arbitrum forum AIP: Transition Arbitrum One to PGA](https://forum.arbitrum.foundation/t/constitutional-aip-transition-arbitrum-one-ordering-policy-to-priority-gas-auctions-pga/30942)
- Quarterly Timeboost revenue fell from $2.22M (Q4 2025) to $184K (Q3 2026), citing DefiLlama. This is a third-party aggregator — [Coinpaprika](https://coinpaprika.com/education/arbitrum-vs-optimism-vs-base)
- Timeboost captured 1.74% of atomic-arbitrage revenue on Arbitrum. The comparable shares were 28.83% on Ethereum via MEV-Boost and 7.34% on Base via priority fees — reported via search summary of [arXiv 2509.22143v2](https://arxiv.org/html/2509.22143v2)
- An onchain vote in June 2026 approved replacing Timeboost with per-transaction Priority Gas Auctions (PGA). The forum proposal is dated 3 June 2026. Arbitrum docs say PGA activates "some time after" the vote. Proceeds go 97% to the DAO treasury and 3% to the Arbitrum Developer Guild — [Crypto Briefing](https://cryptobriefing.com/arbitrum-priority-gas-auctions-replace-timeboost/); [The Defiant](https://thedefiant.io/news/blockchains/arbitrum-replaces-timeboost-with-per-transaction-priority-auctions); [Arbitrum docs: Introduction to PGA](https://docs.arbitrum.io/how-arbitrum-works/timeboost/how-to-use-timeboost)
- One search summary dated activation to 23 September 2026 (attributed to L2BEAT). The activation date is unconfirmed by a primary source — search summary only.

**Base / Optimism / Unichain**
- Base moved from one 2-second auction per block to ten 200 ms Flashblocks auctions in July 2025. The study identifies 3,032 active searchers, against 8,053 control addresses. Searcher priority fees fell by 0.187 gwei, which is 59% of the pre-period level. Before Flashblocks, 98% of searcher fee value sat in the first tenth of block gas; afterwards it was 28%. Higher-fee transactions reverted behind lower-fee winners in 1.9–2.7% of contested opportunities by value. This is an unreviewed preprint (Anchuri, Felten, Mamageishvili) — [arXiv 2610.03922](https://arxiv.org/abs/2610.03922); [Arbitrum Research forum](https://research.arbitrum.io/t/priority-gas-auction-cadence-and-searcher-competition/9816)
- On large arbitrage trades on Base, the mean gas bid fell from 89 to 17 gwei after Flashblocks. A separate Base/Unichain paper finds Flashblocks localised fee competition to the first slot — search summary of related papers listed with [arXiv 2610.03922](https://arxiv.org/pdf/2610.03922)
- Speculative transactions are 37% of all Base transactions. Speculative arbitrage bots are 92% of the state-invariant transactions attributed to MEV bots on Base. Data cover Ethereum, Base and Optimism from September 2023 to July 2025 — [arXiv 2607.24172, "There Will Be Spam"](https://arxiv.org/pdf/2607.24172)
- Two searcher entities sent more than 80% of Base spam (secondary analysis). The top five speculative bots sent about 15% of state-invariant arbitrage transactions on Base — search summary of [arXiv 2607.24172](https://arxiv.org/pdf/2607.24172) and [AFT 2025 "Optimistic MEV in Ethereum L2s"](https://arxiv.org/pdf/2506.14768)
- In Q1 2025, cyclic arbitrage used about 7% of gas on Arbitrum, 51% on Base and 55% on Optimism. Most attempts did not execute, and success rates were especially low among the top Base contracts — [AFT 2025, "Optimistic MEV in Ethereum Layer 2s"](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/LIPIcs.AFT.2025.28/LIPIcs.AFT.2025.28.pdf)
- There is also a paper on revert-based MEV on fast-finality rollups (not read) — [arXiv 2506.01462](https://arxiv.org/html/2506.01462v4)

**Solana**
- Over one year (2025 data) there were about 90.4M successful arbitrage trades, averaging $1.58 each and $142.8M in total. The largest single trade was $3.7M. This is a Helius report relayed by Gate, not verified at source — [Gate Learn](https://www.gate.com/learn/articles/the-power-play-behind-solana-s-mev)
- A vendor blog claims "$480M+ cumulative searcher profits via Jito bundles" by Q2 2026, with no primary source. It does not reconcile with the Helius figure — [RPC Fast](https://rpcfast.com/blog/solana-mev)
- In SOL-USDC arbitrage, "crank" searchers do just under a third of volume and earn about 25% of profit while paying very little for compute and write locks — [Temporal](https://www.temporal.xyz/writing/motivating-a-resource-and-inclusion-fee)
- Searchers commonly pay 50–70% of expected profit as Jito tips. Jito-Solana runs under about 92–95% of stake. These are vendor blogs — [Dysnix](https://dysnix.com/blog/solana-arbitrage-bot-setup); [cryptoguide.business](https://cryptoguide.business/en/guide/advanced/jito-jto-solana-liquid-staking-mev-2026)

**Polygon (for comparison)**
- Spam-based arbitrage is more common, but auction-based arbitrage is more profitable — [arXiv 2508.21473](https://arxiv.org/pdf/2508.21473)

### Inferences
- Average Solana arbitrage profit is about $1.58 per trade and tips take 50–70% of expected profit. At that margin, only operators with very high volume and colocated infrastructure can cover costs.
- On Base, 3,032 active searchers compete for value that is 51% of gas yet mostly fails to execute. Thousands of bots fail to win, so this is not an under-served niche.
- Moving Arbitrum from Timeboost to PGA removes the auction barrier, but entrants now face the same open priority-fee race as on Base. The 32 Timeboost winners show the specialists are already in place. This confirms the repo's U14 dismissal; it does not reopen it.
- For a $15–60K entrant, the realistic expected profit from generic atomic arbitrage on these chains is about $0 or negative after infrastructure and failed-transaction gas. This is an inference: no median-searcher dataset was found.

### Gaps
- Not found: the median searcher's profit or the number of profitable searchers on any chain. The papers report counts and concentration, not net P&L by searcher.
- Not found: Sui and HyperEVM arbitrage concentration data. No source on HyperEVM MEV turned up.
- Not found: Unichain-specific searcher data beyond the remark that Flashblocks localise competition. Unichain's priority/TEE ordering design was not checked.
- Not verified: the 99.74% three-entity Timeboost figure and the PGA activation date.
- Not checked: libMEV and EigenPhi dashboards (fetches blocked). Free alternatives are Dune spellbooks for `dex.trades`, plus the replication data shipped with the arXiv papers above.

## 2. CEX-DEX arbitrage capacity for small players

### Takeaway
Measured CEX-DEX arbitrage on Ethereum is almost entirely captured by about 3 searchers that are integrated with block
builders. The leaders keep thin margins because most of the value goes to their builders. A small player without
builder integration, fee-tier exchange accounts and inventory cannot compete.

### Cited Findings
- From about August 2023 to March 2025, 19 searchers extracted about $233.8M from 7.2M CEX-DEX arbitrages. Three searchers captured about three-quarters of the volume and value, and centralisation rose. The two largest, SCP and Wintermute, are vertically integrated with the builders beaverbuild and rsync — [AFT 2025, "Measuring CEX-DEX Extracted Value and Searcher Profitability"](https://drops.dagstuhl.de/storage/00lipics/lipics-vol354-aft2025/html/LIPIcs.AFT.2025.26/LIPIcs.AFT.2025.26.html); [arXiv 2507.13023](https://arxiv.org/pdf/2507.13023v2)
- Exclusive searchers share most extracted value with affiliated builders and sometimes run at negative net profit — same paper, via search summary
- One summary claims the top-3 share rose to about 90% by early 2025. This conflicts with the paper's "about three-quarters" — [Cointelegraph](https://cointelegraph.com/news/mev-arbitrageurs-ethereum-centralized?amp=&amp=)
- A January 2026 paper on 1-second subslots reports that one searcher (0xa69) captured 55.7% of identified arbitrages and that beaverbuild had 41.8% builder share — [arXiv 2601.00738](https://arxiv.org/pdf/2601.00738)
- A blog says SCP and Wintermute keep about 10–15% of extracted value. Low reliability — [Coincraft](https://coincraft.io/en/blog/mev-searcher-top10-sandwich-arbitrage-2026)

### Inferences
- Only 19 searchers were active across about 19 months, and the top 3 hold about 75%. With builder integration and inventory financing as barriers, this market is closed to a $15–60K entrant on Ethereum L1.
- CEX-DEX arbitrage on L2s (Base, Arbitrum) faces the same priority-fee race as in section 1. Malaysia also complicates CEX access: Bybit is geoblocked per earlier repo notes, and Malaysian residents are supposed to use SC-registered exchanges.

### Gaps
- Not found: CEX-DEX concentration on L2s or Solana for 2026.

## 3. Order-flow-auction backrunning (MEV-Share, MEV Blocker, Merkle)

### Takeaway
These systems are permissionless for searchers and allow only backruns, so they fit the ethics boundary. By design they
pass most of the value back to users: 90% by default on MEV-Share, and 90% of the bid on MEV Blocker. No 2026 data was
found on searcher counts or searcher profits, so earnings for a small entrant are unproven.

### Cited Findings
- MEV-Share refunds 90% to the user by default. Sources disagree on whether the other 10% goes to the searcher or the validator. The orderflow originator can set the split — [TierZero](https://tierzero.dev/blog/flashbots-mev-share-evm-backrunner-bot-guide); [mevdao.org](https://mevdao.org/blog/flashbots-protect-vs-mev-blocker-which-private-rpc-should-you-use)
- MEV-Share nodes accept only backruns, per Flashbots documentation as quoted by a third party — [Fidesium](https://fidesium.com/blog/backrunning/)
- In MEV Blocker, searchers bid to backrun but cannot front-run or sandwich. The winning builder must refund 90% of its bid to the user — [mevdao.org](https://mevdao.org/blog/flashbots-protect-vs-mev-blocker-which-private-rpc-should-you-use); [Fidesium](https://fidesium.com/blog/backrunning/)
- A 2025 benchmark of private RPCs (data now about 18 months old) — [arXiv 2505.19708](https://arxiv.org/html/2505.19708v1)
- A third-party 2026 blog describes the searcher market as an oligopoly — [hoge.gg](https://hoge.gg/mev-oligopoly-2026-who-profits-dark-forest/)

### Inferences
- Users receive about 90% of each opportunity, and searchers bid against each other for the rest. In a competitive auction the winner's margin tends toward zero. This suits a skilled hobbyist learning the field, not a reliable income stream. It is an inference, not measured.
- Merkle: no current data found.

### Gaps
- Not found: 2026 searcher counts, win concentration or searcher P&L for MEV-Share, MEV Blocker or Merkle. Flashbots and CoW DAO publish dashboards and data (Flashbots transparency, CoW Dune dashboards), but they could not be fetched here.
- Not found: whether MEV-Share or MEV Blocker run on L2s in 2026.

## 4. Liquidation protection / automation services (DeFi Saver-type) and keepers

### Takeaway
No 2026 data was found on the earnings of DeFi Saver-type automation operators. This repo has already measured the
adjacent lending-liquidation niche (#100), which passed at 7 smaller venues. That remains the best-evidenced
MEV-adjacent income here, and it rests on the repo's own data, not this web search.

### Cited Findings
- Repo, not web: #100 lending-liquidation bonuses on smaller Aave-style venues PASSED (7 venues pass the outside-top-3 test) — `docs/CANDIDATES.md`, `docs/PREREG_LIQUIDATIONS_20261120.md`
- Repo, not web: Drift keepers/fillers were dismissed (cents per fill, speed race), and 1inch resolvers and deBridge takers were also dismissed — `docs/AUDIT_ALL_AREAS_20261124.md`

### Inferences
- DeFi Saver-type services earn fees from users. Selling to users needs marketing and trust, which falls under the repo's creativity/marketing exclusion. Running the automation as a keeper for someone else's protocol is a speed race like the keepers above.

### Gaps
- Not found: DeFi Saver, Instadapp or Gelato keeper revenue per operator, or whether third-party executors are permissionless in 2026.

## 5. JIT liquidity

### Takeaway
JIT liquidity is a near-monopoly with tiny returns and huge capital needs. The academic study finds it dilutes existing
LPs by about 85%, which arguably harms passive LPs, so it sits at the edge of the ethics boundary. A $15–60K entrant
cannot do it.

### Cited Findings
- On Uniswap v3 over 20 months: 36,671 JIT attacks earned about 7,498 ETH. One bot (0xa57…6CF) took 92% of the profit. Average ROI was 0.007%. Capital needed averaged 269 times the swap volume. Existing LPs were diluted by about 85%, while swappers got prices 0.139% better — [Xiong et al., IACR ePrint 2023/973](https://eprint.iacr.org/2023/973) (data from 2023 or earlier)
- On Uniswap v4, the top v3 sandwich bot ran 7,031 JIT positions in a 91-day window. This is a vendor dashboard — [Bitquery](https://bitquery.io/investigations/uniswap-v3-vs-v4)
- A paper on the active/passive LP gap in v3/v4 pools on Ethereum, Arbitrum and Base — [arXiv 2609.37963](https://arxiv.org/html/2609.37963)

### Inferences
- With one bot taking 92% of profit and a 0.007% ROI, JIT is not a fit. The leading v4 JIT operator also sandwiches users, which is the excluded behaviour.

### Gaps
- Not found: a peer-reviewed JIT study on v4 or on L2s for 2025–26.

## 6. Validator / node operation with small stake

### Takeaway
Small-validator economics got worse in 2026 on most chains. In November 2026 Solana's Foundation Delegation Program
(SFDP) was capped at 100 validators with a 12-month limit. Solana's Alpenglow upgrade may cut vote costs sharply, but
that is single-source and its activation is unconfirmed. Aptos needs at least 1M APT to run a validator. Cosmos Hub
needs about 50–150K ATOM to enter the active set, and margins at the bottom are thin. Hyperliquid needs 10K HYPE of
self-stake for a 24–27-seat set. EigenLayer restaking-operator rewards collapsed: only 24 operators had allocated
stake as of October 2026. No source showed positive net income for a new operator with $15–60K and no outside
delegation.

### Cited Findings
**Solana**
- SFDP changes from November 2026: a 12-month membership limit, at most 100 validators at a time (down from about 330–337), graduation once outside stake passes 300,000 SOL, and members must self-host. Existing members outside the limits retire in weekly tranches. The Foundation is moving to "discretionary staking". Reports date the change to 6 or 10 November 2026 — [Solana Compass](https://solanacompass.com/news/solana-foundation-puts-a-12-month-limit-and-300000-sol-exit-on-its-validator-delegation-program); [KuCoin news](https://www.kucoin.com/news/flash/solana-tightens-validator-funding-rules-sets-12-month-participation-limit); [TechFlow](https://www.techflowpost.com/en-US/article/35254)
- Infrastructure rules from 1 May 2026: participants must sit on an ASN and hosting provider with less than 25% of network stake and a data centre with at most 15%, and must hold under 1,000,000 SOL total stake. A tracker also lists FIFO or priority-fee scheduling in 50 ms windows and no TPU censorship — [solana.org delegation criteria](https://solana.org/delegation-criteria) (official page, read via search summary only); [SFDP 2026 rules tracker](https://solanavalidators.wiki/trackers/sfdp-2026-rules-tracker/)
- Independent validators have pushed back on the changes as a threat to small-operator viability — [KuCoin blog](https://www.kucoin.com/blog/solana-validator-rules-decentralization)
- Under the old vote-fee model, voting cost about 1–2.2 SOL/day (about 365–800 SOL/yr). Break-even estimates range from about 40K to 256K SOL of stake, and the sources conflict. SFDP vote-cost coverage could bring break-even to about 75K SOL at 5% commission — [Falcontrace](https://www.falcontrace.xyz/articles/solana-validator-economics-a-practical-guide-to-costs-revenue-and-profitability-in-2026); [Phase](https://www.phase.cc/blog/solana-validator-economics); [The Good Shell](https://thegoodshell.com/solana-validator-cost/) (vendor blogs)
- A vendor blog puts total running cost at about $60K a year — [The Good Shell](https://thegoodshell.com/solana-validator-cost/)
- Alpenglow (SIMD-0326) reportedly replaces vote fees with a burned 0.8 SOL ticket per epoch (about 292 SOL/yr) from about 21 October 2026. A Helius estimate attributed by a blog cuts break-even from about 4,850 SOL (~$800K) to about 450 SOL (~$75K). This is single-source and conflicts with the break-even figures above — [Spotedcrypto](https://www.spotedcrypto.com/solana-alpenglow-validator-costs-2026/)
- Validator count fell from about 2,560 (2023) to about 770 (early 2026) — reported in search summary of [Bybit wiki](https://www.bybit.com/en/wiki/article/are-solana-validators-profitable-in-2025/) / [Falcontrace](https://www.falcontrace.xyz/articles/solana-validator-economics-a-practical-guide-to-costs-revenue-and-profitability-in-2026)

**Sui / Aptos**
- Aptos validator stake must be between 1M and 50M APT. Proposal 183 (March 2026) added a 2.1B supply cap and halved staking rewards — [aptos.dev staking](https://aptos.dev/network/blockchain/staking); [Everstake](https://everstake.one/resources/blog/sui-vs-aptos-staking-rewards-comparison-2026)
- Sui is reportedly moving to a minimum of 3 voting power (about 0.03% of total stake) under SIP-39, against an older figure of 30M SUI. Activation is unconfirmed — [Everstake](https://everstake.one/resources/blog/sui-vs-aptos-staking-rewards-comparison-2026)
- No foundation delegation programme for small validators was found for Sui or Aptos (not found).

**Cosmos**
- A 2026 guide puts Cosmos Hub active-set entry at about 50,000–150,000 ATOM — [The Good Shell](https://thegoodshell.com/cosmos-validator-requirements/)
- A paused draft to cut the Hub active set from 180 to 100 says low-ranked validators have "very limited economics" — [Cosmos Hub forum](https://forum.cosmos.network/t/paused-draft-reduce-the-cosmos-hub-active-validator-set-from-180-to-100/17153)
- Older analyses: typical opex is $200–600 a month per chain, and over 74% of Hub validators were at risk of being unprofitable with fewer than six consumer chains. These are dated — [interchain-security issue #784](https://github.com/cosmos/interchain-security/issues/784); [All in Bits](https://allinbits.com/blog/nwv-to-prop-848-atom-must-not-be-money/)
- The ICF redesigned its delegation programme around on-chain criteria with quarterly adjustment, and 139 validators met the abstain threshold. Source is a vendor account — [Range](https://range.org/blog/range-intelligence-powers-the-redesign-of-cosmos-hub-incentive-mechanisms); [ICF Ecosystem Growth Delegations](https://forum.cosmos.network/t/icf-ecosystem-growth-delegations-applications-now-open/16949)

**Hyperliquid**
- A validator needs 10K HYPE of self-delegation, locked for one year. Below that it goes undelegate-only. The active set is the top N by stake (21 in the docs; 24→27 in 2026 news) — [Hyperliquid docs: Staking](https://hyperliquid.gitbook.io/hyperliquid-docs/hypercore/staking); [Phemex](https://phemex.com/news/article/hyperliquid-to-expand-active-validator-set-to-27-83075)
- The Hyper Foundation Delegation Program required 10K HYPE in one address plus running at least two non-validator nodes. The page is about 1.5 years old — [Hyperliquid wiki](https://hyperliquid-co.gitbook.io/wiki/architecture/hyperbft/validator)

**Restaking operators (EigenLayer / Symbiotic)**
- EigenLayer reward claims fell from $63.3M (Q4 2024) to $1.05M (Q3 2026). 99.6% of the $209M paid since 2024 was newly issued EIGEN. In early October 2026, 24 operators at 9 services had allocated stake. Slashing has been possible since 17 April 2025, and only on allocated stake — [Coinpaprika](https://coinpaprika.com/education/eigenlayer-restaking-how-ethereum-restaking-unlocks-extra-eth-yield); [Coin Bureau](https://coinbureau.com/review/eigenlayer-review) (secondary)
- Symbiotic's size is disputed (about $272M base-layer TVL vs about $4.8B). It has no token, only a points programme — [Protofire](https://protofire.io/guides/restaking-protocols/); [Crawlux](https://www.crawlux.com/alternatives/eigenlayer/)

### Inferences
- Solana: a new operator outside SFDP with about $15–60K has negligible stake, about 100–400 SOL at current prices, which is an assumption. Under the old vote-fee model that loses about $60K a year. Even if Alpenglow cuts break-even to about 450 SOL, net income would be close to zero. Commission on $75K of stake at about 7% APY and 5–10% commission is a few hundred dollars a year, against a server costing several thousand. A 100-seat SFDP with a 12-month limit is a contest a newcomer is unlikely to win.
- Aptos (1M APT) and Cosmos Hub (50K+ ATOM) entry costs far exceed $60K, unless delegations are won, and those depend on reputation and marketing.
- Hyperliquid's 10K HYPE self-stake is likely beyond $60K at 2026 prices (an assumption: not checked) and only buys a candidacy, not a seat. The repo's #276 hedged HYPE staking, as a delegator, is the comparable passive route and was only a narrow pass.
- Restaking-operator income is close to nil now that incentives have ended.
- Overall: being a delegator (staking) earns the protocol yield minus commission, which is not a structural edge. Being an operator only pays at scale, through delegated stake won by reputation and marketing. That falls outside the repo's structural-edge criteria.

### Gaps
- Not found: current official SFDP text on KYC, jurisdiction, commission caps and vote-cost coverage (solana.org fetch blocked). Older SFDP terms (KYC required, US-sanctioned countries excluded) are known from memory only and are unverified here.
- Not found: KYC or jurisdiction rules for the ICF and Hyper Foundation delegation programmes.
- Not verified: Alpenglow's activation date and its actual vote-cost change.
- Free data for measuring: validators.app, Stakewiz and Solana Compass (Solana commission, stake and skip rate); Mintscan (Cosmos); Hyperliquid's public info API (validators); the Dune `solana_utils` and `cosmos` spells. None was queried here.

## 7. Malaysia accessibility, legality and tax

### Takeaway
Validator and searcher income in Malaysia has no specific rules that could be found. Staking through platforms is
described as limited to SC-approved exchanges, crypto income from frequent trading is taxable, and Malaysia's tax board
actively enforces on undeclared crypto income. The specific legal status of on-chain searcher and validator income is
not found.

### Cited Findings
- Crypto trading, including staking, is legal but limited to SC-approved Digital Asset Exchanges. Personal capital gains are generally untaxed, but frequent trading and crypto-based income are subject to income tax — [e27 (secondary)](https://e27.co/a-mid-year-look-at-malaysias-evolving-digital-asset-laws-20250618/)
- Malaysia's Inland Revenue Board launched "Ops Token" in June 2024 to target undeclared crypto income — search summary of [AlphaMaven](https://alpha-maven.com/news/crypto/crypto-regulations-in-malaysia-2026-tradingview)
- The SC's revised Guidelines on Recognized Markets for exchanges took effect on 20 May 2026 — [SC Malaysia](https://www.sc.com.my/resources/media/media-release/sc-issues-revised-guidelines-on-recognized-markets-for-digital-asset-exchange); SC overview: [sc.com.my/digital-assets](https://www.sc.com.my/digital-assets)

### Inferences
- Running bots on-chain from a self-custody wallet does not obviously need an SC licence, because it serves no clients. Bot profits would likely count as business income for tax. This is an inference; a Malaysian tax adviser should confirm it.
- Third-party facts: Timeboost/PGA, MEV-Share and validator programmes are permissionless at protocol level. Foundation programmes (SFDP, ICF) may require KYC; their current terms were not checked.

### Gaps
- Not found: whether SFDP, ICF or the Hyper Foundation exclude Malaysian residents.
- Not found: any Malaysian ruling on validator or MEV income.

## Summary for the report writer: what still pays a small entrant ($15–60K, programming skill)

| Area | Pays a small entrant? | Barrier that limits crowding | Best evidence | Realistic annual range |
|---|---|---|---|---|
| Atomic arbitrage / backruns on Base, Arbitrum, OP, Solana | No evidence it does | Latency, colocation, fee-bidding scale; thousands of bots; most attempts fail | 3,032 Base searchers; 37% of Base txs are speculative; Solana averages $1.58/arb with 50–70% tips; 32 Timeboost winners | ~$0 or negative (inference; no median data) |
| Arbitrum PGA (after Timeboost) | Unlikely | Open priority-fee race, same incumbents | Timeboost revenue $2.22M → $184K per quarter; vote passed June 2026 | not found |
| CEX-DEX arbitrage | No | Builder integration, inventory, fee tiers | 19 searchers, top 3 ≈ 75% (AFT 2025) | ~$0 |
| MEV-Share / MEV Blocker backrun | Unproven | Users get ~90%; competitive bidding | No 2026 searcher data | not found |
| JIT liquidity | No (and at the ethics edge) | Capital ~269× swap; one bot took 92% | ePrint 2023/973 | ~$0 |
| Lending liquidations, small venues (repo #100) | **Yes, per repo test** | Venue count, monitoring | Repo pre-registered PASS at 7 venues | see `docs/PREREG_LIQUIDATIONS_20261120.md` |
| Solana validator | No, without delegation | Stake, SFDP cap of 100, vote cost (Alpenglow may ease) | SFDP Nov 2026 rules; break-even 40K–256K SOL (old model) | negative to ~breakeven |
| Aptos / Cosmos / Hyperliquid validator | No | 1M APT / 50K+ ATOM / 10K HYPE plus a seat contest | official docs and guides | not reachable at $60K |
| Restaking operator | No | Rewards collapsed; 24 active operators | Rewards $63.3M → $1.05M per quarter | ~$0 |

Evidence class key: official = aptos.dev, Hyperliquid docs, Arbitrum docs, SC Malaysia, solana.org (via search summary);
academic preprints = the arXiv/AFT/ePrint items; third-party = aggregators and vendor blogs; anecdotal = none used.
