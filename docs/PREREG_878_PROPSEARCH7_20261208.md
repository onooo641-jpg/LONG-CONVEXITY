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

## Stage 0 result, part 1 (2026-12-08)
Official pages in `data/public/prop7_render_savius_ticktick_oneup_uprofit_tradersyard_earn2trade_aquafutures_saviusllc_tradovateprop.json.gz`.

| Firm | Stage 0 | Deciding wording / reason |
|---|---|---|
| **AquaFutures** | **KILL (2)** | Help centre article 15863742, "Prohibited Trading Strategies": "The use of fully automated systems, unattended algorithms, trading bots ... is strictly prohibited across all AquaFutures account types." Semi-automated only with the trader present. (Malaysia is not on its restricted list.) |
| **Uprofit** | **KILL (3)** | Its help centre lists only TradingView and Tradoverse connection guides, so no NinjaTrader/CrossTrade or ProjectX path. Its terms also ban "simultaneously placing opposing or identical trades between separate accounts" and automated software "to ... gain unfair advantages". (Malaysia is not on its restricted list.) |
| **Earn2Trade** | unresolved, likely KILL | Article 12034590: "copy-trading and batch execution across multiple accounts is not permitted ... All trading must be your own". The prohibited-conduct article was not captured, so there is no explicit bot clause. Eligibility: non-US traders OK except sanctioned countries. Platforms: NinjaTrader/Tradovate/Rithmic. A bot driving several accounts at once risks "batch execution". Support question. |
| **OneUp Trader** | unresolved | The funded rules (article 372) have no automation clause. Copying across one's own accounts is allowed. Group trading is banned. Max 3 funded. News: flat before and during major releases. A weekly trade-count minimum of 50% of the evaluation average. 15-day positive-P&L checks during a 90-day probation. Monthly subscription ($75/mo plus $75 activation at 50K). Malaysia is not mentioned. NinjaTrader is the preferred platform (Rithmic). Support question on bots and Malaysia. The news-flat and subscription rules resemble the subscription firms that lost before (#54–#56); not a verdict. |
| **TradersYard Futures** | unresolved | Malaysia eligible, but funded allocation is capped at **$100,000** (two 50K accounts). The terms ban VPS use "to mask identity" (Jx's own PC is fine), copying external signals and cross-account hedging. News trading and overnight holds are not allowed. No bot clause and no platform found (own web platform; its NinjaTrader/Tradovate support is not stated). Support question. |
| Savius (saviusllc.com) | unresolved | Bot-check page (HTTP 202); not worked around. |
| TickTickTrader | retry | Timeouts (addendum A). |

Tradovate Prop directory: 29 firms. 26 already have repo verdicts; 3 are new (addendum A).

## Stage 0 result, part 2 (2026-12-08; `data/public/prop7_render_ticktick_emergeprofit_lifeup_tx3.json.gz`)
| Firm | Stage 0 | Deciding wording / reason |
|---|---|---|
| **TX3 Futures** | **KILL (2)** | tx3futures.com/en/terms: users may not, "without express written permission, ... collude, copy-trade, use bots or automated scripts ...". (Restricted: Israel, New Zealand, Iran, North Korea, Russia; Malaysia not named.) |
| **LifeUpTrading** (Korea) | unresolved | guide.lifeuptrading.com "General rules" 1.7 bans "비인가 프로그램 사용: 라이프업 및 닌자트레이더로부터 허가받지 않은 외부 프로그램" (external programs not authorised by LifeUp and NinjaTrader), HFT scalping programs, coordinated trading with other users, and opposite positions across accounts (≥ 6 s overlap = account failed). Copy trading across own accounts is offered free; max 5 reward accounts. Payouts in KRW. The country page ("서비스 금지 국가") was not captured. A CrossTrade bridge is an external program, so permission is needed. Support question. |
| TickTickTrader | unresolved | HTTP 403 on every page with `wait:dom` (blocks automated browsers; not worked around). |
| EmergeProfit | unresolved | HTTP 403 (blocks automated browsers; not worked around). |

## Conclusion (2026-12-08)
**No firm passes Stage 0, so nothing goes to pricing.**
- **KILL:** AquaFutures, Uprofit, TX3 Futures.
- **Unresolved (support questions in `docs/SUPPORT_QUESTIONS_20261201.md`):** Earn2Trade, OneUp Trader, TradersYard,
  LifeUpTrading, TickTickTrader, EmergeProfit, Savius.

With #861's six unresolved firms, these are the only futures prop firms left without a verdict. Every firm on Tradovate
Prop's 29-firm directory and Prop Firm Match's Malaysia + algo list now has one or is waiting on support.

## Addendum B (2026-12-08): Jx's outside research checked against official pages and search
| Firm | Outside claim | Checked | Status |
|---|---|---|---|
| Lucid | "deducts profits on trades closed under 3 minutes" | **Wrong.** Official 11404742: flagged only if > 50% of profits come from trades held ≤ 5 s. 11404728: "Automated trading systems and trade copiers are permitted". | in plan |
| Topstep | bots need written approval | **Overstated.** Official 11187768 (TopstepX API access): own custom bots allowed, from your own device (no VPS/VPN/remote). The open question remains T1 (the friend's code). | in plan |
| Hola Prime Futures | bots banned on futures | **Confirmed (official)**, holaprime.com/futures/prohibited-trading-practices: "not allowed to employ any kind of semi or fully automated trading like Bots, AI, etc. on all accounts". | **KILL (2)** |
| The5ers Futures | "allowed with rules" | **Wrong for futures (official)**, futures FAQ "Is ... algorithmic trading ... allowed?": "No ... strictly forbidden". Terms: own automated software needs written approval. | **KILL (2)** unless written approval |
| Leeloo | full automation banned | Third-party only (Propvator, TradingFunder); not on official pages we could read. | likely KILL; email optional |
| Savius | bots/EAs banned | Third-party only (Propvator): third-party bots banned except platform-standard tools. | likely KILL; email optional |
| EmergeProfit | bots OK, up to 4 accounts, own copying OK | **Conflicts** with third-party listings (EA/bots and copy trading prohibited; 3 live accounts). Site blocks automated reads. | likely KILL; email |
| TickTickTrader | bots and copying explicitly banned | Not found anywhere. Propvator says the automation policy is unpublished. | unresolved; email |
| Earn2Trade | NinjaTrader via Tradovate only, copiers banned | Consistent: copier ban official (12034590); Rithmic-NinjaTrader access ended 30 Jun 2026 (third-party). | unresolved; email |
| OneUp | conflicting bot rules, max 3 funded, < 10 s banned | Consistent with official article 372 (no automation clause). | unresolved; email |
| Swiss Firmup | dedicated "$5,000 Algo account" | **Not found** in any source. Funded accounts are real brokerage accounts (Sweet Futures / Dorman, third-party). | unresolved; email |
| TradersYard | proprietary platform | Consistent with its own help centre (web/mobile platform). NinjaTrader not stated. | unresolved; email |
| LifeUp | NinjaTrader via Tradovate, Malaysia unknown | Consistent. Official rule 1.7 bans external programs not authorised by LifeUp/NinjaTrader. | unresolved; email |

## Addendum (2026-12-09): Uprofit re-checked (Jx: firms killed for the platform come back if another service works)

Stored official pages (`prop7_render_savius_..._tradovateprop.json.gz`, help article 38280308499604 "Trading Best
Practices Guide"): "use only platforms, connections, and tools authorized by UProfit. Automated systems, bots,
algorithms, or artificial intelligence tools that place or manage orders require written authorization from UProfit";
copying only through UProfit's built-in tool, no third-party copiers. Platforms are TradingView and Tradoverse only, so
running the bot needs both written bot authorization and an order connection UProfit has not authorized (TradingView has
no native automated order path into a prop account without a third-party bridge). Also: max 3 Virtual Live accounts,
then one Funded Live account; monthly subscriptions. **KILL stands** (no permitted way to run a bot without written
permission for two things; not priced).
