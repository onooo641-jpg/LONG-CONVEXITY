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
