# Lucid-like firm candidates for Jx to check (updated 2026-12-16, pass 34)

## Bottom line (2026-12-16 evening)
The whole futures prop market has now been screened: Funded Program Finder's list of 97 futures firms (63 active,
23 closed, 11 not yet open) plus the other directories and 2026 news. **Every active firm already has a verdict. There
are not 7 new high-potential firms; there are none.** The two that looked best this week are gone:
Rev One closed in August 2026 (founder's own post), TradeShield is listed as shut down, and Swiss Firmup's algo account
pays nothing (Jx's own finding).

### Everything that still passes, all firms, our strategies (2024-26 $/yr after all costs)
| Firm | Strategy | $/yr | Cash needed | ROI | Status |
|---|---|---|---|---|---|
| LucidFlex 50K x5 | Z $1,300 | $31,321 | $10,420 | 301% | in the plan |
| Elevate X 50K x5 | Z $1,300 | $21,736 | $32,378 | 67% | PASS (cash is high) |
| TTP 50K x5 | Z $1,300 | $18,808 | $20,296 | 93% | fails the $15K cash bar; SC Malaysia alert list |
| FundedHero Hero X 50K | Jx's session streams | $7,200 | $4,200 | 172% | PASS as-if-allowed (fragile; Jx counts it) |
| Topstep 50K x5 (baseline) | Z $1,300 | $11,679 | $23,929 | 49% | friend not trading there until 2028 |
| TradeDay EOD 50K x5 | Z $900 | $7,208 | $26,112 | 28% (Topstep 25%) | marginal, not recommended |

### Not open yet (watch list; I re-check when they launch)
Certa Futures, EdgeProp, Finotive Futures, FLI Capital, FundYourEdge, Onyx Futures, P1 Futures, QuantGeeks,
Squirrel Futures, TradeFunded, Velocity Funds.

### Open questions only Jx can answer
None left for new firms. (Rev One and Swiss Firmup questions below are void.)

---
## Earlier version (2026-12-16 morning), kept for the record

Search used: ~300-firm directories (PropTraderz "What Prop Firms Allow" and radar, 1PAlgos finder, ThePropFirmGuide),
platform partner lists, new-firm feeds, then each firm's own site. 24 futures names new to the repo were screened today.
Bar: Malaysia not barred, the bot can run (NinjaTrader route, or a platform Z can be rebuilt on), loss limit checked on
closed balance at end of day (the Lucid mechanic), ROI at least Topstep's (49% at $1,300 risk, 25% at $900).

**Only 2 new firms are high-potential. Not 7.** The rest below are weaker or blocked; they are listed so nothing is hidden.
Figures are upper bounds (best reading of every unread rule), Z on 5 accounts unless stated, 2024-26 $/yr after all costs.
None is a pass yet: each still has the open points listed.

| # | Firm | Upper bound (2024-26) | ROI vs Topstep | Source quality | Blocker / open points |
|---|---|---|---|---|---|
| 1 | ~~**Rev One Trading, Flex 50K**~~ **KILLED 2026-12-16: firm closed Aug 2026 (founder's X post 21 Aug; Finance Magnates)** ($125 one-time, funded breach only at 8% = $4,000) | **$38,799/yr** on $13,582 cash | **286%** vs 49% | official site (rules, compare, terms) | (a) platform is BlackArrow only: Z must be rebuilt in its Strategy Builder (no NinjaTrader); (b) Malaysia not named on its banned list; (c) terms ban mirroring/copying across accounts "for unfair advantage"; (d) very young firm (~$12K paid out in total); (e) split set by a behaviour score (modelled 90%). Still 100% ROI if open losses count |
| 2 | ~~**Swiss Firmup, Classic 50K**~~ **OUT: algo account pays nothing (Jx)** ($49 + $99 activation, EOD on realized balance) | $19,901/yr on $19,493 ($900 risk) | 102% vs 25% | third-party only (site returns 403) | (a) platforms are ATAS/DeepCharts/Volfix/TradingView (dxFeed): no NinjaTrader route; what its "$29 Algo account" runs on is unknown; (b) Malaysia not named; (c) all rules unverified |
| 3 | ~~TradeShield EOD 50K~~ **KILLED: shut down** ($164) | $5,151/yr ($900, 3 accounts) | 27% vs 25% (marginal) | 1PAlgos listing only; no official site found | fails if $164 is monthly or the first payout is capped at $1,250. Says NinjaTrader/Tradovate, bots yes |
| 4 | The Futures Desk (owned by Topstep) | not priceable | - | official home page | bots allowed "solely controlled by you", Rithmic option, EOD/static assessment; but funded = real live account (risk checked live, not Lucid-like), total drawdown capped $6,000 across accounts, prices only after login |
| 5 | Certa Futures | not priced | - | official site | Rithmic (NinjaTrader route plausible); only ONE evaluation and ONE live real-money account at a time: too small |
| 6 | Elevate X Atlas | no gain over Elevate X Titan for Z | - | official FAQ | already covered by the Elevate X pass |
| 7 | DojoTraders | - | - | third-party (site 403) | platforms DXTrade/cTrader/MatchTrader/Volumetrica: no NinjaTrader route |

Killed today (official or firm-cited): Fund Your Edge ("NinjaTrader is no longer supported"), Quantum X (Volumetrica only),
Fandora (closes on a 2% open loss), Papaya (Prop Account LLC terms ban EAs), Whitepips (no bots), Chronos (intraday trail),
and the CFD-platform group (Funded Forge, FundedCore, Paragon, TraderFunder, Tradexprop, Funded Traders Global, NextGen).

Already passed or in the plan (for comparison): Lucid 301%, TTP 93%, Elevate X 67% (pass), TradeDay EOD 28% (marginal),
FundedHero (Jx's own streams, 172%).

## What only Jx can check (browser, no support emails)
1. ~~(void: Rev One closed)~~ Rev One: open the BlackArrow platform (web.blackarrowtrading.com) from a Rev One account or demo. Does its Strategy Builder
   allow a rule set like Z (entry at a level, stop, target, size by risk)? If yes, I can write the port spec.
2. ~~(void: Rev One closed)~~ Rev One: at sign-up, is Malaysia in the country list, and does the payout flow (Rise) show Malaysia as supported?
3. ~~(void)~~ Swiss Firmup: open swissfirmup.com. Which platform does the "Algo account" use? Any NinjaTrader or Rithmic option?
4. ~~(void: closed)~~ TradeShield: any official website? Is the $164 one-time or monthly?

## New plan-wide risk found today: CME data rule from 1 March 2027
CME's 1 Dec 2026 notice to data vendors (third-party reports; CME's own notice not read): from 1 March 2027 "Non-Professional"
status needs no profit-sharing arrangement, and the money must be the trader's own. Funded prop traders share profits, so
they may become "Professional". CME's real-time professional fee is $139.20 a month per exchange per user (NQ needs only CME),
against $1.60 now. CME has not said how simulated prop accounts are treated. If a firm passes the fee on, it is ~$1,670/yr per
person (one user, not per account): about 5% of the Lucid Z plan. The bigger risk is firms changing rules or closing.
Watch Lucid/DayTraders/Elevate announcements before 1 March 2027.

Side note (not for Z, Topstep is out for the friend until 2028): Topstep Labs "Best Trading Combine" (limited drop): static
floor in both phases, payouts on demand from $125 with no buffer, 80/20, $50K lifetime cap, 3 accounts per size. Could suit
Jx's own streams; not priced.

Records: `docs/PREREG_PROPSEARCH10_20261215.md` (passes 23-29, Addendum G), `docs/jx_runs/propsearch10_g_20261216.txt`,
ledger PS10-G, CANDIDATES PS10-G1..G3, register "Rev One Flex 50K (Z)".
