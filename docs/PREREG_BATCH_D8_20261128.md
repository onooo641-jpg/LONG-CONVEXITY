# Batch D8 (#718–#721, durable track, new mechanism): retail attention (Wikipedia pageviews) and crypto altcoin reversals — pre-registered 2026-11-28, before any pageview data is fetched

**Why:**
- In thin, retail-driven alt markets, sudden public attention brings late buyers who overpay. Neglected coins may be under-owned.
- **Wikipedia pageviews** are a free, daily, **point-in-time** retail-attention series from 2015-07. An article's views exist only
  once it exists, and nothing is chosen in hindsight.
- No earlier test used attention data: CANDIDATES has no pageview, attention or "neglect" rows. This is a new mechanism (not wick
  bids) with ≥ 5 years of data.

**Data:**
- **Job `ubatchd8`:** Wikimedia per-article daily pageviews (en.wikipedia, all-access, user agents), 2015-07-01..2026-11-27.
  - Covers about 70 coin articles. The title for each ticker is fixed in the job **before fetching**.
  - Each title is resolved to its canonical page, and **views of the canonical page and all its redirects are summed**, so renames
    do not create fake spikes.
  - Output: `batchd8_pageviews.parquet` (ticker, day, views) and `batchd8_titles.json`.
- **Prices (existing):**
  - Binance USD-M daily, 2020-01..2023-05 (`uncharted_389_binance_ohlc`);
  - HL daily, 2023-06..2026-10 (`uncharted_385_candles`).
  - Tickers matched by base symbol (1000-/k- prefixes stripped).
- **Point-in-time universe:** a coin is eligible on a day if it has pageviews in the prior 90 days and a perp price that day on that
  era's venue.

**Common:**
- **Hedge:** every single-coin trade is hedged one-for-one with BTC on the same venue (opposite side).
- **Costs per round trip:** Binance 0.05% + 0.05% per leg; HL 0.045% + 0.045% per leg. Two legs. Stress: costs × 1.5.
- **Signals and entry:**
  - Signals use pageviews **through day t**, which are published the next day.
  - **Entry is at the close of t+1**, so there is no look-ahead.
  - **Re-entry:** no new signal for the same coin within 30 days of a previous one.
- **Size:** min($1,500, 1% of the coin's 30-day median daily USD volume), with a $15,000 pot. Funding is not modelled (a limit).
- **Spike:** the 7-day sum of views ≥ 3 × the 7-day-equivalent mean of the prior 90 days (days t−96..t−7), **and** ≥ 2,000 views a
  day on average over those 7 days.

| # | Idea | Rule |
|---|---|---|
| 718 | **Attention-spike short** | on a spike, short the coin (long BTC), hold 14 days |
| 719 | **Crash-attention rebound** | spike **and** the coin's 7-day return to t ≤ −25%: long the coin (short BTC), hold 14 days |
| 720 | **Neglect long/short** | monthly (first trading day): among eligible coins with ≥ $1M median daily volume, compute 30-day views ÷ prior-90-day mean. **Long the 5 lowest, short the 5 highest** (each leg unhedged; the book is market-neutral by construction), hold 1 month. Each leg is a trade, cost 1 leg each. |
| 721 | **Small-cap attention-spike short** | #718 restricted to coins whose 30-day median volume is below that day's eligible-universe median |

**Split:**
- Stage 1 = 2020-01..2021-12 (kill only);
- Stage 2 = 2022-01..2026-10, unseen.

**Stage 1 KILL:** ≥ 20 trades and mean net ≤ 0.

**Stage 2 DURABLE PASS:** all of
- ≥ 30 trades;
- mean net ≥ 0.5% per trade;
- t ≥ 2;
- positive in **every calendar year 2022–2026** that has ≥ 5 trades;
- positive without the 3 best trades;
- positive at costs × 1.5;
- **≥ $1,000/yr** at the registered size.

**Multiple testing:** four tests. Only a pass with Stage 2 t ≥ 2.5 goes to a forward log.

**Script/output:** `scripts/batch_d8_20261128.py` → `docs/jx_runs/batch_d8_20261128.txt`, re-run identical.

## First run (2026-11-28; `docs/jx_runs/batch_d8_20261128.txt`, re-run identical) — 0 of 4 by rule, on a broken universe
- **Mapping failure:** 38 of the 80 hand-chosen article titles do not exist (ATOM, BNB, NEAR, ICP, SUI, ARB, PEPE, HYPE and others),
  so only 42 tickers had pageviews.
- **Results on that universe:**
  - **#718 attention-spike short:** Stage 1 −3.60% (17 trades), Stage 2 **+12.52%/trade (t 3.61, 14 trades, 79% win)**, but $544/yr.
    FAIL (n < 30, below $1K/yr).
  - **#719:** 1 trade. FAIL.
  - **#720:** Stage 1 −2.43%. KILL.
  - **#721:** Stage 2 +7.47% (5 trades). FAIL.

## Addendum 1 (2026-11-28, after the first run): objective universe from Wikidata; rules and bars unchanged
- **Why:** the first run tested about half the intended universe because of a mapping error (titles chosen by hand), not a rule
  choice. #718's Stage 2 looks strong but has too few trades.
- **Fix:** the universe is rebuilt objectively, with **no hand selection**. Job `ubatchd8w` runs a Wikidata SPARQL query for every
  item with a **ticker symbol (P249)** and an **English Wikipedia article** that is an instance or subclass of cryptocurrency
  (Q13479982) or cryptocurrency token. Pageviews are fetched as before (canonical + redirects).
  - Tickers that collide (several items, one ticker) keep the item whose article has the most views over 2020–2026.
  - The first run's tickers are kept if Wikidata misses them.
- **Rules, split, costs and pass bars are exactly as registered.** The verdict for #718–#721 is taken from this expanded run, and
  the first run is kept on record.
- **Bias note:** this addendum was written after seeing the first run. Only the universe changes (enlarged objectively); no
  threshold changes.
- **Output:** `batchd8w_pageviews.parquet`; script `scripts/batch_d8_20261128.py --wikidata` →
  `docs/jx_runs/batch_d8w_20261128.txt`.

## Addendum 1 result (2026-11-28; `docs/jx_runs/batch_d8w_20261128.txt`, re-run identical): **0 of 4; D8 closed**
- **The expansion did not work.** The Wikidata query (ticker P249 + English article + cryptocurrency class) returned only **39**
  tickers with pageviews, fewer than the first run's 42. The class filter is too narrow, since most coin items are not typed as
  Q13479982 subclasses. No further universe changes will be made; doing so after two looks would be fishing.
- **#718:** Stage 1 −5.94% (19 trades), Stage 2 +8.38% (t 2.14, 17 trades), $442/yr. FAIL (n < 30, below $1K/yr).
  - Across both universes it is positive in 2022–26 but negative in 2020–21, with very few trades.
- **#719:** 1 trade. **#720:** Stage 2 +1.59% (t 0.87). **#721:** 3 trades. All FAIL.
- **Data note:** #720's Stage 1 sign differs between the two universes (−2.43% vs +2.43%, both 210 trades). It is a fragile signal
  either way, and the verdict is FAIL in both.
- **Conclusion:** Wikipedia attention gives no tradeable, durable edge at the registered size. The attention-spike short is a weak
  2022–26 pattern only.
