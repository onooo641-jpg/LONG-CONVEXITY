# Skill-based security economics and on-chain insurance/underwriting as income for a programmer (as of late November 2026)

Research note, 2026-11-29. Method: web search only. Most direct page fetches were blocked by the sandbox network (guardian.security,
altstreet.investments and forum.nexusmutual.io all failed DNS); github.com worked. Many figures below therefore come from search-engine
summaries of pages I could not open myself, and are marked as such. Evidence labels: **[official]** = the platform's or protocol's own
docs, posts or API; **[third-party]** = press, analysts, aggregators; **[anecdotal]** = individual researcher blogs; **[unverified]** =
seen only in a search summary, page not opened.

Prior repo context: the repo already killed "AI-assisted audit contests" at Stage 0 as candidate #369 (`docs/CANDIDATES.md` row 369,
`docs/RADAR_REVIEW_20261124.md` §N4). The findings below agree with that verdict and extend it to bug bounties, insurance capital and
watchtower roles.

## Audit contests (Code4rena, Sherlock, Cantina, CodeHawks/Cyfrin, Hats Finance): participants, prize pools, earnings distribution, newcomer year 1, time per contest

### Takeaway
The audit-contest market of 2022–2025 has largely collapsed or shrunk by late 2026. Code4rena wound down in May 2026. Sherlock's classic
contests had 0 running and 0 scheduled on 9 Nov 2026 (it moved to an invite-only, KYC'd "Audit Engine"). Hats shut its hosted front end
at the end of 2025. Immunefi and CodeHawks had no live contests, and Cantina had one. Prize money per submission fell from about $451
(2024 H1) to $85 (2026 H1) as AI-generated submissions flooded in. Earnings are extremely skewed: in Code4rena's last full year (2025),
the reported median paid warden earned $148 and the 90th percentile $4,260 [third-party, unverified].

### Cited Findings
**Platform status (late 2026)**
- Code4rena announced on 13 May 2026 that it would wind down. It finished active contests and closed in late Q2 2026, and Immunefi took over
  its bug-bounty customers and researchers. Zellic had acquired Code4rena in 2024; Paradigm invested $6M in 2023. [third-party] — [The Block](https://www.theblock.co/post/401179); [Crypto Times](https://www.cryptotimes.io/2026/05/13/code4rena-announces-wind-down-after-securing-billions-in-defi/)
- Code4rena's own post on a February 2026 contest: 1,614 participating wardens, 952 submissions, 164,246 SLOC, $500,000 pool paid in full. This was one of its last large contests. [official] — [Code4rena on X](https://x.com/code4rena/status/2024574825491288136)
- Sherlock launched "Audit Engine" publicly around 18–19 Aug 2026. It is an AI-native review format that sits alongside Collaborative
  Audits, Contests and Blackthorn. [official] — [Sherlock: Why We Built Audit Engine](https://sherlock.xyz/post/why-we-built-sherlock-audit-engine); [Decrypt](https://decrypt.co/375876/sherlock-unveils-audit-engine-as-ai-security-race-accelerates?amp=1)
- Sherlock's docs URL paths now read "audit-contests-deprecated-replaced-by-audit-engine", while other Sherlock pages still describe contests as a product. The sources conflict. [official, conflicting] — [Sherlock docs](https://docs.sherlock.xyz/audits); [Sherlock docs llms-full.txt](https://docs.sherlock.xyz/llms-full.txt)
- A dated snapshot repository by one author (Munim, Inc.) records the following, mostly from platform APIs:
  - Sherlock classic contests: "0 running and 0 scheduled" (9 Nov 2026); 259 finished public contests with 86,058 issues in total (2022-08-29 to 2026-07-20).
  - Cantina: 145 competitions; 125 ended public competitions drew 58,193 findings; 1 live (Revert v4lend, $50,000).
  - Immunefi: 62 competitions, 0 live.
  - CodeHawks: 45 competitive audits and First Flights #1–#59, none live.
  - Certora: 15 contests, all ended.
  - Code4rena: 376 public findings repos.

  [third-party compiling official APIs] — [GitHub: munimtechnologies/audit-contest-ai-rules](https://github.com/munimtechnologies/audit-contest-ai-rules)
- Hats Finance announced on 1 Dec 2025 that it would shut its hosted UI and servers on 31 Dec 2025. The contracts remain on-chain under a DAO. [third-party] — [KuCoin News](https://www.kucoin.com/news/flash/hats-finance-to-cease-centralized-custody-operations-by-end-of-2025)

**Prize money per submission (crowding measure).** Same source: headline prize per submission, Sherlock and Cantina pooled, by half-year of contest start.

| Half-year | Prize per submission |
|---|---|
| 2024 H1 | $450.85 |
| 2024 H2 | $456.42 |
| 2025 H1 | $315.04 |
| 2025 H2 | $211.75 |
| 2026 H1 | $85.25 |

- The median contest fell from $260.25 to $41.54 per submission (2024 H1 to 2026 H1).
- HackenProof's actually paid amount per submission: $145.18 (2025 H1), $84.90 (2025 H2), $14.21 (2026 H1).
- Cantina v4lend: about $7.06 of pot per finding (50,000 / 7,079 findings).
- The author states these are ceilings, not actual payouts. Sherlock totals include lead and judge pay, and some pools pay in full only if a High is found.

  [third-party; the author discloses AI-assisted data collection; data and code published] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules); [dev.to article](https://dev.to/munimv2/audit-contests-451-of-prize-money-per-submission-in-2024-85-in-2026-516m)
- Same series: money on offer fell 78% while submissions rose 16% (2024 H1 to 2026 H1), and Immunefi's audit competitions fell from 20 (2024 H2) to 3 (2026 H1). [third-party] — [dev.to](https://dev.to/munimv2/audit-contests-451-of-prize-money-per-submission-in-2024-85-in-2026-516m)
- The repo's earlier desk check recorded that in one Cantina contest (Mar 2026), 8 of 59 paid researchers took 82.7% of a $50K pool, and 46 got $154 each. [third-party, as recorded in repo] — `docs/RADAR_REVIEW_20261124.md`

**Earnings distribution**
- Code4rena 2025, reportedly from its public API as read on 10 Nov 2026: 886 paid handles, median award $148, 90th percentile $4,260, top earner $84,646. All-time figures: median $341, top earner above $1.3M. [third-party, unverified: the Guardian page could not be fetched; figures come from a search summary] — [Guardian Security blog](https://guardian.security/blog/smart-contract-auditor/)
- Cantina example: in the SXT competition (2025, $100,000 pot), the top researcher earned $12,888.28 for 19 findings. [official leaderboard via search summary] — [Cantina leaderboard](https://cantina.xyz/competitions/3cc30b66-1cba-4044-968f-a0817cd7bf83/leaderboard)
- Cantina's platform pages show cumulative totals, but two undated snapshots differ: "$58.9M total paid out … 8,450 researchers" and "$49.8M … 9,954 researchers". [official, inconsistent snapshots] — [Cantina bounties](https://cantina.xyz/opportunities/bounties); [Cantina competitions](https://cantina.xyz/opportunities/competitions)
- Cantina Fellowship: a $250 bonus per public competition for finishing in the top 50% (eligible researchers only). Payouts are announced within 45 days of the contest's end. [official] — [Cantina docs: Fellowship](https://docs.cantina.xyz/researchers/participation/fellowship-program); [Cantina competition terms](https://cantina.xyz/terms/competitions)
- Guides commonly claim "$1,000–$20,000 per contest" for active auditors, but none shows its data. [third-party, low quality] — [CryptoJob](https://cryptojob.org/blog/audit-contest-earnings-2026)

**Newcomers and time required**
- Sherlock itself says auditing "is not an entry-level activity". Its example Watson started in July 2024 and won a first contest by January 2025. The 2025 Rookie of the Year (1AutumnLeaf777) reached #17 on the leaderboard. Both are survivor examples. [official, promotional] — [Sherlock: 5 steps](https://sherlock.xyz/post/5-steps-to-becoming-a-top-level-smart-contract-auditor); [Sherlock 2025 Watson Awards](https://sherlock.xyz/post/the-2025-sherlock-watson-awards)
- A first-year competitor's log (2023) records per-contest payouts from small amounts up to about $833 (e.g. Frankencoin on Code4rena, $832.81). It is from before the AI flood and the author calls it partly outdated. [anecdotal] — [milotruck blog](https://milotruck.github.io/blog/A-year-of-Competitive-Audits)
- A career guide estimates 9–18 months for a Web3 developer to become a working security auditor. [third-party] — [web3.career](https://web3.career/learn-web3/how-to-become-a-smart-contract-auditor)

**AI rules, KYC and payment terms**
- Sherlock Audit Engine: KYC and an NDA per engagement; payment in USDC on Polygon or RLUSD; "only for human researchers". [third-party snapshot of official terms] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)
- Cantina: Persona KYC; paid weekly in USDC on Ethereum mainnet; unvalidated AI findings can lead to a ban. [same source]
- CodeHawks: per-contest KYC; USDC on ZKsync; "relying excessively on AI" risks disqualification. [same source]
- The repo's earlier desk check also recorded a $250 USDC stake per Sherlock report, refunded if valid. The 2026 snapshot says "none stated" for Sherlock, so the two sources conflict; the rule may have changed with Audit Engine. — `docs/RADAR_REVIEW_20261124.md` vs [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)

### Inferences
- **Crowding barrier.** Skill alone used to limit crowding. AI tools now let thousands of entrants file plausible findings, so platforms are responding with KYC, invite-only formats (Sherlock Audit Engine), stakes and fees, and AI bans. The open-entry contest that a newcomer could join has mostly disappeared. Getting invited now requires a track record that a newcomer cannot build in open contests that no longer run.
- **Realistic year-1 contest income for a competent non-elite newcomer in 2026–27:** about $0–$3,000.
  - Basis: the reported 2025 Code4rena median of $148 among those who were paid; prize per submission of $85 (ceiling) and $14 actually paid on HackenProof in 2026 H1; and almost no live contests.
  - The 90th percentile ($4,260 per year in 2025) is the plausible upside for a strong newcomer, and below any prop-like benchmark (the repo's Topstep path is $3,689/yr).
- **Time per contest.** Contests typically ran 1–4 weeks. The repo has no primary figure for hours, but a serious entry is a full-time week or more for a medium codebase. At a $148 median, that is well under minimum wage.

### Gaps
- No primary 2025 or 2026 earnings distribution for Sherlock, Cantina or CodeHawks (median, top-10% share) was found. Code4rena's figures came only via an unfetchable third-party page.
- No published hours-per-contest statistics.
- The total contest prize pool per year across all platforms in 2025 and 2026 was not found as a single number.
- Whether Sherlock still requires a per-report stake under Audit Engine is unresolved (sources conflict).

## Bug bounties (Immunefi, HackenProof): payout totals per year, number of paid researchers, concentration, first-year earnings

### Takeaway
Bounties are larger in total than contests. Immunefi paid about $112M+ cumulatively, roughly $11M of it for criticals in 2025, plus $2.4M
in Q4 2025 alone. They are far more concentrated: one researcher made $3.6M from 60 reports, and four whitehats made $36.6M together.
The per-researcher median is not published. Every indicator suggests most registered researchers earn $0 in a year. Immunefi bans
AI/scanner reports and now charges a per-report submission fee.

### Cited Findings
**Immunefi**
- Cumulative payouts: "over $112 million in total bounties", with $180M+ in available rewards. A separate Immunefi research post says $107.3M was paid for confirmed criticals. [official/third-party mix; scopes differ] — [Immunefi research](https://immunefi.com/blog/research/nearly-every-long-running-bug-bounty-program-on-immunefi-has-found-a-critical-bug/); [Medium: $100M milestone](https://medium.com/immunefi/immunefi-surpasses-100-million-in-whitehat-rewards-a-milestone-in-web3-security-d64bfe035760)
- 2025: "close to $11,000,000" paid for critical vulnerabilities. [third-party conference abstract] — [SEAL Darkmode 2026 talk listing](https://darkmode.securityalliance.org/darkmode-2026/talk/P8GGKC/)
- Quarterly figures: Q4 2025, $2,399,948 paid on 953 reports (about $2,500 per paid report). Q1 2026, about $7.87M on 1,104 reports, though the same source also says $7.3M. [third-party, internally inconsistent] — [KuCoin: Immunefi Ecosystem 2026 Q1 Update](https://www.kucoin.com/blog/fr-immunefi-ecosystem-2026-q1-update)
- Concentration:
  - The top researcher, LonelySloth, earned $3.6M from 60 paid reports. [third-party] — [The Block](https://www.theblock.co/post/301025/web3-immunefi-ethical-hacker-payouts)
  - Top researchers earned $1M–$14M each; four of them (Barracuda, RetailDdene, PwningEth, GothicShanon) earned $36.6M+ combined. [third-party] — [Cointelegraph](https://cointelegraph.com/news/web3-white-hats-earn-millions-beating-traditional-cybersecurity-salaries)
  - One leaderboard entry shows $4,181,150 from 16 paid reports. [official] — [Immunefi leaderboard](https://immunefi.com/leaderboard/)
- An older Immunefi-related figure put the median payout per paid report at $2,000 and the mean at $52,800. This is per report, not per researcher, and undated. [third-party] — [Cointelegraph](https://cointelegraph.com/news/web3-white-hats-earn-millions-beating-traditional-cybersecurity-salaries)
- Immunefi launched an "All Stars" elite whitehat program in 2025, a tier that routes work to proven researchers. [third-party] — [The Block](https://www.theblock.co/post/354815/immunefi-launches-all-stars-elite-whitehat-program-amid-record-bybit-hack-rising-onchain-losses)
- Terms (2026 snapshot):
  - Immunefi bans "submitting AI-generated/automated scanner bug reports".
  - "A submission fee, set and managed by Immunefi, applies to each report" (amount not stated).
  - KYC and payout currency are set per program.

  [third-party snapshot of official terms] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)

**HackenProof**
- Cumulative: $26M+ paid, 80,000+ researchers, 400+ programs, 85,000+ reports, 1,100+ confirmed criticals (about 1 in 73 reports). [official, CEO article, date unclear] — [HackenProof blog](https://hackenproof.com/blog/bug-bounty-investment-case)
  - The arithmetic suggests the average per registered researcher is about $325 cumulative, and much less per year. The median is far lower.
- January 2026 payouts: Low $25,900, Medium $43,852, High $398,288, Critical $119,177 (about $587K), on 2,947 reports submitted. [official] — [HackenProof Jan 2026 recap](https://hackenproof.com/blog/bug-bounty-payouts-january-2026)
- Terms: KYC applies only to EU tax residents, programs that require it, or after $5,000 in total earnings. Minimum withdrawal is 100 USDC. Programs reject "AI-generated reports without runable PoC". [third-party snapshot] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)

### Inferences
- **Scale.** Immunefi's annual paid-out volume is plausibly $10–30M across around 4,000 paid reports a year (extrapolating Q4 2025 and Q1 2026), spread over a large population of researchers.
  - The four-person $36.6M figure and multi-million individual totals imply that well under 1% of researchers capture most of the money.
  - The median registered researcher very likely earns $0 in a given year. This is consistent with HackenProof's roughly $325 cumulative average per registered researcher.
- **Realistic first-year bounty income for a competent non-elite newcomer:** about $0–$5,000, with a small (low single-digit %, assumed) chance of a $10K–$100K+ critical.
  - Bounties are a lottery-like right-skewed payoff, not steady income.
  - The barrier is real skill and long time on mature, heavily audited code. AI tools are explicitly banned, so they do not help with submissions.

### Gaps
- No official full-year 2025 Immunefi total, count of paid researchers, or top-10% share was found.
- No HackenProof per-researcher distribution was found.
- No published first-year earnings statistics for bounty hunters were found (only anecdotes).

## Insurance and underwriting capital (Nexus Mutual staking pools, Sherlock staking, other cover protocols): yields, claims and loss history, lock-ups, Malaysia access

### Takeaway
Staking yields are modest and come with real tail losses.
- **Nexus Mutual:** NXM staking pools showed around 8–9% APY in late 2025 [third-party/forum]. The mutual paid about $6.1M in Neutrl USD depeg claims in October 2026, roughly a quarter of all claims ever paid, and claims burn the NXM of the pools that sold the cover.
- **Sherlock:** its USDC staking pool lost about 33–35% of capital in 2022 (Maple) and paid a $4.5M Euler claim in 2023. Its terms allow up to 50% of a staker's funds to be used for payouts.

This is not a prop-like return. It is a short-put position on DeFi hacks, with yield comparable to plain lending.

### Cited Findings
**Nexus Mutual**
- Pool 22 in September 2025: "Present APY: 8.30%, 30-Day MA APY: 8.82%". An earlier figure of 17.08% predates a 2025 drop. [official forum via search summary; page not fetchable] — [Nexus forum: Pool 22 update](https://forum.nexusmutual.io/t/bravenewdefis-pool-pool-22-updates/1520/3)
- The capital pool's investment return was 1.2% APY in April 2026. That is the mutual's treasury return, not staker yield. [official forum via search summary] — [Investment Committee Newsletter April 2026](https://forum.nexusmutual.io/t/investment-committee-newsletter-april-2026/1839)
- Mechanics: 50% of each cover premium is minted as NXM and allocated to staking pools as rewards, by staking duration and share. When a claim on cover sold by a pool is approved and paid, NXM equal to the claim is burned from that pool's allocation for the product. [official] — [Nexus docs: Staking pools](https://docs.nexusmutual.io/protocol/staking/staking-pools/); [Nexus docs: Staker user flow](https://docs.nexusmutual.io/developers/user-flows/staker/)
- Claims history:
  - Nexus says it has paid "more than $18.5 million" since 2019. [official, undated] — [Nexus Mutual: DeFi Insurance](https://nexusmutual.io/defi-insurance)
  - Third-party tallies give $24.7M across 104 claims (2020 to 1 Nov 2026). [third-party] — [AltStreet review](https://altstreet.investments/platforms/reviews/nexus-mutual)
  - Claims paid in 2025 exceeded $370K. [official report via search summary] — [Nexus Review 2025 Q4 (PDF)](https://nexusmutual.io/reports/nexus_review_2025_q4.pdf)
- Neutrl USD depeg claims, 15 Oct 2026:
  - One source: two claims on a $13.2M position, plus a separate $6.74M payment for recovery value.
  - Another source: about $6.1M (a $6.14M claim) against $24.8M paid since 2019.

  The sources disagree on the counts and on whether the claims are in the public ledger. [third-party, conflicting] — [AltStreet review](https://altstreet.investments/platforms/reviews/nexus-mutual); [Steyble review](https://steyble.com/blog/defi-insurance-nexus-mutual)
- The live staking app shows some pools at 0% APY with zero delegations (undated snapshot). [official app via search summary] — [Nexus app: Stake](https://app.nexusmutual.io/stake)

**Sherlock staking**
- Structure: a staker deposits USDC for a fixed term (6 or 12 months, etc.). Funds can be used for payouts, with up to 50% of a staker's funds at risk if a covered payout occurs. [official] — [Sherlock docs: Stakers overview](https://docs.sherlock.xyz/stakers/overview)
- 2022 Maple loss: Sherlock put 5M USDC from the staking pool into a Maple/M11 Credit pool. With about 20–25% expected recovery, the loss was about 4M USDC (about 33–35% of staker capital). Sherlock stated it was "not in a financial position to compensate stakers". [official] — [Sherlock post-mortem: Maple loss](https://mirror.xyz/0xE400820f3D60d77a3EC8018d44366ed0d334f93C/1oCUnnQsVfIFX9okOa4ritG-ENuL2W55nTPTJ12cdL0)
- 2023 Euler: Sherlock paid a $4.5M claim after Euler's $197M exploit. Coverage of up to $7M was capped by a policy limit tied to the size of the staking pool. [third-party] — [The Block](https://www.theblock.co/post/219597/crypto-audit-provider-sherlock-pays-euler-finance)
- Historical yield target (2022): 10% USDC plus 5% in SHER tokens, about 15% combined. [official, dated] — [Sherlock mirror posts](https://mirror.xyz/0xE400820f3D60d77a3EC8018d44366ed0d334f93C/9MSdshr88ZBKintfznmk9LfTUxxVSHcKsC4wcWACl3A)

**Malaysia access**
- I found no source in this round on Nexus Mutual membership KYC or jurisdiction restrictions, or on Sherlock staking eligibility. [not found]

### Inferences
- **Sherlock staking, 2021–2023.** Loss events of about 33–35% (2022) and a $4.5M claim (2023) against a target yield of about 15% imply that the realized multi-year return was likely near zero or negative for 2022 cohorts. No realized-return series was found, so this is an inference only.
- **Nexus staking.** Yield of about 8% paid in NXM carries both NXM price risk and claim-burn risk. A single event (Neutrl, about $6M) equalled roughly 16 years of 2025's claim volume ($370K). Losses are lumpy and correlated with DeFi crises.
- **No skill moat.** Underwriting capital needs money, not skill. Pool managers' risk assessment is a skill role, but no published manager fee economics were found. The return should be expected to compete down to around the DeFi lending rate plus a tail premium, which is not prop-comparable per dollar of time or capital for a small account.

### Gaps
- Current (Nov 2026) APYs for Nexus pools and Sherlock staking were not found as dated primary figures.
- Sherlock's current staking-pool size and whether staking is open to new depositors were not found.
- Whether any Nexus staking pool had NXM burned in the Neutrl claims, and by how much, was not found.
- Other cover protocols were not researched in this round, for lack of tool budget. These include Neptune Mutual, InsurAce, Unslashed, OpenCover (a Nexus front end) and Aave Umbrella. The repo notes Aave Umbrella as a "single-digit-% class" staking yield (`docs/RADAR_REVIEW_20261124.md` §N5).
- Nexus Mutual membership KYC and country restrictions were not found.

## Watchtower and monitoring bounty roles (Forta, Hypernative-type, Optimism fault-proof challengers, UMA disputers)

### Takeaway
None of these roles offers a verified, recurring income for an individual.
- Optimism challengers earn bonds only when someone posts an invalid claim, which in normal operation is rare.
- Forta scan nodes require a 2,500 FORT stake and pay token rewards for uptime. No 2025–26 economics were found.
- Hypernative is a company product, not a bounty market.
- UMA disputers were not researched.

### Cited Findings
- **Optimism op-challenger:** anyone can run one on a permissionless fault-proof chain. It needs a synced trusted rollup node and a funded bonding account. [official] — [Optimism docs: challenger](https://docs.optimism.io/stack/fault-proofs/challenger)
  - Bond rewards go "exclusively to honest claims". Bonded ETH sits in DelayedWETH with a delayed unwrap, and an owner backstop can intervene.
  - The spec "does not directly subsidize operating costs" and assumes bond rewards cover them.
  - A full-depth game costs about 631.2 ETH in total (about 315.6 ETH per side).

  [official] — [OP specs: Bond incentives](https://specs.optimism.io/fault-proof/stage-one/bond-incentives.html)
- **Forta:** scan nodes must stake at least 2,500 FORT and are rewarded by uptime/SLA and stake. Detection-bot developers were paid by subscribers. These docs are older; no 2025–26 reward data was found. [official, dated] — [Forta docs: SLA](https://docs.forta.network/en/latest/sla/); [Forta FAQ (v0.1)](https://docs.forta.network/en/0.1/FAQs/)

### Inferences
- **OP challenger income.** In normal operation an honest challenger earns roughly zero, because nobody posts invalid output roots to be countered, while it bears the node cost and needs a large ETH bond float. Big but rare payouts would also go to whoever counters first, with many professional challengers racing. This is not a recurring income role.
- **Forta.** Income is token rewards for uptime, against a FORT stake that carries price risk. No skill moat beyond node operations, and the economics were not measurable from free sources found in this round.

### Gaps
- UMA optimistic-oracle disputer economics (dispute frequency, bond rewards per year, number of active disputers) were not researched in this round.
- The current Forta reward rate and number of nodes were not found.
- No public "Hypernative-type" monitoring bounty market for individuals was found. Hypernative appears to sell to protocols, but this was not verified.
- The number of active Optimism challengers and any bond rewards actually paid to date were not found.

## Malaysia: KYC and payment accessibility for payouts, and legality

### Takeaway
None of the audit or bounty platforms checked lists a country restriction. Payouts are in USDC to self-custody wallets, with KYC through
Persona or per program. Responsible-disclosure bounty income is legal, and in Malaysia it is taxable under the Income Tax Act 1967
(s.3), valued in ringgit. The last mile (USDC to MYR) relies on licensed Malaysian exchanges, which the repo has covered elsewhere.

### Cited Findings
- No country restrictions are listed for Sherlock, Cantina, HackenProof, Immunefi or CodeHawks; the only geographic term is HackenProof's EU tax-residency KYC trigger (snapshot 15 Oct 2026). [third-party snapshot of official terms] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)
- Payout rails: Cantina pays USDC on Ethereum weekly; CodeHawks pays USDC on ZKsync; Sherlock pays USDC on Polygon or RLUSD; HackenProof requires 2FA and a 100 USDC minimum. [same source]
- Malaysian tax: under ITA 1967 s.3, income derived from or received in Malaysia is taxable. Digital-currency receipts are valued at open market value in ringgit, and business or service income is reported on Form B. LHDN has a dedicated guideline on digital-currency transactions. [official/third-party] — [LHDN guideline (PDF)](https://www.hasil.gov.my/wp-content/uploads/guidelines-tax-treatment-on-digital-currency-transaction.pdf); [Wolters Kluwer MY](https://www.wolterskluwer.com/en-my/expert-insights/digital-currency-tax-in-malaysia); [MOF statement](https://mof.gov.my/portal/en/news/press-citations/income-from-crypto-activities-subject-to-income-tax-act-1967-mof)

### Inferences
- **Payout access** is likely not the binding constraint for a Malaysian resident. Earning the money is.
- **Legality:** bounty and contest work under platform terms is legal responsible-disclosure work. Exploiting bugs is not, and is out of scope.

### Gaps
- No Malaysia-specific confirmation (official statement or user report) of successful KYC on Cantina, Immunefi or Sherlock was found.
- Whether Malaysian rules on foreign-currency receipts (BNM FX policy) affect USDC receipts was not researched.

## Realistic annual income range for a competent (strong Solidity/Python) newcomer, and the evidence quality behind it

### Takeaway
A competent but not elite newcomer should expect about **$0–$5,000 in year 1** from contests and bounties combined, with a median close to the low end, plus a small chance of a five-to-six-figure critical bounty. Getting to the reported 2025 Code4rena 90th percentile (about $4,260/yr) takes 9–18 months of near full-time study, and the open-contest route that produced that figure has since mostly closed. Underwriting yields of about 8% (Nexus, paid in NXM) or a historical 15% target (Sherlock, USDC) come with recorded losses of 33–35% in one event. Neither path is prop-comparable for Jx; this is consistent with the repo's KILL of #369.

### Cited Findings
- 2025 Code4rena: median $148, 90th percentile $4,260, top earner $84,646, from 886 paid handles. [third-party, unverified] — [Guardian Security](https://guardian.security/blog/smart-contract-auditor/)
- Prize per submission fell to $85 (2026 H1), and the amount actually paid per submission on HackenProof fell to $14. [third-party] — [GitHub README](https://github.com/munimtechnologies/audit-contest-ai-rules)
- Immunefi's median payout per paid report is $2,000 (dated). Elite researchers earn $1M–$14M. [third-party] — [Cointelegraph](https://cointelegraph.com/news/web3-white-hats-earn-millions-beating-traditional-cybersecurity-salaries)
- Career ramp: 9–18 months. [third-party] — [web3.career](https://web3.career/learn-web3/how-to-become-a-smart-contract-auditor)
- Underwriting loss history: Sherlock lost about 33–35% in 2022 and paid $4.5M for Euler in 2023. Nexus paid about $6.1M for the Neutrl depeg in October 2026. — [Sherlock Maple post](https://mirror.xyz/0xE400820f3D60d77a3EC8018d44366ed0d334f93C/1oCUnnQsVfIFX9okOa4ritG-ENuL2W55nTPTJ12cdL0); [The Block](https://www.theblock.co/post/219597/crypto-audit-provider-sherlock-pays-euler-finance); [AltStreet](https://altstreet.investments/platforms/reviews/nexus-mutual)

### Inferences
- **Evidence quality by type**
  - Official: platform status (Code4rena wind-down, Sherlock Audit Engine, Nexus mechanics, Sherlock loss posts, OP spec).
  - Third-party: the distribution figures (Code4rena median and percentiles, prize per submission, Immunefi concentration).
  - Anecdotal: newcomer earnings.
  - Assumed: the ranges above. They are extrapolated from the distributions, not measured on a newcomer cohort.
- **Structural reading.** Security work is a skill tournament with winner-take-most payoffs. AI has lowered the cost of entry, which increased crowding and made platforms gate entry. The remaining barrier protects incumbents, not newcomers. Insurance capital has no skill barrier, and its returns look like DeFi yield with fat tails.
- **What could be measured for free** (for a pre-registered test, if ever re-opened):
  - Code4rena's public leaderboard API (now historical).
  - The Cantina competitions API (used by the Munim repo).
  - The Sherlock contests API.
  - Immunefi leaderboard pages.
  - HackenProof monthly recaps.
  - On-chain Nexus staking-pool rewards and burns (StakingPool contracts).
  - The Sherlock staking contract on Ethereum.

  All would need the GitHub Actions fetch route, since the sandbox blocks most of these sites.

### Gaps
- No measured first-year earnings cohort exists in public sources; the ranges above are inferences.
- No dated current (Nov 2026) staking APY was found for Nexus or Sherlock.
- UMA disputers, other cover protocols and Hypernative were not researched.
