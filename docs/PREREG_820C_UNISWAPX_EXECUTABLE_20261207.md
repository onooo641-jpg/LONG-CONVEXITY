# PREREG #820c (2026-12-07): UniswapX shadow quoter scored on simulated swaps, not quote APIs

## Question
#820 and #820b scored each won order by re-quoting aggregator APIs after the fill. The #820b audit
(`docs/PREREG_820B_UNISWAPX_SHADOW_CONFIRM_20261203.md`, result section) found:
- the mean comes from OpenOcean quotes that sit up to +2,974 bps above KyberSwap and ParaSwap;
- without OpenOcean, the edge is about break-even.

**Question:** when each source's real swap transaction is simulated, does a 3 bps quoter still make money per won order?

## Data
- **Source:** live Arbitrum UniswapX orders (the same public orders API as #820). The run is new, in
  `data/uniswapx_exec`; no order from #820 or #820b is reused.
- **Swap transactions:** built with each source's public, keyless API for a fixed research address that holds nothing:
  - KyberSwap `route/build`;
  - ParaSwap `transactions` (`ignoreChecks`);
  - OpenOcean `v4/swap`;
  - Odos `assemble` (Odos was dead in #820/#820b; it is kept in case it recovers).
- **Simulation:** `eth_call` on public Arbitrum RPCs, from the research address. A state override gives that address
  the input token balance and an allowance for the router.
  - The storage slots are found by a single probe call per token: candidate slots 0–100, Solidity and Vyper layouts.
  - The simulated output is the first 32-byte word the router returns. For all four routers' swap functions this is
    the amount out.
- **Nothing is signed or sent. No key, no money.** The tool is read-only, like #820.

## Exact rule
- **Quoting (unchanged from #820):**
  - at order creation, quote every source;
  - the quote = best output net of gas among sources that answered within 350 ms, times (1 − margin);
  - margins {1, 3, 5, 10} bps;
  - we "win" when the quote ≥ the settled output.
- **When each input becomes known:** the quote and win use only data at creation plus the order's settled amount, as in
  #820. The simulated output is taken when the order leaves the open list. That is the moment a real quoter would have
  to execute.
- **Score per won order:** (best simulated output net of gas − quote) / settled output.
  - The best is taken over sources whose simulation succeeded and decoded sanely (simulated / that source's own quote
    within 0.5–1.5).
  - Gas uses KyberSwap's post-fill gas estimate in output units.
- **Unexecutable win:** a won order with no successful simulation. It is counted and reported, and it stays out of the
  mean.
- **Also logged at creation, as a diagnostic:** each source's simulated output next to its own quote. This separates an
  inflated quote from price movement.

## Costs
- Gas is netted as above.
- A real quoter also pays its own filler overhead and gas risk on reverts; these are not modelled. The bar below is
  therefore a minimum, not enough for money.

## Stages
- **Stage 1 (smoke, 0.5 h):** mechanical only, no verdict.
  - Fix and restart if fewer than half the new orders get a successful simulation from at least one source.
  - Pilot data never changes the Stage 2 rule.
- **Stage 2 (full):** until ≥ 150 RFQ-won filled orders, or 96 h.

## Pass criteria (Stage 2, 3 bps margin, all of)
1. win share ≥ 20%;
2. ≥ 30 wins with a successful simulation;
3. simulation coverage ≥ 80% of wins (else INCONCLUSIVE, a mechanical problem);
4. mean simulated profit > 0;
5. 5%-trimmed mean simulated profit > 0;
6. total simulated shadow $ > 0;
7. p95 quote latency ≤ 350 ms.

**Reported, not judged:**
- median; share positive;
- per-source quote vs simulation gap;
- the same score if quotes came only from sources whose creation-time simulation succeeded.

**Outcomes:**
- **PASS:** #820 returns to "GO for stage 1". The Uniswap Labs email becomes the next step.
- **FAIL:** #820 stops: the shadow edge was a quote-API artefact.
- **INCONCLUSIVE:** fix the mechanics and run a new window under this same rule.

## Stage 1 (2026-12-07 10:12–10:43 UTC): mechanical pass
- **Self-test** (`data/uniswapx_exec_smoke/selftest.txt`): KyberSwap, ParaSwap and OpenOcean swaps all simulate.
  - WETH→USDC 0.1: simulated within −2.0 / +0.3 / −2.0 bps of each source's own quote.
  - USDC→WETH $300: within −1.0 / −0.8 / −5.4 bps.
  - Odos is still down (HTTP 530).
- **Orders:** 1 order in 0.5 h (quiet Monday morning). It had a successful simulation from all three live sources, so
  coverage is 1/1 ≥ 50%. No verdict from Stage 1.
- **Stage 2 started:** `data/uniswapx_exec`, until 150 RFQ-won orders or 96 h. The rule above is unchanged.
