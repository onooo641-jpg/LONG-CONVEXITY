# PREREG #878 (2026-12-08): prop search 7: the last unchecked futures prop firms

**Why.** Jx asked whether Lucid is really the only firm out of hundreds and whether more exist. About 45 firms/products
have a verdict (CANDIDATES #53–#56, #821, #856, #861, #862). This sweep covers the futures firms still without one.

## Firms
- **Never checked:**
  - TickTickTrader;
  - OneUp Trader (lineup changed 16 Sep 2026);
  - Uprofit;
  - TradersYard Futures (new);
  - Earn2Trade, re-check (round 3 recorded "banned" from third-party text only).
- **Unresolved, retried with a corrected official domain:**
  - Savius (saviusllc.com, per its Trustpilot listing);
  - AquaFutures (aquafutures.io and its help centre; earlier: Instant Funding only, manual trading).
- **Directory sweep:** Tradovate Prop's "find a prop firm" list (prop.tradovate.com). Any firm on it with no verdict in the
  repo is added to Stage 0 in an addendum written **before** reading that firm's own pages.
- **Already settled, no new work:**
  - Elite Trader Funding and Take Profit Trader (bots banned);
  - FundingTicks (wound down Jan 2026);
  - FTMO Futures (#53 fail);
  - FundedNext Futures, Tradeify, Goat, MFFU, YLOS (Malaysia restricted).
- **Still waiting on support emails (#861):** Leeloo, Swiss Firmup, Hola Prime, The5ers.

Third-party pre-reads (search snippets, not evidence for a verdict):
- Uprofit reportedly has no API, supports only TradingView/Tradoverse, and bans automated software.
- TickTickTrader reportedly bans copy trading and does not publish its automation policy.
- For OneUp, automation is listed as "conditional".

## Stage 0 (official pages only)
Pages are rendered on GitHub by `scripts/prop7_render.py`:
- firm keys `ticktick oneup uprofit tradersyard earn2trade aquafutures saviusllc tradovateprop`;
- output `data/public/prop7_render_<keys>.json.gz`.

KILL a firm if any of these fails:
1. Malaysia not restricted (residence and payouts);
2. Jx's own fully automated bot allowed on funded accounts (not semi-automated only);
3. an execution path the repo supports: ProjectX (TopstepX-type API), or NinjaTrader/Tradovate via CrossTrade;
4. no ban on the same strategy being traded at another firm or by another person;
5. rules published in enough detail to model.

A firm whose pages block automated browsers, or omit one of 1–4, is **unresolved**. It gets a written support question for
Jx; sites are not worked around.

## Rules gate, then Stage 1
- **Rules gate:** a `backtest/rules_register.py` entry covering all 22 categories, with no unknown
  (`uv run python -m scripts.rule_gate`). Compliance clauses (stacking, rolling, cross-account hedging, IP, news) are read
  first.
- **Stage 1 pricing** uses exactly the #877 Part B book:
  - #829 own streams at $1,300, through entries, `certain_only`, AUDITW C1–C5;
  - 5 accounts, real-time loss limit unless the firm's limit is end-of-day;
  - JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

**PASS** (unchanged from #861, with the cash bar raised by Jx's ~$10K budget decision on 2026-12-08, recorded before this
test):
1. ≥ $5,000/yr JUDGED;
2. HOLDOUT ≥ $3,000/yr;
3. cash ≤ $10,000 for that firm alone.

A pass is information only. It is added to the plan only when it beats the marginal Topstep W account ($3,352 / $2,216,
#877 Part D) on both windows.

## When each input is known
- Firm rules are read from today's pages.
- The book uses only signals known at each bar (#829 replay).
- No firm is selected by its backtest result before the Stage 0 and gate checks.

## Addendum A (2026-12-08, written before reading these firms' pages)
- **Tradovate Prop directory** (29 firms listed) has three firms with no verdict in the repo: **EmergeProfit**
  (emergeprofit.com), **LifeUpTrading** (lifeuptrading.com) and **TX3 Futures** (tx3futures.com). They get the same
  Stage 0.
- **TickTickTrader** timed out on every page with `networkidle`. It is retried with `wait:dom`. This is a page-load
  setting, not a bot-block workaround.
- `firm:saviusllc` also matched the old `savius` key, because the key contains the string. That is harmless:
  saviusllc.com returned HTTP 202 with a 50-character bot-check page, so it is **unresolved** and not worked around.
