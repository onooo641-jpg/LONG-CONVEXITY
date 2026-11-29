# Overnight summary (2026-11-29 → 30)

Every batch was pre-registered before its data, with data-quality rules set in advance, unit tests for new scoring logic, harsh fills
and an identical re-run. Each is recorded in CANDIDATES, FIGURES_LEDGER and NOTES_NONPROP.

| Batch | What | Result |
|---|---|---|
| D12 #776 | durable test of #397 (crash-day reversal) | **NOT DURABLE**: 2018–19 −0.36%, 2022 −4.28%. Dropped. |
| D13 #777 | durable test of #555 (short after an Upbit pump) | **NOT DURABLE**: 2020–23 −5.4% (2021 mania −7.2%). Regime bet; forward log only. |
| NF47 #775 | #529 on DEX-only tokens | **FAIL**: −1.83%/fill (t −2.32), even with survivor bias in its favour. |
| NF48 #778 | #529 on Bursa Malaysia stocks | **FAIL (durability)**: strong in 2019–23, negative in 2025 (−2.5%) and 2017. Fading. |
| NF49 #779 | #529 on Drift / edgeX | **Not testable**: data hosts unreachable from GitHub; no workaround. |
| R14 #780 | #529 on unseen Nov 2026 | **In range**: a weak month (−$750, 12th percentile; worst month −$1,827). |

**Re-evaluation** (`docs/REEVALUATION_20261129.md`):
- **Why passes have stopped:** multi-day directional holds are regime bets, and wick bids only work where a **liquidation engine** is
  the forced seller.
- The working set is unchanged: **prop (Topstep, then Lucid) + #529 (HL / dYdX / Paradex)**, plus UniswapX / CoW / NF43 if approved
  or as events allow.
- The search is at diminishing returns, so effort moves to executing these edges.

**Readiness work done:**
- **Forward-test dry run:** every job behind the #529 go-live ran with no errors and produced fills.
- **The 2027-01-26 go/no-go scorer** is fixed in code in advance, with a unit test.
- **UniswapX benchmark:** after 5.5 h, budget quotes are competitive on 75% of orders vs 69% for KyberSwap alone, and the p95
  latency is 282 ms. A registered extension runs until 150 orders.

**Still for Jx:**
- Topstep practice-account run;
- UPS for the bot PC;
- Uniswap intake form;
- the Lucid email;
- the $50 deposit/withdrawal test for #529;
- KYC for token sales.
