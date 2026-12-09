# PREREG PROPSEARCH9 (2026-12-09): re-open firms whose discard reason lapsed + futures firms never checked

Written before any figure. Jx (2026-12-09): "some we discarded are due to work now" and "you haven't located all".

## Sources of the firm universe
- Repo radar list `docs/radar/prop_firms.csv` (48 firms) and every later prop search (PROPSEARCH4–8, #861, #878, #882).
- Directory pages rendered 2026-12-09 (`data/public/prop7_render_dir*.json.gz`; third-party, names only):
  fundedprogramfinder.com futures list (98 firms: 63 active, 23 closed, 11 upcoming, 1 merged), whichprop.co
  (25 futures firms with bot policy, checked 2026-12-07), prop-memo.com (28 firms, 5 automation tiers), propfirm.compare,
  propfirmmatch, damnpropfirms, track360, algoproven.

## Stage 0 classification (each discard reason re-checked against the current setup: friend not trading, any platform
that runs the bot, unclear points priced as allowed)
**Reason lapsed or never priced with W / session streams on the corrected engine → re-open:**
| Firm | Old status | Why re-open |
|---|---|---|
| TradeDay | priced 2026-11-20 with Z only (old engine); "no API" | self-built bots allowed on NinjaTrader/Quantower etc. (whichprop, prop-memo); Malaysia eligible (Jx 2026-11-22); TradeDay 2.0 (May 2026) changed the product: rules must be re-read from official pages |
| FTMO Futures | priced 2026-11-20 with Z (old engine), fail | full bots allowed (prop-memo tier A); launched 31 Aug 2026, rules may differ from the November model |
| BluSky | killed at Stage 0 (one account after 3 funded breaches) | that is an economic rule, not a ban: price it with the rule |
| Elite Trader Funding | "bots banned" | actually "bots need ETF's written authorization" (whichprop): an unclear point, priced as allowed |
| Legends Trading | page unreadable | no bot policy found (whichprop "unclear"): priced as allowed if rules can be read |
| 8 blocked-page firms (OneUp, TradersYard, LifeUp, EmergeProfit, Savius, Leeloo, Swiss Firmup; TickTickTrader now CLOSED) | dropped unpriced (#882) | refined no-email rule: not dropped unpriced; Leeloo is banned per prop-memo/whichprop (stays out) |

**New to the repo (active per fundedprogramfinder, never checked):** FunderPro Futures, Ment Funding, Trade Fundrr,
4Prop Trader, Precision Funding, Humble Futures, Tenacity Trading, Midgard Trading, Alpha Funded, Boxcar Trading,
Elevate X Futures (possibly "Funded by Elevate"), Livox Capital, WildFunded, Day One Funded, LMI Trade.

**Reason still valid (stay out, not re-opened):** Malaysia-restricted (MFFU, FundedNext, Tradeify, Alpha, Blue Guardian
futures, FuturesElite, Goat Funded Futures); full-bot bans (Apex, Take Profit Trader, Top One, Phidias, Purdia, Aqua,
YLOS, Hola Prime, The5ers Futures, Hyperticks, Taurus, Halcyon, Funded Futures Family, FXIFY Futures, Leeloo, E8
Futures); VPN needed (TTP); written bot authorization + authorized connections only (Uprofit); closed (TickTickTrader,
Funding Ticks, NexGen, The Futures Desk merged); not selling (YRM Prop); priced and failed on the corrected engine with
every strategy (Finotive, Traders Launch, Bulenox, IQ, Earn2Trade Access, Blueberry, DayTraders W).
**Semi-automated-only firms** (bot alerts, a human places each order) are listed for Jx separately: they need him to
click every trade, which is his decision, not a modelling question.

## Stages
- **Stage 0 (desk):** render each re-opened / new firm's own pages (GitHub job, public pages, no login, sites that block
  automated browsers are not worked around). KILL on: Malaysia restricted, full automation banned, not CME futures,
  not selling, closed. Otherwise write the rules-register entry (22 categories, 0 unknown; unclear = "risk").
- **Stage 2 (price):** each survivor priced exactly as FIRMFIT/FFN2: cells Z / W / Session × $900 / $1,300, 5 accounts
  (or the firm's cap), corrected engine (certain-only fills), worse of on-time and 1 min late, choice on 2021–23
  worse-of. **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000. Coin flip (1 account, 2021–23, 200
  runs, seed 1) as information. Third-party rule figures allowed only where the firm's page is blocked, marked as such.
  Decision inputs: `recycle()` replay sees only trades up to the current bar; payout policy uses the current balance.
- A firm that passes goes into the one batched question with its $/yr; nothing is bought.

Each priced firm gets its own script `scripts/ps9_<firm>_20261209.py`, output `docs/jx_runs/ps9_<firm>_20261209.txt`,
re-run identical, ledger + CANDIDATES rows.

## Addendum A (2026-12-09, before any BluSky figure): BluSky Launch 50K
Rules gate: "BluSky Launch 50K (Z, W or own streams)": 0 unknown, 6 risk (bots implicit, friend's code, commission,
Sim Funded floor level, activity figure, news sizing). Model (`XFARules`):
- Evaluation: $3,000 target, $2,000 trailing (no lock, open P&L checked), 55% consistency, 50 micros; $59 per 30 days
  while in evaluation, free reset on renewal, reset $49; $99 launch fee on passing (activation).
- Buffer + Sim Funded as one funded phase: $2,000 trailing that locks at +$1,000 once the balance reaches +$3,000;
  withdraw only above +$3,000; first payout at +$3,250, then +$250 new profit; min $250; cap $3,000 per 7 days; 90%;
  34% best-day consistency on every cycle (conservative: the real rule is Buffer only). Account ends after $9,000 cash
  (the $10,000 Brokerage Review; buyout ignored) and a new evaluation is bought.
- Costs: $1.88/micro commission (assumed); CrossTrade $588/yr per user.
- **Verdict on 1 account** (the firm may restrict a trader to one Sim Funded account after 3 funded breaches; recycling
  breaches routinely). 3 accounts reported as information. Cells, worse-of, choice and PASS bar as above.
Command: `uv run python -m scripts.ps9_blusky_20261209 | tee docs/jx_runs/ps9_blusky_20261209.txt`. Re-run once,
identical. Information row: no funded consistency at all (upper bound for "34% only in the Buffer").

### Addendum A result (2026-12-09, `docs/jx_runs/ps9_blusky_20261209.txt`, re-run identical)
**BluSky FAIL.** 1 account (verdict): chosen W $1,300: 2021–23 −$10, 2024–26 −$1,493/yr; every cell negative in
2024–26 except Z $900 (+$168). 3 accounts (information): chosen W $1,300 2024–26 −$3,302, cash $17,124; best 2024–26
Z $900 +$1,679 (cash $17.6K). Coin flip (1 account): flips median −$1,611 (14% > 0). Without funded consistency
(upper bound): chosen cell 2024–26 −$972. Reading (not measured separately): the $3,000 buffer must be rebuilt after
every bust and only profit above it is paid, and the $59 monthly fee runs while each evaluation is retried.

## Addendum B (2026-12-09, before any Boxcar figure): Boxcar Prime 50K
Stage 0: Malaysia on the supported list; own automation and copiers allowed on own accounts (official support pages,
render stored `data/public/prop7_render_*boxcar*`). Rules gate "Boxcar Prime 50K (Z, W or own streams)": 0 unknown,
5 risk (friend's code, cross-firm opposite positions, commission third-party, early live selection, lifetime review).
Plan choice (made from the rules, before any figure): **Prime** (no evaluation consistency, EOD drawdown, $500 cycle
goal). Flex (50%-of-profit payouts, funded size starts at 2 minis), Payout (funded intraday trailing + news flat) and
BoxcarFunded (20% consistency, $3,000 first goal) are not priced; their purchase prices are not on the stored pages.
Model (`XFARules`):
- Evaluation: $3,000 target, $2,000 EOD-trailing floor checked on open P&L, locks at +$100 (at +$2,100), 40 micros,
  no consistency, no deadline.
- Funded: same floor and lock; payout when cycle profit ≥ $500, best day ≤ 40% of cycle profit, ≥ 3 days in the
  cycle, and the balance stays ≥ +$2,100 after payout; amount = balance − $2,100, capped $2,000 (the later $2,500 cap
  not used: conservative), min $500, 90%. Account ends after 5 payouts (live review; live income $0); a new evaluation
  is bought.
- Fees: one-time $150 per evaluation (no DLL, code ONTRACK on the pricing card), reset $150, no monthly, no
  activation. Commission: repo default $1.24/micro (third-party figure is $1.00). CrossTrade $588/yr per user.
- **Verdict on 5 accounts** (the funded cap). Cells, worse-of on-time / 1 min late, choice on 2021–23 and PASS bar as
  in Stages. Coin flip on 1 account as information. Information rows: list price $200; later payout cap $2,500.
Command: `uv run python -m scripts.ps9_boxcar_20261209 | tee docs/jx_runs/ps9_boxcar_20261209.txt`. Re-run once,
identical.

### Addendum B result (2026-12-09, `docs/jx_runs/ps9_boxcar_20261209.txt`, re-run identical)
**Boxcar FAIL.** 5 accounts: chosen W $900: 2021–23 +$2,277, 2024–26 −$9,071/yr, cash $32,215. Only Z $900 is positive
in 2024–26 (+$1,730, cash $50K). Coin flip (1 account): median −$1,927 (6% > 0). List price $200: 2024–26 −$12,964;
later $2,500 cap: unchanged (payouts never reach the cap). Reading (not measured separately): the floor is checked on
open P&L, payouts need a $500 cycle with 40% consistency above a $2,100 buffer, and each account ends after 5 payouts.

## Addendum C (2026-12-09, before any TradeDay figure): TradeDay Quick Pay 50K
Stage 0 (render pass 2, `data/public/prop7_render_tradeday2_*`): Malaysia not prohibited; own ATS on NinjaTrader
allowed (no API: CrossTrade drives NinjaTrader); Fast Pass no longer sold (only Quick Pay plans on the pricing page).
Rules gate "TradeDay Quick Pay 50K (Z, W or own streams)": 0 unknown, 5 risk (same-trades-by-multiple-users clause,
no purchases while in Funded Live, commission rate, news-profit clawback on loss, VPS wording).
Engine change (mechanical, before any figure): `XFARules.funded_gross_cap` / `gross_cap_cashout_split`: a funded
account ends once balance + payouts reaches the cap; the balance left is cashed at the given split. pytest passes.
Model (`XFARules`), two plans as a choice dimension (choice on 2021–23 worse-of, like strategy and risk):
- **EOD plan** ($69.60 one-time, SALE60): evaluation $3,000 target, $2,000 EOD-trailing floor checked on open P&L,
  locks at the starting balance; **Intraday plan** ($49.60): same, floor trails the open-equity high.
- Both: 30% evaluation consistency (target rises, no fail), min 5 trading days, 50 micros, no activation, a failed
  evaluation or ended funded account is replaced at the same price.
- Funded Sim: $2,000 floor trailing the open-equity high, locks at the starting balance, not lowered by payouts.
  Payout policy (fixed now): withdraw everything above +$4,000 whenever ≥ $250, at 80%. At $10,000 gross profit
  (balance + payouts) the account ends (Funded Live; live income $0), the balance left is cashed at 50%
  (conservative), and a new evaluation is bought (purchase ban while in Funded Live marked risk).
- Commission repo default $1.24/micro; CrossTrade $588/yr per user. **Verdict on 5 accounts** (Funded Sim cap).
- Cells Z / W / Session × $900 / $1,300 × plan EOD / Intraday; worse of on-time and 1 min late; choice on 2021–23;
  PASS bar as in Stages. Coin flip (1 account, chosen cell). Information: list prices ($174 / $124).
Command: `uv run python -m scripts.ps9_tradeday_20261209 | tee docs/jx_runs/ps9_tradeday_20261209.txt`. Re-run once,
identical.

## Addendum D (2026-12-09, before any Elevate X figure): Elevate X Titan TrueEdge 50K
Stage 0 (render pass 2, FAQ accordion opened): Malaysia not restricted; algorithmic trading permitted; copy across
own accounts allowed. Rules gate "Elevate X Titan TrueEdge 50K (Z, W or own streams)": 0 unknown, 4 risk (coordinated-
trading wording, commission, Phase 2 news flat window not modelled, sole discretion). Atlas (EOD) not priced: its
price and drawdown size are not on the stored pages.
Engine change (mechanical, before any figure): `XFARules.max_paid_per_xfa`: total payouts per funded account; the last
payout is cut to fit and the account ends. pytest passes.
Model (`XFARules`, Standard plan):
- Phase 1: $3,000 target, $2,000 trailing on the closed balance (the engine's trade-by-trade peak), breach checked on
  open P&L, no lock (not stated), 40% consistency (target rises), 40 micros; $28.60 per month (billed on every day:
  conservative), reset $53, activation $53 on passing; $1,000 daily loss cap (soft limit) in both phases.
- Phase 2: same trail, locks at the starting balance once +$2,000 is reached; payout when best day ≤ 40% of the
  account's net profit (whole history), balance ≥ +$2,000 after, min $500, max $2,000 per payout, 100% to the trader;
  account ends after $10,000 of payouts (live review; live income $0) and a new Phase 1 starts (reset).
- Commission repo default $1.24/micro; CrossTrade $588/yr per user. **Verdict on 5 accounts.** Cells Z / W / Session
  × $900 / $1,300, worse-of, choice on 2021–23, PASS bar as in Stages; coin flip as information; information row:
  No Activation Fee plan ($57.40/month, $0 activation). The Phase 2 news window is a listed risk; if the verdict is
  PASS, the share of funded-phase trades open at 08:30, 10:00 or 14:00 ET is reported before anything else.
Command: `uv run python -m scripts.ps9_elevate_20261209 | tee docs/jx_runs/ps9_elevate_20261209.txt`. Re-run once,
identical.

### Addendum C result (2026-12-09, `docs/jx_runs/ps9_tradeday_20261209.txt`, re-run identical)
**TradeDay FAIL.** Chosen W $900 Intraday: 2021–23 +$2,261, 2024–26 −$6,030/yr, cash $17,358. Best 2024–26 cells:
Z $900 EOD +$7,208 (2021–23 +$973, cash $26,112) and Z $900 Intraday +$6,190 (cash $24,468): over the cash limit and
not chosen. Session $900 Intraday +$1,760 (cash $7.1K). Coin flip median −$1,015 (20% > 0). List price: −$14,193.

## Addendum E (2026-12-09, before any figure): FTMO Futures 50K Growth / Pro, re-priced
Stage 0 (render pass 2): rules and prices match the 2026-11-20 model (`scripts/ftmo_futures_20261120.py`); new facts:
automated trading permitted; a renewal issues a fresh evaluation (free reset per rebill); news trading allowed.
Rules gate "FTMO Futures 50K Growth/Pro (Z, W or own streams)": 0 unknown, 8 risk (Z = third-party decisions,
cross-firm hedging, live-transfer purchase ban, commission, funded lock level, funded contract scaling, copier, —).
Model: Growth ($119/month, reset $109, $2,000 EOD trail, 40% eval consistency, payout 50% of profit, cap $2,500, 4 days
≥ $150, every 4 days) and Pro ($139, $129, $3,000 trail, hard $1,000 daily loss = fail, 50% consistency, 100%, cap
$5,000, 5 days ≥ $200, every 5 days) as a plan dimension; both: $3,000 target, open-P&L check, funded lock at the
starting balance, 50 micros, 90%, free reset per rebill, monthly billed every day (conservative); Growth gets a $1,000
daily cap (soft). Commission repo default; CrossTrade $588/yr. **Verdict on 3 accounts** (Sim-Funded cap). Cells
Z / W / Session × $900 / $1,300 × plan, worse-of, choice on 2021–23, PASS bar as in Stages; coin flip as information.
Command: `uv run python -m scripts.ps9_ftmo_20261209 | tee docs/jx_runs/ps9_ftmo_20261209.txt`. Re-run once, identical.

### Addendum D result (2026-12-09, `docs/jx_runs/ps9_elevate_20261209.txt`, re-run identical)
**Elevate X FAIL.** Chosen W $1,300: 2021–23 +$14,085, 2024–26 −$2,316/yr, cash $16,572. Not chosen, outside the cash
limit: Z $1,300 +$7,380 / +$12,694 / +$21,736 (2016–20 / 2021–23 / 2024–26), cash $32,378; Z $900 +$13,430 in 2024–26,
cash $26,218. Session $900 2024–26 +$6,039, cash $6.0K, but 2021–23 −$632. Coin flip (W $1,300, 1 account): median
−$1,292 (16% > 0). No Activation Fee plan: chosen cell 2024–26 −$2,830. Not modelled: the Phase 2 flat window around
high-impact news (would cut or change trades open across releases).

### Stage 0 outcomes (2026-12-09, render passes 1–2; official pages unless marked)
| Firm | Outcome | Reason (source) |
|---|---|---|
| Boxcar | priced (addendum B) | FAIL |
| TradeDay | priced (addendum C) | FAIL |
| Elevate X | priced (addendum D) | FAIL |
| FTMO Futures | priced (addendum E) | see result |
| BluSky | priced (addendum A) | FAIL |
| Elite Trader Funding | KILL | "The only automated trading tools currently authorized are the approved trade copiers ... An EA, AI tool, or algorithmic trading system that isn't one of those is not authorized" (elitetraderfunding.app/help/trade-copier-disclaimer). Not an unclear point: no algo is authorized. |
| Day One Funded | KILL | Express (monthly, billed while funded) runs on Tickblaze only, no NinjaTrader/CrossTrade path for the bot; Straight-to-Funded pays at most $3,500 for $9,000 of phase targets on 25K (39%), 50K caps not on the pages; bot policy silent. ROI arithmetic below every priced firm. |
| TradeFundrr, 4PropTrader, Midgard, LMI | KILL | Automation banned (pass 1). |
| FunderPro | KILL | Futures page returns 404; MT5/cTrader CFD product only (CFD firms covered by #862). |
| Ment Funding | KILL | CFD product (DXtrade/cTrader); futures offer not found on its pages. |
| Humble Futures, Legends Trading | not located | Domains belong to unrelated businesses; no official futures-firm site found. |
| Precision Funding, Alpha Funded | not located | No page text on any guessed domain (no workaround). |
| Livox Capital, WildFunded, Tenacity Trading | render pass 3 | CME futures firms; rules not on the first pages. |

### Addendum E result (2026-12-09, `docs/jx_runs/ps9_ftmo_20261209.txt`, re-run identical)
**FTMO Futures FAIL.** Chosen W $1,300 Growth: 2021–23 +$6,452, 2024–26 −$3,838/yr, cash $14,327. Coin flip median
−$2,608 (1% > 0). Not chosen: Session $900 Pro +$3,026 / +$5,444 (2021–23 / 2024–26), cash $5,074, i.e. it would clear
the bar figures, but picking it now would be selection on the holdout; Z $900 Pro 2024–26 +$6,303, cash $15,799.
Pro at $1,300 collapses (hard $1,000 daily loss below the trade risk).

### Stage 0 outcomes, render pass 3 (2026-12-09, official pages)

| Firm | Outcome | Reason (quote) |
|---|---|---|
| WildFunded | KILL | help.wildfunded.com/prohibitions: "The use of AI, bots, and other automated trading mechanisms is strictly prohibited across all account types." |
| Tenacity Trading | KILL | tenacitytrading.co/rules: weekly paid-entry tournament, prize pool = 80% of entry fees, only the top ~8.8% of entrants paid. Payoff depends on other entrants' results (no history, not backtestable) and a pooled-entry prize contest is gambling-like under Malaysian law (same exclusion as prediction markets). |
| Livox Capital | Survives → Addendum F | livoxcapital.com/faqs: "Los robots y sistemas automáticos están permitidos." "No hay países restringidos." Copy trading banned (risk). |

## Addendum F (2026-12-09, before any Livox figure): Livox Capital 50K one-phase

- Rules: register entry "Livox Capital 50K 1-phase (Z, W or own streams)", 0 unknown, 7 risk.
- Model (`XFARules`): target $3,000; loss limit $2,500 trailing intraday on open P&L in both stages, no lock
  (`mll_locks_at=None`); hard daily loss $1,250; 70 micros; evaluation consistency 0.35, min 5 days; funded: 10 profitable
  days AND best day ≤ 35% of profit since last payout, at most one payout per 7 days, buffer $2,500, first 3 payouts
  capped $1,000 at 100% then uncapped at 90% (new mechanical engine field `early_payouts`); $167 every 30 days (billed
  every day: conservative), every reset paid at $133.60, activation $169, no API fee.
- Grid: Z / W / Session × $900 / $1,300; 5 accounts; every figure the worse of on-time and 1-min-late; CrossTrade $588/yr.
- Choice by 2021–23 worse-of. PASS: 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000. Coin flip on the chosen cell:
  1 account, 2021–23, 200 runs, seed 1 (information).
- Decision times: entries/exits are the streams' own (known at the bar); account buys, resets, payouts are decided from
  the account's state at that trade's close; the cell is chosen on 2021–23 only.
- Script `scripts/ps9_livox_20261209.py`, output `docs/jx_runs/ps9_livox_20261209.txt`, run twice.
- **Mechanical fix before the verdict run (2026-12-09):** run 1 paid nothing because `portfolio_20261120.daily_from_recycle`
  always used `Policy.LOCK_FIRST`, and a rule with no lock (`mll_locks_at=None`) never pays under it. The helper now uses
  `Policy.IMMEDIATE` when `mll_locks_at is None` (the convention every other no-lock script already used). Only this
  script sends a no-lock rule through that helper, so no earlier figure changes. Model, grid and pass bar unchanged;
  run 1 is discarded.

### Addendum F result (2026-12-09, `docs/jx_runs/ps9_livox_20261209.txt`, re-run identical)

**FAIL.** Chosen Z $900: 2021–23 −$14,464/yr, 2024–26 −$24,867/yr, cash $85,550. No cell is above −$14K/yr in any
window. Cause: the $2,500 limit trails open P&L and never locks, so funded accounts bust before the $2,500 buffer is
built, while $167/month runs on five accounts. A one-account check with an end-of-day trail (kinder than the stated rule)
was still −$2.8K over 2021–23 for W $900. Coin flip median −$6,201 (2% > 0).
