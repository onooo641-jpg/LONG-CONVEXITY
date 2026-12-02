# PREREG #861 (2026-12-02): prop search 6: Jx's own streams (#829) at five listed firms never checked

**Why.** Jx asked why only 5 firms remain. Five firms on `docs/radar/prop_firms.csv` have no verdict: their help centres did
not render in earlier passes (NOTES_JX), or only third-party data exists:
- **Purdia Capital** (EOD 50K, $107 promo, copy trading allowed; rules incomplete);
- **The5ers Futures**;
- **Hola Prime Futures**;
- **Phidias**;
- **NexGen ProTrader Funding** (no automation sentence found).

Same method as #860. Nothing is re-optimised.

**Stage 0 (official pages, rendered on GitHub by `scripts/prop7_render.py` into `data/public/prop7_render.json.gz`).**
KILL a firm if any of these fails:
1. Malaysia not restricted;
2. own fully automated bots allowed;
3. an execution path the repo supports: ProjectX, or NinjaTrader via CrossTrade;
4. rules published in enough detail to model.

Then **rules gate:** a register entry covering all 22 categories, with no unknown, before any pricing.

**Stage 1 (pricing):** exactly the #841/#860 method: #829 book, 5 accounts, risk/900 scaling, real-time loss limit,
JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

**PASS:**
1. ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash ≤ $5,000.

**Compliance read first:** account rolling/stacking, cross-firm hedging and copy rules, IP/device, news.

## Addendum A (2026-12-02, before reading any of their pages): firms added from the directory sweep
- **Sweep result** (`data/public/render_prop_directory_my.json.gz`):
  - Prop Firm Match's "Malaysia + EA/algorithmic allowed" futures list has 6 firms, all already in the repo: Lucid,
    Traders Launch, TradeDay, DayTraders, TTP, Topstep.
  - Its Malaysia-restricted list confirms Tradeify, MFFU, FundedNext, Goat and YLOS.
  - DamnPropFirms lists 21 firms accepting Malaysia. New to the repo: **Savius**. Search results also name **Swiss
    Firmup** and **Leeloo Trading**.
  - **Apex Trader Funding** was "unresolved" (bots on funded accounts).
- These four get the same Stage 0 and rules gate as the five above (render job `firm:` selection).
