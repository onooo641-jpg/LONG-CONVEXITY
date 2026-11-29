# PREREG Batch NF49 #779 (2026-11-29): #529 on Drift and edgeX (liquidation-engine perp venues never tested)

**Why** (`docs/REEVALUATION_20261129.md`):
- #529 works where the forced seller is a liquidation engine.
- Drift (Solana) and edgeX are order-book perp venues with liquidation engines. Neither has been tested, for lack of data (NF14).
- Lighter is excluded: its candle API refuses GitHub's US servers (HTTP 403), and we do not work around geoblocks.

**Stage 0 (probe job `unf49probe`), before any price is read:**
- (a) Do public daily candles exist with the full history?
- (b) What do the terms say about restricted jurisdictions, including Malaysia?
- (c) Are bots allowed (public API)?

A venue fails Stage 0 if it has no usable history or if its terms exclude Malaysia.

**Rule:** if Stage 0 passes, the same as R9's #529 venue test (`scripts/batch_r9_20261129.py` `f529`):
- **Costs:** (0.02%, 0.05%) per side;
- **Harsh case:** 2% through, costs × 3.
- $15K pot, per-fill cap $1,500, 1% of volume.

**Stages:**
- **Stage 1:** the first half of each venue's history (kill-only: harsh mean ≤ 0 with n ≥ 30).
- **Stage 2:** the second half.
- **PASS** needs all of:
  - n ≥ 30;
  - harsh mean ≥ +0.3%;
  - t ≥ 2;
  - ≥ $3,000/yr;
  - positive without the best day;
  - harsh ≥ 50% of base (R9's robustness bar).
- A pass goes to a forward log (N18) and a minute-level check before money.

## Stage 0 result (2026-11-29; `data/public/batchnf49_probe.json`)
- **Drift: fails Stage 0 (no data access).**
  - `data.api.drift.trade` did not answer from GitHub's servers (URLError on every endpoint).
  - Its terms restrict US persons, FATF high-risk or monitored jurisdictions and sanctioned countries; Malaysia is not named.
  - Not testable now. No workaround through other hosts.
- **edgeX:** the probe's contract-list path returned the website, so no contract IDs were found.
  - The documented endpoint is `/api/v1/public/quote/getKline`, with numeric IDs (10000001 = BTC, per edgeX's docs).
  - Re-fetched by scanning IDs (job `unf49edgex`), together with the terms text.
  - Data-format fix only; the rule is unchanged.

## Result (2026-11-29): **NOT TESTABLE (data access)**: no verdict on the edge itself
- **Drift:** the data host does not answer from GitHub's servers.
- **edgeX:** the documented kline endpoint, scanned over contract IDs 10000001 onward, returned no candles. The host serves the web
  app instead of JSON to GitHub's servers. Its terms page is also script-rendered, so the restricted-country list could not be read.
- **Neither venue can be tested or confirmed for Malaysia from here.** No workaround tried. Both can be revisited if a public
  history file appears (radar).
