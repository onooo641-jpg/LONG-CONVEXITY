# Batch NF40 (#724–#727): passive market-making economics on zero- and low-fee retail perp venues — pre-registered 2026-11-28, before any data is fetched

**Why:**
- #322 (2026-11-22) tested resting quotes on **dYdX only** and found a flow-weighted maker edge of −6.95 bps.
- Newer venues differ structurally. **Paradex** and **Lighter** charge retail **zero fees**; Extended and Pacifica charge low fees.
  Their flow is retail-heavy, and uninformed retail takers are what make passive quoting pay.
- If makers' average **markout** (what a resting order earns from the spread minus the price move against it after the fill) is
  clearly positive there, a small quoting bot is a structural, capacity-capped edge: the spread is paid by retail takers.
- Not tested before except #322 (dYdX).

**Data (job `ubatchnf40`, GitHub Actions; endpoints unverified, first replies saved to `batchnf40_probe.json`):**
- For each venue's **10 highest-volume markets**, the job polls public recent trades every 15 s for **40 minutes** and deduplicates
  by trade id: time (ms), price, size, taker side.
  - Paradex: its history endpoint is paginated back **72 hours**.
- **Venues:**
  - **#724 Paradex** (`api.prod.paradex.trade/v1/trades`);
  - **#725 Lighter** (`mainnet.zklighter.elliot.ai/api/v1/recentTrades`);
  - **#726 Extended** (`api.starknet.extended.exchange/api/v1/info/{market}/trades`);
  - **#727 Pacifica** (`api.pacifica.fi/api/v1/trades`).
  - Hyperliquid (`recentTrades`) is collected the same way as a **benchmark only** (not a test).
- 24 h volume per market from each venue's summary/ticker endpoint, for capacity.
- A parse or unit fix may be added by addendum before analysis.

**Measures (per venue):**
- **Maker markout** of each trade (bps) = −s × (mid60 / p − 1), where s = +1 for a taker buy.
  - mid60 = the average of the last taker-buy price and the last taker-sell price in (t, t + 60 s]; if one side is missing, the last
    trade price in that window; trades with no later trade within 60 s are dropped.
- **Net** = notional-weighted mean markout − maker fee − 0.5 × taker fee. The last term assumes half the inventory is unwound by a
  taker order.
- **Fees (retail, as published; unverified):** Paradex 0 / 0, Lighter 0 / 0, Extended 0 / 2.5 bps, Pacifica 1.5 / 4 bps, HL
  1.5 / 4.5 bps.
- **Capacity** = net × 2% of the venue's 24 h volume (in these markets) × 365.
- Also reported separately: BTC/ETH vs the other markets, and markouts at 10 s and 300 s.

**Stage 1 (pilot, kill only), per venue:**
- **KILL** if the 60 s net ≤ 0, **or** capacity < **$1,000/yr**, or fewer than 2,000 trades were captured.
- **No PASS from the pilot.** Survivors go to a Stage 2 forward log (radar) with a stricter adverse-selection model: only trades that
  print at or through the prevailing best price are counted as fills for a quote.
- **Known optimism:** a new quoter is not first in the queue and gets filled more often when price runs through it. A pilot survival
  is therefore an upper bound.

**Script/output:** `scripts/batch_nf40_20261128.py` → `docs/jx_runs/batch_nf40_20261128.txt`, re-run identical.
