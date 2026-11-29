# PREREG Batch R12 #773 (2026-11-29): do venue order limits fit #529?

**Question.** #529 places one or two resting bids on every eligible perp every day. Can Hyperliquid, dYdX and Paradex accept that
many orders, and how much harsh-fill P&L is left once their limits apply?

## Stage 0: desk check (facts, with source quality)

| Venue | Limit | Source |
|---|---|---|
| dYdX | **Stateful (long-term) open orders per subaccount by net collateral:** < $20: 0; $20–100: 4; $100–1K: 8; $1K–10K: **10**; $10K–100K: **100**; ≥ $100K: 200. Short-term orders are not limited but expire within about 20 blocks. Values are set by governance and can be queried at `/dydxprotocol/clob/equity_tier`. | official docs (docs.dydx.xyz "Other limits", help.dydx.trade 171918), seen via search snippets; the docs host is blocked from the sandbox, so the live chain value is not checked |
| Hyperliquid | **1,000 open orders** by default (+1 per $5M volume, maximum 5,000). Request weight: 1 + floor(batch/40), 1,200 per minute per IP. **Address action budget (third-party wording, unconfirmed):** 10,000 initial + 1 per 1 USDC traded. Cancels get min(limit + 100,000, 2 × limit). Minimum order $10. | official gitbook page names, seen via search snippets; the address-budget wording is not confirmed |
| Paradex | **100 open orders per market per account.** POST/DELETE `/orders`: 800/s per account. Retail accounts that exceed the rate limits move to the Pro profile (fees). | official docs via search snippets |

## Data and rule
- **Data:**
  - HL: `uncharted_385_candles`;
  - dYdX: `wickscale_dydx_1d`;
  - Paradex: hourly bars rolled up to daily.
- **Window:** 2024-02-01..2026-10-31, the same as R9.
- **Fills:** the R9 engines, harsh S5 (2% through + costs × 3) and base.
- **Orders per coin-day** follow the planner:
  - eligible if the coin has ≥ 32 bars, is ≥ 30 days old and has a previous close and σ30;
  - **1 order** if 4σ30 clipped ≤ 15% (the #522 level is at or above the #389 level), else **2**.
- **Priority under a cap K:** coins in descending order of previous-day USD volume; a coin is added while total orders ≤ K.
  Fills on coin-days outside the cap are dropped and the pot is recomputed.
- **Minimum size:** fills with size < $10 are dropped (HL minimum; applied to dYdX as an assumption).
- **HL action budget (stress, because the rule is unconfirmed):**
  - one placing action per order per day, starting 2024-02-01 with a 10,000 buffer;
  - allowance = 10,000 + cumulative traded USD from earlier days, where traded = 2 × the pot-scaled fill size;
  - report the first day, if any, on which cumulative actions exceed the allowance.

## Pass criteria (all on harsh S5 $/yr)
- **HL PASS:**
  - peak daily orders ≤ 1,000, or the capped P&L ≥ 90% of uncapped;
  - the action budget is never exceeded, or the shortfall is under 30 days in total.
- **dYdX PASS** with K = 100 (one $15K subaccount, tier $10K–100K):
  - capped S5 × 0.71 (R10's real-fill share) ≥ **$10,000/yr**;
  - and capped ≥ 75% of uncapped.
  - K = 10 is reported for information (what a pot under $10K would get).
- **Paradex PASS:**
  - peak orders per market per day ≤ 100;
  - total orders per day ≤ 800 × 60;
  - this is a desk check, but the counts are printed.

```
uv run python -m scripts.batch_r12_20261129 | tee docs/jx_runs/batch_r12_20261129.txt
```

## Result (2026-11-29; `docs/jx_runs/batch_r12_20261129.txt`, re-run identical)
- **Hyperliquid: PASS.**
  - Orders per day: median 303, maximum 377, against the 1,000 open-order limit, which never binds.
  - Action budget (stress model): about 108K actions/yr against about $1.31M traded/yr, so it is never exceeded.
  - Only 3.3% of harsh fills are under $10.
  - S5 $15.1K/yr, unchanged by the limits.
- **dYdX (one $15K subaccount, 100 stateful orders): FAIL.**
  - The strategy needs a median of 358 orders per day (maximum 487), so the 100-order cap binds on 92% of days.
  - Capped S5 is $14.5K/yr, **52%** of the uncapped $27.7K. The uncapped figure runs through the same filter and is $27,742 by the
    direct check.
  - Scaled by R10's real-fill share this is $10.3K/yr. That clears the $10K bar but misses the 75% retention bar.
  - At 10 orders (net collateral under $10K) it is $1.3K/yr, which is useless.
  - 29% of harsh fills are under $10: dYdX has many very thin markets.
- **Paradex: PASS (desk).** At most 49 markets per day with one order each, against limits of 100 per market and 800 requests per second.

**Post-hoc information (not a pass):**
- Same priority rule at larger caps: 200 orders gives $19.8K/yr S5 (71%); 300 orders gives $22.6K/yr (81%).
- Every subaccount is checked against the tiers separately, so 300 slots would need three subaccounts each holding ≥ $10K net collateral
  (about $30K on dYdX).
- Short-term orders (not tier-limited, re-placed every ~20 blocks) are another route. Their block rate limits are not verified yet.
- Any of these would need a new pre-registration.

**Mechanical fix:** `tools/wick529/planner.py` now:
- caps dYdX at `--dydx-max-orders` (default 100), keeping whole coins by previous-day USD volume;
- drops orders under $10 on both venues.
Test: `test_cap_orders_keeps_whole_coins_by_volume`.

**Consequence:** dYdX #529 on a $15K pot is about **$10K/yr** after the order limit and real-fill share, not $19.6K. Hyperliquid remains the
main venue. A dYdX-only plan (the venue not on the SC list) needs about $30K across three subaccounts, or a short-term-order bot,
to reach about $16K/yr (that is $22.6K × 0.71).
