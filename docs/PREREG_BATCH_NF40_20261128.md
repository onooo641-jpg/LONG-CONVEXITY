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

## Stage 1 result (2026-11-28; `docs/jx_runs/batch_nf40_20261128.txt`, re-run identical)

| # | Venue | Captured | 60 s maker markout | Net after fees | Verdict |
|---|---|---|---|---|---|
| 724 | Paradex | 0 (trades endpoint returned 400) | — | — | not testable as fetched |
| 725 | **Lighter** | 20,521 trades, 0.9 h | **+0.41 bps** (BTC/ETH +0.46; other markets −0.03) | +0.41 bps (zero fees) | **SURVIVES by rule** (capacity upper bound $309K/yr at a 2% share) |
| 726 | Extended | 0 (trades endpoint returned 404) | — | — | not testable as fetched |
| 727 | Pacifica | 3,496 rows | ≈ 0.00 bps | −3.50 bps | **invalid capture:** the feed returns both the taker and the maker event of each fill with opposite sides, and the event type was not saved, so markouts cancel. Not a valid kill. |
| bench | Hyperliquid | 7,746 trades | +0.54 bps (300 s +2.36) | −3.21 bps after fees | benchmark |

**Honest reading of Lighter's survival:**
- +0.41 bps is about **half of BTC's one-tick spread**, which is what any maker earns *if filled at the front of the queue*. It
  comes entirely from BTC/ETH. Other markets are −0.03 bps.
- In BTC/ETH the front of the queue belongs to professional market makers. A retail quoter is filled mostly when price runs through
  it, which is the adverse selection the pilot does not model.
- Lighter's standard (zero-fee) accounts are reported to carry an order-latency speed bump. That is third-party and unverified, and
  it would worsen fills further.
- **Lighter's top-10 included stock and gold perps** (NVDA, SPY, XAU). Jx excludes stock-anchored markets.
- The window is 0.9 h.

## Addendum 1 (2026-11-28, after Stage 1): Stage 2 capture and rule
- **Data (job `ubatchnf40s2`):** 3 sessions on different days (2026-11-28, 11-30, 12-02), 60 minutes each, **crypto markets only**
  (stock, index and commodity perps dropped).
- **Fixed endpoints:**
  - Paradex: recent trades without date parameters;
  - Extended: `/api/v1/info/markets/{market}/trades`;
  - Pacifica: only `fulfill_taker` events, event type saved;
  - Lighter: as before.
- **Same markout measure.**
- **Stage 2 PASS (per venue):** all of
  - net ≥ **+0.5 bps on markets other than BTC/ETH** (where a small quoter can plausibly hold queue position) in **all 3
    sessions**;
  - ≥ 1,000 such trades per session;
  - capacity at a **0.5% share** of those markets' volume ≥ $1,000/yr.
- **Bias note:** this criterion is stricter than Stage 1 and was written after seeing Lighter's other-market figure (−0.03 bps). It
  can only kill, never rescue, which the staged-test rule allows.
- **Output:** `scripts/batch_nf40_20261128.py --s2` → `docs/jx_runs/batch_nf40s2_20261128.txt` after the third session.

## Stage 2 interim, session 1 of 3 (2026-11-28; `docs/jx_runs/batch_nf40s2_interim1_20261128.txt`; no verdict until 3 sessions)

| Venue | Trades (non-BTC/ETH) | 60 s markout: all / BTC-ETH / other | Other net | Session bar |
|---|---|---|---|---|
| Paradex | 434 (339) | −7.98 / −6.06 / −9.28 bps | −9.28 bps | fails |
| **Lighter** | 25,466 (9,605) | +0.39 / +0.27 / **+1.02 bps** | **+1.02 bps** (zero fees) | **ok**: capacity about $19.8K/yr at a 0.5% share |
| Extended | 1,365 (945) | −0.49 / −1.55 / +0.49 bps | −0.76 bps after half the taker fee | fails |
| Pacifica | 2,400 (1,842) | +0.37 / +0.31 / +0.76 bps | −2.74 bps after fees | fails |

**Mechanical notes:**
- More stock and pre-IPO perps slipped past the session-1 crypto filter: SPCX and ANT on Lighter, SKHYNIX on Pacifica. They are
  added to the exclusion list. Scoring excludes them for every session, and the job excludes them from session 2 on.
- Pacifica's `volume_24h` was multiplied by its mark price, so its capacity figure is in wrong units. Its net is negative either
  way.

**Reading so far:** only Lighter's zero-fee, non-major crypto markets show a positive maker markout (+1 bps) without stock perps.
The upper-bound caveats of Stage 1 still apply: queue position and adverse selection, plus Lighter's standard-account latency.
Sessions 2 (2026-11-30) and 3 (2026-12-02) decide.

## Note (2026-11-28): points are upside only
- If NF40 Stage 2 passes (passive quoting roughly free or better), any live points programme on that venue adds to it. NF25 measured
  Lighter at about $590 per $1M of volume and Paradex at about $25–100.
- Points are not counted in any verdict, because the yields decay programme by programme (NF25).
- Self-trading or wash volume to farm points stays excluded.

## Stage 2 result (2026-12-01, after session 2; `docs/jx_runs/batch_nf40s2_interim2_20261201.txt`): FAIL for every venue
- **Lighter:** non-BTC/ETH net +1.02 bps on 11-28, then **−0.74 bps** on 11-30 (13,798 trades). The pass needs ≥ +0.5 bps in
  all 3 sessions, so it cannot pass.
- **Paradex** −0.68 bps, **Extended** −2.83 bps, **Pacifica** −2.37 bps on 11-30. Each also failed session 1.
- **Verdict: #724–#727 FAIL at Stage 2.**
  - Session 3 (12-02) cannot change it. It is still captured for the record and will be added when it lands.
  - Stopping early here is a kill, which the staged-test rule allows.
- Reading: passive quoting on these zero-fee venues has no measurable edge across days. Session 1's +1 bps was noise, or a
  one-day regime.
