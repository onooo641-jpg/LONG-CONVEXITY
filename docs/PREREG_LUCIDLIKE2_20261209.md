# PREREG LUCIDLIKE2 (2026-12-09): find a futures firm whose loss limit ignores open P&L

## Why
- Goat was the only Lucid-like firm found. Jx checked Goat's checkout: Malaysia is restricted.
- LUCIDLIKE part A: the loss limit ignoring open P&L is about 85% of Lucid's edge.

## Stage 0: a firm survives only if all of these hold
1. Its own pages say an intraday dip below the floor is no breach, i.e. the breach is judged on closing balance.
2. Bots allowed, for W (Jx's settings on the friend's code) or the session streams.
3. Malaysia not restricted on its own list. Unreadable: priced as allowed and marked risk.
4. Reachable without a VPN, with a platform our bridge can drive (NinjaTrader/CrossTrade, Tradovate or TopstepX-like API).

## Data
- Breach-basis tables and new names from directories (cryptoslate, aurafy, thepropfirmguide, damnpropfirms,
  tradersunion, Tradovate's prop list, pipback).
- Official pages for Atlas Funded Futures and Hydra Futures.
- All fetched via `scripts/prop7_render.py` (GitHub Actions; public pages only, no login, no geoblock workaround).
- Directory claims only pick names. The verdict on criterion 1 needs the firm's own wording.

## Pricing
- Survivors get:
  - a 22-category register entry, written BEFORE pricing;
  - an addendum pushed before the run;
  - the FIRMFIT method (Z, W, Session × $900/$1,300, the firm's cap or 5 accounts, worse of on-time and 1-min-late,
    choice on 2021–23).
- Pass: 2021–23 ≥ $0, 2024–26 ≥ $3,000/yr, cash ≤ $15K. Coin flip on 1 account. Re-run identical.
- Decision times as FIRMFIT.

## Records
- Ledger, CANDIDATES and NOTES_JX rows; the Stage 0 table goes here.
