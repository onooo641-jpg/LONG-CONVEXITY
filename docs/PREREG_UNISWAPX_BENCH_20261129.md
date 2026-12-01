# PREREG #371 Stage 6 (2026-11-29): multi-source quoter benchmark for the UniswapX application

**Why.** Uniswap Labs approves quoters, and a new applicant has to show it would price competitively and answer fast. Stage 5b
(36 h) measured one public route (KyberSwap): it matched or beat the winning quote on 51.0% of 153 filled Arbitrum orders, median gap
0.4 bps, with **speed untested**. This stage measures whether a **best-of-several-sources** quoter, held to a **latency budget**, is
better, and records the speed.

**Data and program.**
- **Program:** `tools/uniswapx_bench.py`. It reuses the order reading of `tools/uniswapx_paper_filler.py`. It is read-only: no wallet,
  no keys, public APIs only.
- **Runs on:** GitHub Actions (US servers), 48 h of chained sessions, from workflow `uniswapx_bench.yml`.
- **Every 2 s, for each open Arbitrum UniswapX order:**
  - query **KyberSwap, Odos, ParaSwap (Velora) and OpenOcean** in parallel (free, keyless endpoints);
  - time each answer from the moment the request starts;
  - log each source's output amount and gas cost.
- **Budget quote:**
  - the best output net of gas among sources that answered within **350 ms** (leaving 150 ms of the 500 ms limit for the network);
  - gas is converted to output-token units with KyberSwap's USD value of the output;
  - if no source answers within 350 ms, there is no budget quote for that poll.
- **Kyber-only quote:** the same poll's KyberSwap answer, whatever its latency. This reproduces Stage 5b, so the two can be compared
  on the same orders at the same moments.
- **Fill records** come from the same public feed as in Stage 5b.
- **Competitive:** paper profit > 0 at the winner's settled amount, using the last quote at or before the fill. This is Stage 5b's
  definition, including $0.10 of fill overhead.

**Measures** (on filled orders with a pre-fill quote):
- competitive share, budget vs Kyber-only;
- median gap (bps) of each;
- latency of the budget quote, p50 and p95, i.e. the time at which the chosen source answered;
- share of polls with a budget quote;
- per-source win counts;
- annualised paper profit.

**Smoke session (excluded).** The first 0.25 h session checks the API formats of the new sources. Fixes to request formats after it are
mechanical. The 48 h measurement starts after it, with these rules unchanged.

**Pass criteria for using the result as application evidence** (≥ 150 filled orders with a quote):
- **IMPROVED:** budget competitive share ≥ 60% **and** ≥ Kyber-only share + 5 points, **and** budget-quote p95 latency ≤ 500 ms
  **and** a budget quote on ≥ 90% of polls.
- **FAST, NOT BETTER:** the latency conditions hold, but the share condition fails. Report latency only.
- **FAIL:** otherwise. Report as is.

All results are reported honestly in the application, whatever they are.

**Caveats (known before running):**
- We quote while the order is open, after the real RFQ auction ran before the order was created.
- Public aggregator prices are not firm, and a real fill can revert.
- GitHub's runner location is not Uniswap's server location.

```
python3 tools/uniswapx_bench.py --hours 0.25 --dir data/uniswapx_bench_smoke
python3 tools/uniswapx_bench.py --summarize --dir data/uniswapx_bench
```

## Smoke session result and mechanical fixes (2026-11-29, before the 48 h run; `data/uniswapx_bench_smoke/`)
**Smoke run (15 min):** 2 orders, both filled.

| Source | Result |
|---|---|
| ParaSwap | median 78 ms |
| KyberSwap | 288 ms |
| OpenOcean | 1,290 ms (outside the budget) |
| Odos | HTTP 530 (Cloudflare) on `/sor/quote/v2` |

**Fixes:**
- Odos tries `/sor/quote/v3` first, then v2.
- HTTP connections are kept alive (`requests.Session`), so quotes do not pay a new TLS handshake each time.
- Connections are warmed at start and every ~30 s while no orders are open; warm-up quotes are not logged.

These are engineering changes to the quoter being benchmarked, made before the measured run. The rules, budget and pass criteria are
unchanged.

## Addendum (2026-11-29, after session 1 of 48 h; rules unchanged)
- **Session 1 (5.5 h, Sunday):** 16 filled orders. Budget share 75.0% vs Kyber-only 68.8%; p95 latency 282 ms; a budget quote on every
  poll. That is far too few orders for the n ≥ 150 bar.
- **Extension (registered now):** if fewer than 150 filled orders have a quote after 48 h, the run continues in 5.5 h sessions until
  150 orders, or 96 h in total, whichever comes first. If there are still fewer than 150 at 96 h, the verdict is judged on what
  exists and labelled "below the sample bar".
- **Odos** keeps answering HTTP 530 (Cloudflare) to GitHub's servers. It stays in the code but **contributes nothing**: no workaround.
  The "best of sources" is therefore effectively KyberSwap + ParaSwap + OpenOcean.
- **ParaSwap** times out on some polls at the 3 s HTTP limit. Those polls are outside the 350 ms budget anyway.

## Final result (2026-12-01, 48 h, 189 filled orders with a quote; `data/uniswapx_bench/uniswapx_bench_summary.txt`): FAST, NOT BETTER
- **Speed:** budget-quote latency p50 227 ms, p95 271 ms. A budget quote came back on 99.1% of polls.
- **Share:** competitive share 70.9% (best of sources) against 66.1% for Kyber alone. Median gap to the winner 3.5 bps.
- **Verdict as registered: FAST, NOT BETTER.** The latency conditions hold, the share condition fails. Only the latency goes
  forward as application evidence.
- The "paper profit $391,566/yr" line in the summary is not a result. Quotes taken after the fill cannot claim a win (the
  reason #820 quotes at order creation).
- Odos returned HTTP 530 from GitHub's servers for the whole run (not worked around).
