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

## Mechanical amendment (2026-12-01, before any #820 data)
- **`eth_call` simulation is replaced by a post-fill re-quote.** Simulating an aggregator swap from an address that does not
  hold the input token fails without balance and allowance state overrides, which public Arbitrum RPCs do not support for
  arbitrary ERC-20s.
- **The execution check is now** the best route output (same sources, the 350 ms budget not applied) quoted at the first poll
  after the order disappears from the open list, i.e. at fill time.
- **"Profit if won" = post-fill route output net of gas − our quote.** With atomic routing (no inventory), our fill would
  execute at the fill-time route price, so this keeps the winner's-curse check.
- The GO bar is unchanged.

**Run:** `.github/workflows/uniswapx_shadow.yml`, started by `.github/uniswapx_shadow_request.txt`. Chained 5.5 h sessions stop
at ≥ 150 RFQ-won orders or 96 h. Tool `tools/uniswapx_shadow.py`; tests `tests/test_uniswapx_shadow.py`.

## Interim, session 1 (2026-12-01 15:40 UTC; `data/uniswapx_shadow/uniswapx_shadow_summary.txt`): healthy, no verdict
- **Sample:** 22 RFQ-won filled orders with a budget quote. Quote latency p95 246 ms (bar ≤ 350 ms).

  | Margin | Shadow wins | Mean post-fill profit if won |
  |---|---|---|
  | 1 bps | 13 (59.1%) | +10.52 bps |
  | **3 bps (the GO margin)** | **7 (31.8%)** | **+10.94 bps** |
  | 5 bps | 4 (18.2%) | +2.32 bps |
  | 10 bps | 3 (13.6%) | +4.00 bps |

- **Reading:** at 3 bps the win share is above the 20% bar and profit is positive, but there are only 7 wins against the 30
  needed and 22 orders against 150. No verdict. Sessions keep chaining until 150 orders or 96 h.

## Verdict (2026-12-03 11:51 UTC session; `docs/jx_runs/uniswapx_shadow_820_final.txt`): **GO to stage 1 (the application)**
205 RFQ-won filled orders with a budget quote, over about 50 h of chained sessions. Quote latency p95 is 275.6 ms (bar
≤ 350).

| Margin | Shadow wins | Mean post-fill profit if won |
|---|---|---|
| 1 bps | 124 (60.5%) | +5.14 bps |
| **3 bps (GO margin)** | **91 (44.4%)** | **+6.56 bps** |
| 5 bps | 66 (32.2%) | +7.38 bps |
| 10 bps | 37 (18.0%) | +1.24 bps |

- **The GO bar is met:** win share 44.4% ≥ 20%; mean profit > 0 with 91 ≥ 30 wins; p95 ≤ 350 ms.
- **Recomputed twice from the log:** identical.
- **Not driven by outliers** (3 bps, information only):
  - median +3.05 bps; 88% of wins positive;
  - mean +5.70 bps after dropping the top and bottom 3.
- **Dollars (information only, a shadow):** $4.38 per win on a median $2,808 order, $398 over the ~50 h.
- **The trend flipped late:** −0.89 bps at 126 orders, then +6.56 bps at 205 after one session (79 orders). Market
  conditions in that session drove much of it.
- **What the shadow cannot show:**
  - whether Uniswap Labs admits a new quoter;
  - how the winners respond when outbid;
  - real on-chain fill costs of an executor contract.
  Stage 1 is the application and needs Jx (accounts, KYC, any terms). No money is spent.
