# PREREG Batch NF51 #784–#786 (2026-11-30): structural edges in prediction markets (analysis only)

**Legal note (Jx decides):**
- Malaysia has no ruling on prediction markets. Polymarket is not blocked there, but the 1953 Betting / Common Gaming Houses Acts
  may cover it (untested). Singapore and Thailand block it.
- This batch only **analyses public data**. Whether to trade is Jx's call. Kalshi is a US-regulated exchange; whether Malaysian
  residents may use it is also checked in Stage 0.

**Ideas** (structural, someone else pays):

| # | Idea | Who pays | Rule |
|---|---|---|---|
| 784 | **Favourite–longshot bias** | longshot buyers overpay for lottery-like contracts | Buy the side priced **≥ $0.90** at the close **7 days** before the market's close; hold to settlement |
| 785 | **Near-expiry favourite** | the same, at the last day | Buy the side priced **≥ $0.90** at the close **1 day** before the market's close; hold to settlement |
| 786 | **Longshot sale on the deep tail** | the same | Buy the side priced **≥ $0.97** at 7 days (the most extreme longshots, ≤ 3c, sold) |

**Data:** Kalshi public API (no key).
- Settled markets with their result; daily candlesticks (`period_interval=1440`) from the live or historical route.
- **Polymarket's gamma / clob read API** is probed too; used only if it answers GitHub's servers.

**Universe:** settled binary markets with ≥ 3 daily candles before the close, a daily volume > 0 on the entry day, and an entry price
from the candle's close (yes_bid/yes_ask midpoint if present, else last price).

**Costs:** Kalshi's taker fee ≈ 0.07 × p × (1 − p) per contract, plus a half-spread of 1 cent per contract (harsh case: 2 cents).

**Return:** per $1 staked = (payout − price − fee − half-spread) / (price + fee + half-spread).

**Stages:**
- **Stage 1 (kill-only):** markets that closed before 2025-01-01. KILL if n ≥ 30 and the mean return ≤ 0.
- **Stage 2:** 2025-01-01 → latest.
- **PASS** needs all of:
  - n ≥ 100;
  - mean ≥ +0.5% per position (harsh costs);
  - t ≥ 2;
  - positive in each event category with ≥ 30 trades (Kalshi `category`);
  - the worst single loss (a favourite failing) does not take the cumulative return below zero once the 3 best categories are
    removed. This is a tail check: favourites lose 100% when they fail.
- **Capacity** (reported): the median daily dollar volume on entry days.

## Stage 0 result and addendum 1 (2026-11-30; `data/public/batchnf51_probe.json`; no prices analysed)
**Both read APIs answer GitHub's servers:**
- Kalshi: settled markets, series and cutoff; the historical candle route returned 404 for the probe ticker.
- **Polymarket:** `gamma-api` markets and `clob` prices-history.

**Primary data switches to Polymarket,** because it is the venue relevant to Jx (Kalshi is a US-regulated exchange, and its
eligibility page does not mention Malaysia). Kalshi stays a secondary check if time allows.

**Polymarket universe:**
- Closed binary markets from gamma (`closed=true`), ordered by volume, with **volume ≥ $100,000**.
- Daily price history of the first outcome token (`prices-history`, fidelity 1 day).
- Result = the final `outcomePrices` (1 or 0). Markets not resolving cleanly to 1/0 are excluded.

**Early-resolution trap (fixed before data):**
- Markets often resolve before their end date; "by date X" markets resolve YES early.
- Entry is therefore measured **from the last price point** (the actual end of trading), not from `endDate`. Measuring from
  `endDate` would silently drop early YES resolutions.
- #784 and #786 enter at the last point − 7 days; #785 at the last point − 1 day.

**Costs:** Polymarket charges no trading fee on most markets. Use a half-spread of **1 cent** (harsh case: **2 cents**) plus
0.1% slippage.

**Category:** gamma's `category` or the first tag. The rest of the rule and the bars are unchanged.

## Addendum 2 (2026-11-30, after the first fetch, before any scoring)
- **Pagination:** gamma ignored `order=volumeNum`, so the job's "stop at the first market under $100K" ended after one page (500
  markets). Fix: page through **all** closed markets (until an empty page, up to offset 300,000), keeping those with volume ≥ $100K.
- **Category:** gamma's `category` is missing for almost all markets. Fallback, applied in this order (case-insensitive keywords in
  the question):
  - **crypto:** bitcoin, btc, ethereum, eth, solana, sol, xrp, doge, crypto, token, coin;
  - **sports:** vs, vs., nba, nfl, nhl, mlb, ufc, premier league, champions league, match, game, win the, grand prix, open;
  - **politics:** election, president, trump, biden, harris, senate, congress, governor, prime minister, parliament, vote, poll;
  - **macro:** fed, rate, inflation, cpi, gdp, recession, unemployment;
  - **other:** everything else.
- The rule and the bars are unchanged.
- **Order fix (still before scoring):** classes are tried in the order **crypto, politics, macro, sports**, so that "Will X win the election?" is politics, not sports.

## Addendum 3 (2026-11-30, before any scoring): fetch method from the gamma diagnostic (`data/public/batchnf51_gamma_diag.json`)
- **Limits:** gamma returns at most **100** rows per request and refuses `offset` ≥ ~2,000 (HTTP 422). Server-side `volume_num_min`,
  `end_date_min` and `end_date_max` work.
- **Market list:** queried in **weekly end-date windows**, 2022-11-01 → 2026-11-30, with `volume_num_min=100000`, offsets 0..1,900 per
  window.
- **Price histories** are fetched in **resumable runs:** each run skips markets already fetched, and the job is re-triggered until all
  are done. This is a data-collection method only; the universe definition (closed, binary, volume ≥ $100K) is unchanged.

## Result (2026-11-30; `docs/jx_runs/batch_nf51_20261130.txt`, re-run identical): **all three KILLED at Stage 1**
**Data:** 105,315 closed binary Polymarket markets with volume ≥ $100K.
- Histories were fetched in end-date order. The first 17,393 cover every market with an end date before 2025, so **Stage 1 is
  complete**.
- Small gap: markets with a 2025+ end date that stopped trading early, before 2025, may be missing from Stage 1.
- Stage 2 is only partly fetched and **is not judged** (its printed lines are partial).

| # | Stage 1 harsh | Win rate at the average price | Verdict |
|---|---|---|---|
| 784 (≥ 0.90, 7 d) | n 1,385, −1.15% (t −2.94) | 97.9% at 0.981 | **KILL** |
| 785 (≥ 0.90, 1 d) | n 1,866, −0.77% (t −2.63) | 98.4% at 0.984 | **KILL** |
| 786 (≥ 0.97, 7 d) | n 1,072, −0.15% (t −0.91) | 99.7% at 0.992 | **KILL** |

- **Reading:** on Polymarket, favourites are **not** underpriced. They win about as often as priced, and the 1–2 cent spread makes
  them lose. Kalshi's documented bias does not carry over.
- **D14 (Kalshi) is not run:** it is moot after Stage 1 kills, and its data needs more endpoint work. Recorded, not hidden.
