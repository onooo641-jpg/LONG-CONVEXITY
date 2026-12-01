# Batch NF57 (#801–#803): capped-downside structures beyond futures prop (registered 2026-12-01)

**Why this family.** After the 2026-12-01 corrections (#529, #522, #520, NF43), the only own-money edge that survives every check
is prop recycling. It does not work because the trading has an edge (the coin-flip control is positive). It works because
**someone else caps the loss and pays the upside**: the firm's fee is the most you lose, and failing customers fund payouts. This
batch looks for the same structure outside futures prop firms. Wick-type "predict the market" ideas are not repeated.

**Candidates.**
| # | Structure | Who pays | Loss cap |
|---|---|---|---|
| 801 | **Sponsored trading competitions** with prize pools on venues open to Malaysia (perp DEXes and CEXes that serve MY), entered with the minimum account and a variance-maximising rule | the venue's marketing budget | the minimum account (+ fees) |
| 802 | **Loss-absorbing trading bonuses / trial funds** on venues open to Malaysia: the bonus absorbs losses, profits above it are withdrawable | the venue | zero or the deposit |
| 803 | **Refund-protected token sales** (sales that refund buyers if the token lists below the sale price, or have a put/refund window) | the issuer / platform | the refund terms |

**Rules for every candidate (CLAUDE.md, 2026-12-01).**
- **Decision-time table:** for each decision (enter, size, exit, select), when its inputs become known. No event is selected by
  anything that appears after the commitment.
- **Executable replay:** the payoff is computed from what one real account could have done on the published rules. Results are
  per competition, bonus or sale, never pooled across hand-picked winners.
- **One identity only.** No multi-accounting, no sybil farming, no geoblock workaround. A venue that bans bots or bans Malaysia
  is excluded at Stage 0.

**Stage 0 (desk, kill only), per candidate:**
- rules found on the venue's official pages;
- Malaysia access, KYC and bot policy;
- the five-part filter: structural, someone pays, testable, legal, ≥ prop-like ROI.

KILL if no venue passes access and rules.

**Stage 1 (history, kill only):**
- **801:** every past competition on the qualifying venues with published rules, prize table and final leaderboard. Simulate the
  prize distribution against the published leaderboards for a minimum account run with a fixed variance-maximising rule (max
  allowed leverage, one coin-flip position per day, registered now).
  - **KILL** if the median competition's expected value (prize EV − expected loss − fees) ≤ 0.
- **802:** for each bonus, the expected withdrawable profit, simulated (200 runs, seed 1) under the bonus terms (wagering or
  volume requirement, expiry, leverage cap) with the same coin-flip rule.
  - **KILL** if expected value ≤ $0 after fees.
- **803:** every refund-protected sale 2024–26.
  - **KILL** if the refund terms make the median outcome ≤ the sale price, or eligibility excludes Malaysia.

**Stage 2 (pass):**
- expected value > 0 in ≥ 70% of events;
- ≥ $3,000/yr achievable for one identity at the observed event frequency;
- no single event > 50% of total profit.

**Even a pass is forward only** (paper or minimum stake on the next 3 events) before Jx spends money.

**Stage 0 is run now** from official pages. Network access to official pages goes through GitHub Actions renders or web search,
and the sources are linked in the result.

## Stage 0 result (2026-12-01, desk; sources are search results of official and launchpad pages, third-party unless noted)
- **#802 loss-absorbing bonuses / trial funds: KILL (access).**
  - The offers found are on MEXC, Binance, Bitrue and Giottus (trial funds; Giottus: "profits generated from the Futures Bonus
    belong to you").
  - None is a Securities Commission-registered exchange in Malaysia. The MY-registered exchanges (Luno, Tokenize, MX Global,
    Sinegy, Hata) offer no futures and no such bonus.
  - Using an unregistered exchange is outside the standing rules.
- **#801 sponsored trading competitions: KILL (economics, desk).**
  - Examples: dYdX ROI Rumble ($5.5K, teams); Dexari ROI arena ($100K–$1M, scales with volume); Orderly ($35K); Gate Perp DEX
    ($10–30K, Gate not MY-registered); Kraken CSPR (realised-profit ranking). Many are volume-ranked, which favours whales.
  - ROI-ranked pools are shared among thousands of entrants who already play for maximum variance. So one minimum-size identity
    can expect roughly pool ÷ entrants: tens of dollars per competition.
  - That cannot reach $3,000/yr for one identity without multi-accounting, which is excluded. If a competition with few entrants
    and a large pool appears, the radar can flag it, but it is not a repeatable edge.
- **#803 refund-protected token sales: PASS Stage 0, to Stage 1.**
  - Launchpads publish refund terms: Ordify full refund if below sale price within 72 h; RazrFi 24 h unconditional; ChainGPT
    Pad and Kommunitas refund policies; SatoPAD up to 90% within a week.
  - **Structure:** a refund is a free put on a volatile new token, paid for by the project or the platform.
  - **Known costs:** most platforms ration allocation by tier, which means staking the platform's own token. That staking is a
    real cost and risk, and is counted in Stage 1.
  - **Known risks:** refunds that are not honoured; small allocations; one source reports 11 of 16 sales below the sale price
    during the window (third-party).
  - **Stage 1 needs per-sale data:** sale price, refund window, tier cost, and the price at the end of the window. Executable
    payoff: max(price at window end, sale price) − sale price − fees − tier cost. Data source to try: public IDO-ROI trackers
    and DEX prices via a GitHub Actions fetch.

## #803 Stage 1 data probe (2026-12-01, `data/public/nf57_probe.json`): blocked
- **CryptoRank** launchpad pages, past-ICO list and API v0 all return HTTP 403 to GitHub Actions. There is no machine-readable
  list of past sales (sale price, listing date, token contract).
- **GeckoTerminal** pool and price API works, but its history is about 6 months.
- **Without a sale list, Stage 1 cannot run.** Not pursued unless Jx can export CryptoRank's "Download Data" CSV of past sales
  (behind its site, a facts-only-Jx-can-obtain item).
