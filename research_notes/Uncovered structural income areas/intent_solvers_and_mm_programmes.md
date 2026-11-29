# Intent-solver, RFQ-maker and exchange market-maker programmes open to a small technical entrant (late 2026)

Scope note: UniswapX, CoW Protocol and Across relaying are excluded (covered elsewhere). Researched 2026-11-29.
Method caveat: this session's network blocked direct page fetches from every documentation host tried (business.1inch.com,
hyperliquid.gitbook.io, docs.relay.link, docs.extended.exchange, docs.lighter.xyz). The findings below come from web-search
result extracts of those official pages plus third-party articles, not full-page reads. Numbers should be re-checked on the live
pages before any decision. Repo-internal measurements (already run in this repo) are cited by file path.

Repo context the report writer needs:
- Jx's rule (2026-11-25, clarified 2026-11-26): no new approval-gated opportunities. Anything that needs a protocol's or firm's
  onboarding approval (whitelists, application forms, KYB/due diligence, "contact us on Telegram") is out of scope for new ideas.
  Permissionless roles and own-capital strategies stay in scope. — `docs/NOTES_NONPROP.md` (sections dated 2026-11-25 and 2026-11-26)
- deBridge DLN takers were already measured as #417 (see Q1/Q2 below). 1inch Fusion (#372), deBridge (#373) and Drift keepers (#374)
  were desk-dismissed on 2026-11-24. — `docs/NICHE_SWEEP_20261124.md`, `docs/jx_runs/solvers_20261125.txt`

## Entry requirements: permissionless vs whitelisting/approval, KYC, staking/bonding, volume tiers

### Takeaway
Almost every intent/RFQ programme on the list is gated by an application, due-diligence step or curated set (1inch exclusive flow,
Bebop, Hashflow, Jupiter Z, Mayan Swift, Velora, likely 0x and Relay). The only clearly self-serve roles found are deBridge DLN taking,
Jupiter limit-order keeping, Drift fill/JIT keeping, LI.FI/Open-Intents-style solving (claimed), and the exchange maker programmes
that enrol automatically on a share-of-volume threshold (Hyperliquid rebates, Extended, Paradex XP, dYdX rewards, Drift MM rewards).
Those self-serve exchange programmes all pay only above a share-of-total-maker-volume threshold, which is the practical barrier.

### Cited Findings
**Intent / RFQ roles**
- 1inch: historically only 10 resolvers could be whitelisted, chosen as the top 10 by Unicorn Power (UP) from staked 1INCH; a 2-year
  lock gives 0.3162 UP per 1INCH, an expired lock 0.1 UP. Older docs say a resolver needed ≥5% of total UP (launch blog said 10%). —
  [1inch docs (archived)](https://1inch-docs.vercel.app/docs/fusion-swap/becoming-a-resolver/how-to-become-resolver);
  [1inch blog](https://blog.1inch.com/fusion-mode-swap-resolving/); [1inch business docs](https://business.1inch.com/portal/documentation/resolvers/introduction)
- 1inch governance proposal 1IP-89 (vote 16–21 Oct 2025) passed with 100% Yes. It removes the 5% UP staking requirement for Fusion
  exclusive orders; instead a resolver gets access "after completing due diligence and receiving a Resolver NFT". Current resolver docs say
  whitelisting, farming and UP-based eligibility "are currently disabled for Fusion and Limit Orders as per 1IP-89". Off-chain auction access
  goes through an Exclusive Resolver API with a 90% SLA (executed exclusive orders / total exclusive orders). Resolvers also deposit 1INCH
  into a FeeBank to cover resolving fees and sign Terms of Use (versions dated 2025-11-24, 2026-07-27, 2026-08-14 exist). —
  [Goverland 1IP-89](https://gl.app/dao/1inch.eth/proposals/0x67998a68bb09a7db6d0e8dcf3412086000f90213a22ee884c4c72996d341df07);
  [DefiLlama governance](https://defillama.com/governance/1inch-network);
  [1inch exclusive resolver terms](https://business.1inch.com/portal/assets/docs-v2/resolvers/exclusive-resolver-terms.md);
  [1inch resolver ToU 2026-08-14](https://business.1inch.com/portal/assets/legal-docs/resolvers/terms-of_use_resolvers_20260814.pdf)
- 1inch: whether the due diligence is KYC/KYB was not visible in the extracts (ToU PDFs not readable from this session). — (gap; see below)
- Bebop: makers submit a "Market Maker Application", then discuss API integration and sign a legal agreement; Bebop takes maker daily
  volumes into account. The docs say Bebop "is not onboarding new gasless makers at the moment". bopAMM is closed/private beta. —
  [Bebop docs: market makers](https://docs.bebop.xyz/use-cases/market-makers); [Bebop blog: bopAMM](https://bebop.xyz/blog/bopamm)
- Hashflow: makers connect via a Market Maker API v3 (publish levels, sign RFQ quotes); an aggregator-support flag is tied to signed legal
  agreements; listed makers are large firms (Wintermute, GSR, LedgerPrime, Kronos). An auto-generated catalogue page calls onboarding
  "self-serve" (low confidence). — [LogRocket tutorial](https://blog.logrocket.com/how-to-market-make-transact-hashflow);
  [Binance Research](https://www.binance.com/en/research/projects/hashflow); [apis.io entry](https://apis.io/providers/hashflow/)
- Velora (ex-ParaSwap) Delta: execution is an auction among "agents" (solvers and market makers); the market-maker page asks applicants to
  share chains, pairs, expected liquidity and endpoints and to pass its RFQ test harness before onboarding. — [Velora docs: market makers](https://docs.velora.xyz/docs/resources/market-makers);
  [crypto.news on rebrand/Delta v2.5](https://crypto.news/paraswap-rebrands-to-velora-unveils-delta-v2-5-for-smoother-trading-experience/)
- Jupiter Z (RFQ): v1 webhook makers must answer quotes within 250 ms, fill 95% of quotes per hour or be turned off, pass the toolkit's
  acceptance tests, then register via Telegram/Discord and go through a pre-production "Edge" stage; v2 (gRPC streaming) has "no
  self-serve onboarding yet" and Jupiter issues an API key and maker ID. — [JupiterZ docs](https://jupiterz.jup.ag/docs/intro);
  [JupiterZ FAQ](https://jupiterz.jup.ag/docs/faq); [Jupiter RFQ v2 streaming](https://developers.jup.ag/docs/swap/routing/rfq/v2/streaming)
- Jupiter limit orders (Trigger / Limit Order v2): Jupiter runs "multiple keeper bots", and its upgrade post says its taker code lets outside
  keepers find on-chain orders and enables "a broader group of keepers" to execute. Jupiter Perps keepers are Jupiter-only: "We do not allow
  community members to run their own keepers at the moment." — [Jupiter limit-order upgrade blog](https://station.jup.ag/blog/jup-limit-order-upgrade);
  [Jupiter perps keeper page](https://jupiter-space-station-2jr76db9u.preview.jup.ag/guides/perps/keeper)
- deBridge DLN: taker role is permissionless with open-source taker software (repo's own desk check and pre-registration). —
  `docs/PREREG_SOLVERS_20261125.md`, `docs/NICHE_SWEEP_20261124.md`
- Mayan Swift: to become a solver ("driver") open a Discord support ticket; "applications are evaluated on a case-by-case basis"; Wormhole
  describes Swift auctions as among "a curated set of solvers". — [Mayan docs (llms-full)](https://docs.mayan.finance/llms-full.txt);
  [Wormhole settlement docs](https://docs.wormhole.com/products/settlement/concepts/architecture/)
- Relay: solvers fill with own capital and are reimbursed from escrow; Relay "does not attempt to be a solver marketplace, or offer any sort
  of orderflow auction"; an Oracle contract checks an "authorized signer". How authorisation is granted was not found. —
  [Relay docs: for solvers](https://docs.relay.link/references/protocol/guides/for-solvers); [Relay solver page](https://docs.relay.link/how-it-works/the-relay-solver)
- LI.FI Intents: built on the Open Intents Framework, which "aims to make interoperability permissionless"; LI.FI's in-house solver is a
  first responder/fallback that "steps back and lets other solvers compete" once routes gain traction; Everclear is the default rebalancing
  layer for LI.FI's in-house and external solvers. — [LI.FI intents docs](https://docs.li.fi/lifi-intents/for-solvers/intro);
  [LI.FI Solver](https://docs.li.fi/li.fi-products/li.fi-solver); [Everclear x LI.FI](https://everclear.org/blog/everclear-x-lifi)
- Eco (comparable intent network): "Solvers are permissionless", registration through an API. — [Eco docs: solvers](https://docs.eco.com/concepts/solvers.md)
- Squid Coral intents publishes a "become a solver" guide (access model not read). — [Squid docs](https://docs.squidrouter.com/api-and-sdk-integration/coral-intent-swaps/become-a-solver)

**Exchange / venue maker programmes**
- Hyperliquid: maker rebates depend on share of 14-day weighted maker volume: >0.5% → −0.001%, >1.5% → −0.002%, >3.0% → −0.003%
  (third-party extracts of the official fee page; paid continuously). Base perps fees 0.045% taker / 0.015% maker, falling with 14-day volume;
  14d weighted volume = perps + 2× spot. Sources disagree on which volume tier gives 0% maker (tier 4 vs tier 5 at $2B+). One source states
  the base maker fee as −0.01% (contradicts the others). — [Hyperliquid docs: fees](https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees);
  [Dwellir](https://www.dwellir.com/blog/hyperliquid-fees-explained); [Datawallet](https://www.datawallet.com/crypto/hyperliquid-fees-explained);
  contradicted by [KuCoin flash](https://www.kucoin.com/news/flash/hyperliquid-dominates-defi-trading-captures-618k-in-fees)
- Hyperliquid vaults: HLP is protocol-run (0% performance fee, 4-day lockup); anyone can launch a user vault (leader typically takes 10% of
  profits, must hold ≥5% of the vault, default 1-day lockup). — [eco.com vault guide](https://eco.com/support/en/articles/15197987-hyperliquid-vault-strategies-2026-hlp-and-user-vaults-explained);
  [DEXTools HLP guide](https://www.dextools.io/news/what-is-hyperliquid-hlp-vault-strategy-guide-2026)
- Derive (ex-Lyra) Institutional Trading Rewards: "open to any firm or individual completing the application and meeting program
  requirements"; wash trading disqualifies. — [Derive docs](https://docs.derive.xyz/docs/institutional-trading-rewards-program)
- Aevo: no current maker rebate/MM programme terms found. — (gap)
- Extended: Makers Program "open to everyone", "no side deals", no screening or integration; automatic enrolment for users meeting a
  Quality Score; reward eligibility needs >0.5% of total maker volume in that market for the epoch; rewards claimable as points or USDC
  (choosing USDC burns the points). — [Extended blog](https://extended.exchange/blog/makers-program);
  [Extended docs: makers](https://docs.extended.exchange/extended-resources/rewards/makers)
- Paradex: Season 3 XP, 4,000,000 XP/week; 225,000 XP/week via a "Quote Quality" score (closeness to mid, two-sided; the weaker side
  weighted 70%), shared pro rata. Points only, not cash. — [Paradex XP](https://docs.paradex.trade/xp-referrals/xp);
  [Paradex Quote Quality](https://docs.paradex.trade/xp-referrals/quote-quality)
- Lighter: market-making gets 20% of a points allocation (50,000 of 250,000); only Premium accounts earn MM points; a separate Liquidity
  Partner Program pays rewards for tight/deep quotes with weekly published tiers and pool (pool size not visible). —
  [Lighter docs: MM points](https://docs.lighter.xyz/points-program/market-makers); [Lighter Liquidity Partner Program](https://docs.lighter.xyz/liquidity-partner-program)
- Ethereal: no MM programme information found. — (gap)
- dYdX: maker rewards require >0.25% of total maker volume over a season/epoch; one epoch report said 55 makers (10 new) met it. MegaVault
  is run by an elected operator (Greave, elected 2024-11-21, mandate renewed June 2025 for six months); users cannot interact with
  sub-vaults directly. — [dYdX Foundation](https://www.dydx.foundation/blog/epoch-26-review); [Chaos Labs](https://chaoslabs.xyz/posts/dydx-re-launch-rewards-explainers);
  [dYdX docs: MegaVault](https://docs.dydx.xyz/concepts/trading/megavault); [dYdX Foundation: operator renewal](https://www.dydx.foundation/blog/deepening-dydx-liquidity-dydx-grants-renews-megavault-operator)
- Drift: maker rebate only on maker orders filled against taker orders (JIT auction), not against the AMM; open-source reference MM bots;
  filler (keeper) reward up to 10% of the effective taker fee; MM rewards programme pays a DRIFT pool by market and maker volume (JIT volume
  scored 10×). — [Drift docs: trading fees](https://docs.drift.trade/trading/trading-fees); [Drift docs: MM rewards](https://docs.drift.trade/market-makers/rewards-program);
  [Drift keepers](https://drift-labs.github.io/documentation-v2/docs/About%20Drift%20v2/lVe4-keepers-and-decentralised-orderbook);
  [Drift update: MM rewards](https://www.drift.trade/updates/introducing-drift-market-maker-rewards)
- Nado (Vertex successor on Ink): tiered fees from 3.5 bps taker / 1 bp maker to 1.5 bps taker and −0.8 bps maker rebate at ≥$5B 30-day
  volume; Season 2 points plus a weekly $100K USDT0 pool split by maker/taker volume and OI; NLP vault for deposits. Third-party sources. —
  [blocmates](https://blocmates.com/articles/nado-the-smarter-way-to-trade-spot-margin-perps); [KuCoin blog](https://www.kucoin.com/blog/nado-dex-project-introduction-potential-analysis);
  [The Block (Vertex→Ink)](https://www.theblock.co/post/361570/vertex-to-sunset-vrtx-token-move-perp-dex-onto-kraken-backed-ink-layer-2)

### Inferences
- After 1IP-89, 1inch no longer needs a large 1INCH stake for exclusive flow, but it replaced the stake with due diligence + a Resolver NFT,
  i.e. an approval. Under Jx's rule it stays excluded; the repo's 2024-11-24 desk note ("max 10 whitelisted by staked 1INCH") is outdated.
- Programmes requiring an application or curated admission (1inch exclusive flow, Bebop, Hashflow, Velora, Jupiter Z, Mayan, Derive
  institutional, likely 0x RFQ and Relay) are out of scope for Jx regardless of economics.
- In the automatic exchange programmes the real barrier is a share threshold (Hyperliquid 0.5% of all maker volume; Extended 0.5% per
  market; dYdX 0.25%). With $15–60K of capital, hitting 0.5% of Hyperliquid's maker flow is not plausible; thin markets on smaller venues
  (Extended, Paradex, Lighter, Nado) are where a small maker could clear the threshold.

### Gaps
- 0x RFQ maker requirements, Kyber limit-order taker rules, Socket/Bungee (auto) transmitter onboarding, Everclear solver onboarding: not found.
- Whether 1inch's post-1IP-89 due diligence is full KYC/KYB: not visible (ToU PDFs unreadable here).
- Relay solver authorisation process: not found. Aevo and Ethereal MM programmes: not found.
- Exact current Hyperliquid fee table: official page could not be fetched; figures are from secondary extracts that partly conflict.

## Economics: what is paid, per-participant revenue, number of solvers/makers and concentration

### Takeaway
Pools are real but concentrated. The one programme on this list the repo actually measured (deBridge DLN) has a ~$9.2M/yr margin pool
at ~24 bps, but 15 takers in total and the top 3 took 100% of positive margin, with no newcomer in 2024–25 cohorts. Exchange MM rewards
are sized in the hundreds of thousands per month (Derive $500K USDC/28 days; Nado $100K/week) but split pro rata by score among
professional firms. No source gave per-participant revenue for a small solver or maker on any listed programme.

### Cited Findings
- deBridge DLN (repo measurement #417, sampled order blocks 2026-03-12..2026-11-26): volume-weighted taker margin 23.57 bps; estimated
  margin pool $9,248,805/yr; 15 takers seen; top-3 share of positive margin 100%; cohort A (first seen 2024) and cohort B (2025): no
  newcomers; the one 2026 newcomer seen had 1 sampled order (ann. net −$3,000 after the $3K cost assumption). 28,144 of 66,000 sampled
  orders were unpriced/excluded. — `docs/jx_runs/solvers_20261125.txt`, `docs/PREREG_SOLVERS_20261125.md`
- UniswapX open fillers on Base (#418, for comparison of a permissionless race): newcomer median annualised net $798 (cohort A, 7 newcomers)
  and −$5,043 (cohort B, 6) → KILL. — `docs/jx_runs/solvers_20261125.txt`
- 1inch: Q2-2025 report named Rizzolver and Flowmatic as leading Fusion resolvers, "though competition grew as smaller entities expanded";
  co-founder after the Feb-2026 TrustedVolumes resolver exploit (~$6.7M): "we are one of many". Fusion volume fell 26.5% vs aggregator
  −60.3% (CCN, June 2026); 1inch total swap volume ~$814B cumulative by mid-2026, $214B in 2025. No resolver-share data found. —
  [crypto-economy Q2 2025](https://crypto-economy.com/1inchs-q2-2025-report-reveals-strong-performance-and-strategic-updates/);
  [Cointelegraph exploit](https://cointelegraph.com/news/1inch-fusion-resolver-trusted-volumes-floats-bounty-after-67m-exploit);
  [CCN](https://www.ccn.com/education/crypto/1inch-cross-chain-dex-aggregator-altcoin-traders-explained/);
  [CryptoBriefing](https://cryptobriefing.com/1inch-800b-trades-defi-profitability/)
- Derive: 1M DRV pool split pro rata by Market Making Score (500K options / 500K perps) plus $500,000 USDC rebate pool per 28-day epoch
  ($250K options / $250K perps); options fees 1 bp maker / 3 bps taker. Legacy pages show older smaller pools (60K OP/epoch;
  200K DRV for options RFQ) — older data. — [Derive docs](https://docs.derive.xyz/docs/institutional-trading-rewards-program);
  [Derive MM fees](https://www.derive.xyz/mm-fees); [Derive help (older)](https://help.derive.xyz/en/articles/10514021-institutional-trading-rewards-program)
- Hyperliquid: the best rebate (−0.3 bps at >3% maker share) is tiny next to taker fees; Jump Trading's Hyperliquid fills are reportedly
  only 11–35% maker. No maker-share concentration data found. — [KuCoin flash on Jump](https://www.kucoin.com/news/flash/jump-trading-s-hyperliquid-volume-nears-150-billion)
- HLP: ~22% net APR over 12 months to Q2 2026 (one guide); another gives 15–30% historic quarterly APR with 5–12% drawdowns, a recent month
  ~7% APR, TVL from $604M (Sep 2025) to ~$184M (Aug 2026) and falling fee income in 2026. Third-party, affiliate-disclosing sources. —
  [eco.com](https://eco.com/support/en/articles/15197987-hyperliquid-vault-strategies-2026-hlp-and-user-vaults-explained);
  [Datawallet HLP](https://www.datawallet.com/de/crypto/hyperliquid-hlp-explained); [DEXTools](https://www.dextools.io/news/what-is-hyperliquid-hlp-vault-strategy-guide-2026)
- dYdX: 55 makers (10 new) met the 0.25% maker-volume threshold in one epoch (epoch 26/27; date ~2024, older data). —
  [dYdX Foundation](https://www.dydx.foundation/blog/epoch-26-review)
- Drift: flat 2 bps maker rebate on JIT/taker fills (docs; tier table not visible); repo radar earlier recorded "Drift 0.25 bps" maker rebate
  as out of reach for small accounts — the two figures conflict and the source of the 0.25 bps is the repo radar, not re-verified. —
  [Drift fees](https://docs.drift.trade/trading/trading-fees); `docs/NOTES_NONPROP.md` (2026-11-24 radar review #1)
- Drift keeper (filler) reward: up to 10% of effective taker fee; repo desk check: "lesser of 10% of fee and a time-based amount (cents),
  speed race" → dismissed. — [Drift keepers](https://drift-labs.github.io/documentation-v2/docs/About%20Drift%20v2/lVe4-keepers-and-decentralised-orderbook);
  `docs/NICHE_SWEEP_20261124.md`
- Nado: weekly $100K USDT0 cash pool + points (third-party). — [blocmates](https://blocmates.com/articles/nado-the-smarter-way-to-trade-spot-margin-perps)
- Paradex: 225K XP/week for quote quality — points with no fixed cash value; DIME TGE/airdrop announced after Season 2. —
  [Paradex Quote Quality](https://docs.paradex.trade/xp-referrals/quote-quality); [CryptoSlate](https://cryptoslate.com/?p=517715)
- Repo: earlier "thin-venue market making (#322)" was tested and failed. — `docs/NOTES_NONPROP.md` (2026-11-24 radar coverage)

### Inferences
- Margin pools look attractive in aggregate (deBridge ~$9M/yr; Derive ~$6.5M/yr USDC + DRV), but measured or stated concentration means a
  newcomer competes for a pro-rata slice against professional MMs who also hedge more cheaply; the deBridge measurement shows the pool did
  not admit newcomers in practice.
- Points-based programmes (Paradex, Lighter, Extended points, Nado points) are airdrop bets; their value is speculative and should not be
  counted as income. Extended's USDC option and Nado's cash pool are the only cash maker rewards found on the "open" exchanges.

### Gaps
- Number of active solvers and top-3 share for 1inch, Bebop, Hashflow, Velora, Jupiter Z, Mayan, Relay, LI.FI, Everclear, 0x, Kyber: not found.
- Per-participant revenue for any small solver or maker on these programmes: not found.
- Current Extended/Lighter reward pool sizes: not readable.

## Free public data to measure it

### Takeaway
On-chain settlement events (1inch Fusion settlement, DLN fulfil events, Jupiter limit-order program, Drift fills, Hyperliquid fills/vaults)
are free; the repo already has a working pipeline for deBridge's order API and UniswapX fills. No published resolver-share Dune dashboard
was found for 1inch.

### Cited Findings
- deBridge public order API (`dln-api.debridge.finance` / `stats-api.dln.trade`, `POST /api/Orders/filteredList`) with taker address and
  USD amounts — used by the repo (data job `udln`). — `docs/PREREG_SOLVERS_20261125.md`
- 1inch: no Dune dashboard of resolver share found; Dune-sourced protocol-level totals exist; a resolver breakdown would need a custom query on
  Fusion settlement events. — [Dune Digest 015](https://community.dune.com/blog/dune-digest-015);
  [CryptoBriefing (Dune figures)](https://cryptobriefing.com/1inch-800b-trades-defi-profitability/)
- Jupiter limit orders are on-chain and keepers can enumerate them (so fills by keeper are observable on Solana). —
  [Jupiter limit-order upgrade](https://station.jup.ag/blog/jup-limit-order-upgrade)
- Lighter publishes weekly asset tiers, reward weights and pool totals in a spreadsheet (Mondays 17:00 UTC). —
  [Lighter Liquidity Partner Program](https://docs.lighter.xyz/liquidity-partner-program)
- Nado TVL/volume on DefiLlama. — [DefiLlama Nado perps](https://defillama.com/protocol/nado-perps)
- Repo already holds Hyperliquid candles/funding data (non-prop workstream). — `/home/user/LONG-CONVEXITY/CLAUDE.md`

### Inferences
- A cheap Stage-1 measurement of 1inch resolver concentration is feasible from on-chain Fusion settlement logs (resolver = tx sender /
  taker), mirroring the #417 newcomer-cohort design; but since entry needs approval, it is low priority under Jx's rule.
- Jupiter limit-order keeping (permissionless) could be measured from Solana program logs (fills by keeper address, cohort newcomers);
  no published dataset was found.

### Gaps
- No free source found for Bebop/Hashflow/Velora per-maker fill shares (RFQ fills settle on-chain, so logs exist, but no dashboard found).

## Malaysia accessibility and legality

### Takeaway
Malaysia's Securities Commission permits only a handful of registered digital-asset exchanges, has forced Bybit out (Dec 2024), and on
2026-11-16 issued an investor alert on Hyperliquid. Using unregistered foreign venues is not protected by Malaysian law; the MM programmes on
offshore venues (Hyperliquid, Bybit, OKX-type CEXs) carry regulatory risk for a Malaysian resident. DeFi intent roles are not specifically
addressed by any source found.

### Cited Findings
- SC ordered Bybit to cease operating an unregistered DAX in Malaysia (Dec 2024); Bybit complied. — [SC media release](https://www.sc.com.my/resources/media/media-release/sc-takes-enforcement-action-against-bybit-for-illegally-operating-dax-in-malaysia);
  [The Block](https://www.theblock.co/post/332552/malaysia-orders-bybit-to-halt-local-operations-over-registration-failure)
- IOSCO I-SCAN lists a Malaysia SC alert on Hyperliquid, published 2026-11-16. Whether it is a blocking order is not stated. —
  [IOSCO I-SCAN Hyperliquid](https://www.iosco.org/i-scan/?id=58098)
- Registered DAX operators named in coverage: HATA Digital, Luno Malaysia, MX Global, SINEGY DAX, Tokenize Technology, Torum International;
  SC: investors with unregistered entities "are not protected under the Malaysian securities laws". — [crypto.news](https://crypto.news/malaysias-sc-cracksdown-bybit-for-illegal-operations/);
  [Finance Magnates](https://www.financemagnates.com/cryptocurrency/bybit-shuts-down-in-malaysia-amid-regulators-order/)
- Bybit-style CEX MM programmes exist (e.g. Bybit options MM2 maker rebate −0.005%) but Bybit is barred in Malaysia. —
  [Bybit MM incentive programme](https://www.bybit.com/en/help-center/article/Introduction-to-the-Market-Maker-Incentive-Program)
- Repo standing rule: no geoblock circumvention. — `/home/user/LONG-CONVEXITY/CLAUDE.md`

### Inferences
- The Hyperliquid SC alert (13 days before this note) is new and material: any Hyperliquid maker/vault plan for Jx should first check
  whether Hyperliquid geoblocks Malaysia as a result. Other offshore perp DEXs (Lighter, Extended, Paradex, Nado, Drift) could receive similar
  alerts; their own terms' restricted-country lists were not readable here.
- Permissioned programmes with KYB/legal agreements (Bebop, Hashflow, Derive institutional, 1inch due diligence) would also screen
  jurisdiction; Malaysia acceptance was not found for any.

### Gaps
- OKX, Gate, MEXC, KuCoin and other CEX status for Malaysian residents in 2026: not found.
- Restricted-country lists of Lighter, Extended, Paradex, Nado, Drift, Derive, Aevo: not readable.
- Malaysian legal treatment of running a DeFi solver/keeper bot: not found.

## Realistic annual profit range for a small entrant (USD 15–60K, coding skills)

### Takeaway
No official or third-party source reports earnings for small participants in any listed programme; the only measured evidence (repo #417
deBridge, #418 UniswapX Base) shows newcomers earning roughly zero or negative. For the self-serve options a realistic expectation is
$0 to a few thousand USD per year, with loss risk; approval-gated RFQ/solver roles may pay more (repo #371: two approved UniswapX newcomers
grossed ~$52–85K/yr) but are excluded by Jx's rule.

### Cited Findings
- Official: no programme publishes per-participant earnings. — (gap across all official docs searched)
- Repo-measured (own evidence): deBridge DLN — no 2024/2025 newcomers, top-3 = 100% of positive margin; UniswapX Base open fillers —
  newcomer medians $798 and −$5,043/yr → KILL. — `docs/jx_runs/solvers_20261125.txt`
- Repo-measured, approval-gated comparator: UniswapX Arbitrum, Aug–Oct 2026, two August newcomers kept ≈ $85K and $52K/yr gross (gross ≠ net). —
  `docs/NOTES_NONPROP.md` (2026-11-24 #371 section)
- Repo radar: perp maker rebates "out of reach for small accounts". — `docs/NOTES_NONPROP.md` (radar review #1, 2026-11-24)
- Third-party: HLP ~7–22% APR (passive deposit, not a maker role), with drawdowns and falling 2026 fee income. —
  [eco.com](https://eco.com/support/en/articles/15197987-hyperliquid-vault-strategies-2026-hlp-and-user-vaults-explained);
  [Datawallet](https://www.datawallet.com/de/crypto/hyperliquid-hlp-explained)
- Anecdotal: none found.

### Inferences (assumptions, not sourced figures)
- Hyperliquid maker rebate: unreachable at small size (0.5% of total maker flow is far beyond $15–60K of capital); a small maker pays 1.5 bps,
  so it must win on spread alone — this is plain market making, i.e. the already-failed #322 family.
- Extended / Nado / Lighter / Paradex thin-market making: cash rewards (Extended USDC option, Nado $100K/week split) might cover fees on a few
  thin markets; given #322's failure and adverse selection, a plausible range is −$5K to +$10K/yr, mostly from points of unknown value.
- Jupiter limit-order keeping and Drift filling: permissionless, but rewards are cents per fill in a speed race (repo #374): ~$0–3K/yr.
- deBridge DLN taking: measured as closed to newcomers (#417); ~$0 or negative after the $3K/yr cost assumption.
- HLP/vault deposit (passive): 7–22% APR on $15–60K ≈ $1–13K/yr before drawdowns, but it is a short-volatility deposit, not a structural
  role, and Hyperliquid now carries a Malaysia SC alert.
- Bottom line for the report writer: none of the listed programmes is a realistic Topstep-comparable (~$3.7K/yr benchmark is per account;
  repo targets ≥ $10K/yr on $15K) permissionless income for Jx; the ones that might pay are approval-gated.

### Gaps
- Any third-party or anecdotal earnings report for a small 1inch resolver, Bebop/Hashflow maker, Jupiter Z maker, Mayan/Relay solver, or
  small MM on Extended/Lighter/Paradex/Nado/Derive: not found.
- Network limits blocked full-page reads of official docs; a re-run with those hosts allowed could fill pool sizes and restricted-country lists.
