# PREREG #820b (2026-12-03): a second, independent #820 window (confirmation)

- **Why:** #820's GO came after a late flip. Its mean at 3 bps was −0.89 bps at 126 orders and +6.56 bps at 205.
  A fresh window tests whether the edge persists.
- **Same:**
  - tool (`tools/uniswapx_shadow.py`), sources, 350 ms budget and post-fill re-quote;
  - margins {1, 3, 5, 10} bps;
  - stop at ≥ 150 RFQ-won orders or 96 h.
- **New directory:** `data/uniswapx_shadow2`. No order from #820 is reused.
- **CONFIRM at 3 bps** (all of): win share ≥ 20%; mean post-fill profit > 0 with ≥ 30 wins; p95 latency ≤ 350 ms.
- **Also reported, not judged:** median and the share of positive wins.
- **If CONFIRM fails,** stage 1 is put on hold whatever the email answers say. No money is spent in this test.

## Result (2026-12-07): CONFIRM passes as written, but an audit puts #820 on HOLD

**As pre-registered:** 162 RFQ-won orders, p95 latency 290.9 ms. At 3 bps: 94 wins (58.0%), mean +30.86 bps, so
CONFIRM passes. Reported, not judged: median +4.46 bps, 88.3% of wins positive.
Files: `docs/jx_runs/uniswapx_shadow_820b_final.txt` and `docs/jx_runs/uniswapx_robust_820_820b.txt`.

**Mechanical audit** (`python3 tools/uniswapx_source_audit.py <dir>`, output `docs/jx_runs/uniswapx_source_audit_820.txt`):
- **One source drives the mean.** All 17 wins above +50 bps take their post-fill price from OpenOcean.
  - OpenOcean's quote is often far above KyberSwap's and ParaSwap's: p90 +126 bps, max +294 bps in #820b, max +2,974 bps
    in #820.
  - It is a quote API, not a simulated trade. Whether those prices could be executed is **unknown**. In one case
    ParaSwap refused the size, KyberSwap was 22% lower, and the order settled near OpenOcean's figure, so some
    OpenOcean prices may be real (private market-maker liquidity).
- **Without OpenOcean:**
  - #820b: mean +1.66 bps, median +2.68, 77.7% positive; shadow $ +$56 (vs $1,648 with it).
  - #820: mean **−42.09 bps** (one −2,407 bps loss was hidden), median +3.00; shadow $ **−$856** (vs +$398).
- **Odos was dead in both windows.** HTTP 530 (Cloudflare tunnel error) on 100% of calls. Only three sources were live.
- **The robust part:** the median win of about +3 bps holds with or without OpenOcean in both windows. The mean, and so
  the dollars, depend on tails that a quote API cannot vouch for.

**Verdict:**
- **#820 is on HOLD** (not GO) until the tails are checked with executable trades. Under the "no pass without an
  executable replay" rule, quote-API profits are not a pass.
- **Next: #820c** (`docs/PREREG_820C_UNISWAPX_EXECUTABLE_20261207.md`) simulates each source's actual swap transaction
  (`eth_call`) at the post-fill moment.
- Jx's email to Uniswap Labs (section 7 of `SEND_THESE_MESSAGES.md`) is still useful but is not urgent.
