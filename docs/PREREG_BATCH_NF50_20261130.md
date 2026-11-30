# PREREG Batch NF50 #782 (2026-11-30): #529 on centralized perp venues with liquidation engines (Kraken Futures, BitMEX, Bitfinex, WOO X)

**Why** (`docs/REEVALUATION_20261129.md` §4.5): #529 works where a **liquidation engine** is the forced seller. The remaining untested
venues with liquidation engines **and** free daily price data are centralized: Kraken Futures, BitMEX, Bitfinex derivatives, WOO X.

**Stage 0 (desk, job `unf50probe`, before any price is analysed).** A venue is dropped unless all of these hold:
- (a) **Not on the SC Malaysia Investor Alert List.** Checked against the full OpenSanctions mirror `my_investor_alert_list`
  (names matched case-insensitively).
- (b) **Its terms do not list Malaysia** as a restricted country (terms text searched for "Malaysia").
- (c) **Public daily OHLCV for its perps** is reachable from GitHub's servers, with ≥ 1 year of history.
- (d) The API allows bots (all four document public trading APIs).

Bybit, OKX, Binance, KuCoin, Bitget, MEXC and Gate are not candidates (closed to Malaysia, or SC enforcement); they are checked in (a)
for the record only.

**Rule (if Stage 0 passes):** #529 exactly as R9 (`f529`), on each venue's USD perps.
- **Costs:** (0.02%, 0.05%) per side. **Harsh case:** 2% through, costs × 3.
- **Window:** each venue's first data .. 2026-10-31.
- **Stage 1** = the first half (kill-only); **Stage 2** = the second half.

**PASS per venue** needs all of:
- harsh Stage 2 n ≥ 30, mean ≥ +0.3%, t ≥ 2, ≥ $3,000/yr, positive without the best day;
- harsh ≥ 50% of base;
- **the HL-confirmed harsh subset** (R15 definition) has n ≥ 30 and mean > 0;
- **durability:** no calendar year with ≥ 20 harsh fills has a mean below −1%.

A pass goes to a forward log and a minute-level check before money.

## Stage 0 result and addendum 1 (2026-11-30; `data/public/batchnf50_probe.json`; no price analysed yet)
- **(a) SC alert list:** 1,930 rows.
  - No hits for BitMEX, Bitfinex, WOO X, Deribit, Coinbase, Bybit, OKX, Gate, Phemex, dYdX or Paradex.
  - Hits for Binance, KuCoin, Bitget, MEXC, BingX and Hyperliquid.
  - **"Global Kraken"** for Kraken.
  - **"Luno Trader", "Luno Gold Trader" and "Luno Malaysia01 (Telegram Group)"** for Luno, which is itself SC-registered.
- **Rule fix (mechanical, before any price analysis):** the Luno hits show the list names **impostor entities** built around real brands.
  - A venue now fails (a) only if the list names its **exact brand or legal entity**: "Kraken" or "Payward" for Kraken, "BitMEX",
    "Bitfinex" or "iFinex", "WOO X" or "WOO".
  - "Global Kraken" is not an exact match, so Kraken **passes (a)**. A separate legal-entity search for "Payward" runs in the next job.
- **(b) Terms:**
  - **Kraken's** legal page and restricted-geographies article do not mention Malaysia → passes.
  - **BitMEX's** terms are script-rendered.
  - **Bitfinex's** terms URL returned 404, and **WOO X's** page is script-rendered. Alternate URLs are fetched next; a venue whose
    restriction list cannot be read stays **unconfirmed** and fails (b).
- **(c) Data:**
  - **BitMEX returns HTTP 403 to GitHub's servers → dropped** (no workaround).
  - Kraken Futures (charts API from 2022), Bitfinex (candles hist) and WOO X (hist kline) all answer.

## Result (2026-11-30; `docs/jx_runs/batch_nf50_20261130.txt`, re-run identical)
**Stage 0b:**
- The SC list has **no exact-name entry** for Kraken, Payward, Bitfinex, iFinex, WOO X or BitMEX.
- **Terms could not be read** for Bitfinex (both URLs 404) or WOO X (403 / script-rendered).
- Under the registered rule, **Bitfinex and WOO X stay "eligibility unconfirmed"**: they cannot be used until Jx confirms at sign-up
  that Malaysia is accepted.

| Venue | Stage 1 harsh | Stage 2 harsh | Stage 2 base | HL-confirmed harsh | Verdict |
|---|---|---|---|---|---|
| Bitfinex (30 perps, 2019–26) | +4.38% (t 4.97) | +7.05% (t 10.72), $5,873/yr | $7,888/yr | n 204, **+3.74%** | **PASS** (statistical) |
| Kraken Futures (194, 2022–26) | +2.56% | +3.15% (t 10.52), $6,956/yr | $17,212/yr | n 1,021, +1.62% | **FAIL**: 2022 below −1% |
| WOO X (221, 2022–26) | +5.01% | +4.90% (t 17.94), **$63,026/yr** | $93,878/yr | n 1,442, **+2.81%** | **PASS** (statistical) |

**Not accepted yet:**
- **WOO X's headline is dominated by fills that cannot be confirmed:** coins not on HL (+5.0%, $66.7K) and venue-only spikes (+14.0%,
  $66.5K). The HL-confirmed fills alone made $12.3K over Stage 2 (about $5K/yr).
- **Bitfinex:** HL-confirmed fills made $7.3K over 3.7 years (about $2K/yr); venue-only fills made $11.0K.
- The NF35 lesson (dYdX and Paradex) applies: **venue-only spikes must be shown to be fillable.**
- **Next:** R16, a minute-level reality check (pre-registered before running), plus Jx's sign-up eligibility check.
