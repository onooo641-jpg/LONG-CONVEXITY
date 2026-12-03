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
