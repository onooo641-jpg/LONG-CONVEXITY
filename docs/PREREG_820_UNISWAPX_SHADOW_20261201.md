# PREREG #820 (2026-12-01): UniswapX shadow quoter at order creation, with execution simulation (stage 0 of the quoter plan)

**Question.** Could our quoter beat the professional RFQ winners on Arbitrum UniswapX, profitably, at the moment they quote?
The Stage 6 benchmark quoted about 5 s after fills ("fast, not better").

**Data.** The public UniswapX orders API (Arbitrum), polled every 0.5 s. For each new order with an exclusive filler (RFQ-won),
fetch an atomic route from KyberSwap and ParaSwap immediately: input token → output token for the order's input amount. Then
simulate the route's transaction with `eth_call` on a public Arbitrum RPC at fill time.
- **Recorded:** order hash; creation-seen time; our quote time and latency; route output; simulated output at fill time; gas;
  the winner's settled amount.

**Decision-time table.**
| Decision | Input | Known when |
|---|---|---|
| Our quote | route output − margin m − gas (in output units) | at order creation, within the 350 ms budget |
| Win (shadow) | our quote ≥ the winner's settled amount | after the fill (outcome) |
| Profit if won | simulated route output at fill time − our quote − gas | at fill time (outcome; catches the winner's curse) |

**Margins:** m ∈ {1, 3, 5, 10} bps, reported for each.

**Run:** until ≥ 150 RFQ-won orders with a quote inside the budget, or 96 hours.

**GO (to stage 1, the application) at m = 3 bps:** all of
- shadow win share ≥ 20%;
- mean simulated profit per won order > 0 after gas, with ≥ 30 wins;
- p95 quote latency ≤ 350 ms.

**Otherwise STOP** the quoter plan and record why. No money is spent in this stage. No orders are sent; `eth_call` only.
