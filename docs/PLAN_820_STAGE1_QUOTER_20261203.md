# #820 stage 1: becoming a UniswapX RFQ quoter (desk check, 2026-12-03)

## Facts (from Uniswap's own docs, read 2026-12-03; third-party mirrors not relied on)
- **Quoters are permissioned.** Uniswap Labs vets them through an allowlist / intake form; questions go to
  quoters@uniswap.org. Fillers are permissionless.
  - https://developers.uniswap.org/docs/liquidity/uniswapx/filling/mainnet/become-a-quoter
  - https://docs.uniswap.org/contracts/uniswapx/fillers/filleroverview
- **Technical:** a publicly reachable service that answers quote requests in the UniswapX RFQ API schema. Uniswap's
  request IPs must be allowed through.
- **Beta first:** a new quoter shows at least **5 valid exclusive RFQ fills** in Beta. Uniswap Labs reviews them before
  production traffic.
- **Obligations:**
  - A winning quote must be filled. An unfilled win trips a circuit breaker that blocks new requests for a while.
  - Underperformers are removed.
- **Arbitrum and Base RFQ** run since the June 2026 changelog. Fill ownership is verified by signing with the filling
  EOA.
  - https://developers.uniswap.org/docs/changelog/completed-notifications/uniswapx-rfq-auctions-on-base-and-arbitrum

## What #820 did and did not show
- **Shown (shadow):** quoting from aggregator routes at order creation, with a 3 bps margin, would have outbid the
  winning quoter on 44% of 205 RFQ-won orders. The post-fill re-quote says we would have earned +6.56 bps per win
  (median +3.05, 88% positive), about $4.38 per win.
- **Not shown:**
  - whether Uniswap Labs admits a small new quoter;
  - how incumbents react when outbid;
  - the real gas and revert cost of an atomic executor contract;
  - whether the result holds beyond the last session (it was negative at 126 orders).

## What stage 1 needs (who)
| Item | Who | Money |
|---|---|---|
| Send the question list below to quoters@uniswap.org; fill the intake form if the answers are acceptable | **Jx** | no |
| An always-on server with a fixed public IP for the quote endpoint (this sandbox cannot host one) | **Jx approves** | yes, small (a VPS, about $5–20/month; to be quoted) |
| Atomic executor contract: fill + swap through the aggregator route in one transaction, no inventory | Claude builds, tests on an Arbitrum fork | gas only |
| Five Beta fills | after admission | gas plus a small float, if the executor needs one |

## Questions for quoters@uniswap.org (rules gate: read before economics)
1. Is a single-person quoter from Malaysia eligible? Is KYC or a company required?
2. Any minimum volume, capital or uptime requirement? What is the circuit-breaker threshold?
3. May a quoter fill atomically through public aggregator routes (KyberSwap / ParaSwap) with no inventory?
4. Any fees or revenue share for quoters?
5. Is Arbitrum RFQ open to new quoters now, or only some pairs?
6. Is there any rule against running quote logic that depends on third-party aggregator APIs?

## Decision
Jx sends the questions. Nothing is built that costs money until the answers arrive. Meanwhile the shadow keeps
running, and a second 150-order window is checked to see whether the late flip holds.
