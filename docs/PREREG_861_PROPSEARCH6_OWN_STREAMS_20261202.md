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

## Stage 0 result, part 1 (2026-12-02; `data/public/prop7_render*.json.gz`, official pages)
| Firm | Stage 0 | Deciding wording / reason |
|---|---|---|
| Purdia Capital | **KILL (2)** | purdia.com/terms: "Semi-automated trading tools may be allowed when traders maintain active oversight … **Fully automated trading is strictly prohibited.** This includes unattended systems … set-and-forget systems". |
| Phidias | **KILL (2)** | Malaysia not on its restricted list (phidiaspropfirm.com/rules), but its help centre allows only semi-automated trading with active human management (radar crawl, `PREREG_RADAR_20261121`); no full-automation permission on the rendered pages. |
| NexGen ProTrader | **KILL (4)** | No working official site (certificate invalid / domain not resolving). |
| The5ers Futures | unresolved | No restriction on Malaysia beyond sanctions. Commission **$2.50/side on micros** (5× Lucid's $0.50; FAQ 2026). Bans "EA from a third party" and bulk automatic orders that show "a trader is not behind the strategy". Own-bot policy and platform not stated. Third-party: max 2 × 50K accounts. Support question needed before anything else. |
| Leeloo Trading | unresolved | Rithmic platform; cross-trader copying banned; Malaysia and bot policy not on the rendered pages. |
| Savius, Swiss Firmup | unresolved | Official sites return 403 to the automated browser (recorded; not worked around). |
| Hola Prime Futures, Apex | retry | HTTP 429 / timeouts; re-rendered with 12 s pacing. |

Alert-assisted (semi-automated) use was modelled before for FuturesElite (#206/#251). It needs Jx at the screen for
each signal and is not part of this own-bot search.

## Stage 0 result, part 2 (2026-12-02)
- **Apex:** its official pages return 403 to the automated browser (not worked around). Third-party guides mostly report
  that fully automated trading is banned on funded PA/Live accounts (semi-automated with active monitoring only; vendor
  sites disagree). **Unresolved, likely KILL (2).**
- **Hola Prime Futures:** HTTP 429 on every page even at 12 s pacing (blocking automated browsers; not worked around).
  No official bot or Malaysia policy found via search. **Unresolved.**

## Verdict of #861 Stage 0
- **No firm passes Stage 0 on official pages.**
- Killed: Purdia (full automation banned), Phidias (semi-automated only), NexGen (no working site).
- Unresolved, needing a manual read of their own pages or one support email each (bot policy for one's own fully
  automated strategy, Malaysia, NinjaTrader/ProjectX, account cap):
  - **Leeloo**;
  - **Savius**;
  - **Swiss Firmup**;
  - **Hola Prime Futures**;
  - **The5ers Futures**: commission $2.50/side on micros already makes it unlikely;
  - **Apex**: likely banned on funded accounts.
- The directory sweep found no other new futures firm open to Malaysia with bots allowed: Prop Firm Match's list is 6
  firms, all already in the repo.
