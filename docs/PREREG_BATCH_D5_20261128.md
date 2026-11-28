# Batch D5 (durable track, non-prop, #703): #529 wick bids on Malaysian SC-registered spot exchanges — pre-registered 2026-11-28, before any history is fetched

**Why:**
- #529 is durable across three eras (D1, D4), but every venue tested so far is offshore.
- Malaysia's SC-registered exchanges (Luno MY, Tokenize, HATA, MX Global, Sinegy) are **fully legal** for Jx, with thin ringgit books
  and local retail panic, the same payer.
- If #529 pays there at ≥ $1K/yr, it is the cleanest-access version of the edge.

**Stage 0 (data probe, job `ubatchd5`):**
- For each exchange, read its public tickers (pairs), then try known public candle endpoints for daily history:
  - Luno exchange API and chart endpoint;
  - Tokenize, HATA, MX Global and Sinegy kline endpoints.
- Raw first replies go to `batchd5_probe.json`.
- Exchanges whose history cannot be read without an account are **not testable**. **No logins, no API keys** (spending/accounts need
  Jx).
- **Files:** `batchd5_{exchange}_1d.parquet` (coin, t, o, h, l, c, v_quote).

**Rule:** D1's #529 unchanged.
- #389 bid at previous close × 0.85 plus #522 (4σ30, clipped 5–30%, exit next close), on one $15K pot per exchange.
- Fill if the low trades 0.5% through. Size min($1,500, 1% of the day's quote volume converted to USD at that day's USD/MYR = 4.4,
  fixed, approximate).
- **Costs:** each exchange's published taker fee if found, else 0.5% per side (conservative for MY retail exchanges), ×1.5 stress.

**#703 Durability + pass:**
- the whole history pooled: mean ≥ 0.3%, t ≥ 2, ≥ $1,000/yr;
- positive in every calendar year with ≥ 20 fills;
- stale-print check: fills on days with quote volume below USD 5,000 reported separately, and the PASS must hold without them.
- Mechanism already shown elsewhere; this tests venue capacity and access.

**Script/output:** `scripts/batch_d5_20261128.py` → `docs/jx_runs/batch_d5_20261128.txt`, re-run identical.

## Addendum 1 (2026-11-28, after the probe, before any analysis)
- **Luno:**
  - The official candles API needs an account (HTTP 401).
  - The public chart endpoint (`ajax.luno.com/ajax/1/charts_candles`) answers, but returned **weekly** candles (52 MYR pairs, 2019–
    2026): the parameter is `duration`, not `interval`.
  - **Fix:** re-fetch with `duration=86400` (daily).
- **HATA** tickers 404; **Tokenize** and **Sinegy** URL errors; **MX Global** 403. These are **not testable** from GitHub's servers;
  no workaround is used.
- Rules unchanged.

## Addendum 2 (2026-11-28, after the daily re-fetch, before acceptance)
- **First daily run:** 52 MYR pairs, 49,433 days.
  - **Volume is "0" on every chart candle:** the public chart endpoint does not report volume.
  - Histories look truncated (XBTMYR ends 2021-09), apparently a per-request cap.
  - As registered, the pooled result was +5.32%/fill (t 17.2), positive in every year 2019–2026. But **$0/yr and no fills pass the
    ≥ $5K-volume stale check, so the registered verdict is FAIL / not measurable.**
- **Fix:**
  1. Page each pair forward from 2019 until no new candles arrive.
  2. Save the full ticker file. Current `rolling_24_hour_volume` is the **only public volume figure**.
- **Capacity estimate (descriptive, not a PASS route):** size per fill = min($1,500, 1% of the pair's *current* 24h MYR volume ÷ 4.4).
  Reported as an estimated $/yr ceiling. Historical volume is unknown, so the registered stale-print check **cannot** be done from
  free data.
- **If the estimate is ≥ $1K/yr**, the next step is a live paper log on Luno (radar), which records real 24h volume at each fill.
- Verdict rules unchanged.
