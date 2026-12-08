# PREREG PROPSEARCH8 (2026-12-08): futures prop firms new to the repo (Jx's outside list) + Bulenox/BluSky re-check

**Why.** Jx pasted an outside assistant's list of ~25 futures prop firms.

**Already have a verdict in the repo:**

| Firm | Verdict |
|---|---|
| FTMO Futures | priced #53 |
| The Trading Pit | VPN needed in Malaysia |
| Goat | Malaysia restricted + same-source clause |
| TradeDay | priced #54 |
| Elite Trader Funding | bots banned, #878 |
| Earn2Trade | #882 |
| Phidias | full automation banned, #861 |
| OneUp | unresolved, #878 |
| IQ Capital | #860/#874 |
| Savius | unresolved |
| FuturesElite | Malaysia restricted |
| Blueberry | bans a friend's system |
| Purdia | bans automation |
| Leeloo | likely KILL |
| Hola Prime | bots banned |
| MFFU, FundedNext, Tradeify | Malaysia restricted |
| Alpha, Apex, AquaFutures, Blue Guardian | bots banned |

**New to the repo (7):**
- Taurus Arena;
- Phoenix Trader Funding;
- Hyperticks;
- Futureify (formerly FXIFY Futures; FXIFY was excluded in #54 for no bots);
- PropShopTrader;
- NextPropTrader;
- Halcyon Trader Funding.

**Re-check (outside list claims bots allowed):** Bulenox, BluSky (#821 unresolved: answer script-loaded).

Third-party pre-reads (search snippets, not evidence), domains from Trustpilot/review listings:

| Firm | Pre-read |
|---|---|
| Taurus Arena | taurusarena.com; Cyprus, 2025 |
| Phoenix Trader Funding | phoenixtraderfunding.com; EdgeClear; trust signals mixed |
| Hyperticks | hyperticks.com; UAE |
| Futureify | domain not confirmed; Dublin |
| PropShopTrader | propshoptrader.com; Estonia; Tickblaze/Rithmic |
| NextPropTrader | nextproptrader.com; Dubai; Rithmic; $95/mo funded fee |
| Halcyon Trader Funding | halcyontraderfunding.com; Detroit; Rithmic/Volumetrica/TradingView |

## Stage 0 (official pages only; rendered on GitHub by `scripts/prop7_render.py`)

Firm keys: `taurus phoenix hyperticks futureify propshop nextprop halcyon bulenox blusky`.

**KILL a firm if any of these fails:**
1. Malaysia not restricted (residence and payouts);
2. Jx's own fully automated bot allowed on funded accounts;
3. an execution path the repo supports: ProjectX API, or NinjaTrader (CrossTrade or a native NinjaScript port);
4. rules published in enough detail to model.

**Strategy clause** (applies per strategy, not per firm):
- If the firm bans running a strategy from another person or the same strategy at other firms, Z and W are out there.
- Jx's own session streams stay eligible.

**Unresolved:** pages block automated browsers or omit one of 1–4. Under the refined no-email rule these are priced as if
allowed only if their rules are published. Sites are not worked around.

## Then

Survivors get a `rules_register` entry (22 categories, 0 unknown). They are then priced in the FIRMFIT matrix (Z/W/session
streams × $900/$1,300, worse of on-time and late) with FIRMFIT's loosened bar:
- 2024–26 ≥ $3,000/yr;
- 2021–23 ≥ $0;
- cash ≤ $15,000 (5 accounts).

## Addendum A (2026-12-08, Stage 0 read of render run 48085611316; before any pricing)

Stage 0 so far (official pages, `data/public/prop7_render_taurus_..._blusky.json.gz`):

| Firm | Malaysia | Own bot on funded | Execution path | Rules published | Stage 0 |
|---|---|---|---|---|---|
| Futureify | **prohibited** (Prohibited Countries article, updated 2026-09-28: "Malaysia") | EAs/copy trading allowed | NinjaTrader/Tradovate | yes | **KILL (1)** |
| NextPropTrader | accepted (KYC FAQ whitelist lists Malaysia) | FAQ "Are trading bots permitted? Yes ... provided no HFT"; Terms (Aug 2025) "automated trading systems without prior approval" → **risk** | Rithmic / dxFeed only; FAQ "NinjaTrader is not officially supported ... a possible multi-brokerage solution may exist" → **risk** | yes (FAQ) except commission | **SURVIVES, priced as if allowed** |
| Hyperticks | — | copy trading prohibited | no NinjaTrader / ProjectX (TradingView, DeepCharts, Volumetrica, ATAS, TradeSea, HyperT) | — | KILL (3) |
| Taurus Arena | — | — | DeepChart, Volumetrica, ATAS, Quantower, TradingView only | — | KILL (3) |
| Halcyon | — | bans coordinated trading across accounts / trading for others | Volumetrica / dxFeed | — | KILL (3) |
| Phoenix, PropShop, Bulenox, BluSky | answers in accordions | — | — | — | pass 2 render (raw HTML) pending |

NextProp has no same-strategy or other-person clause in the FAQ (only "account sharing is prohibited" and no hedging
between funded accounts), so Z, W and the session streams are all eligible.

### Stage 1: NextProp 50K "PRO" priced (fixed now, before any figure)

Rules (all from nextproptrader.com home page plan table and FAQ, read 2026-12-08), as `XFARules`:
- Evaluation: €169 for 30 days; $3,000 target; $2,500 trailing drawdown on real-time equity **including open profit**
  (`intraday_trail_eval`, `realtime_eval`), stops at the starting balance; minimum 5 trading days (`combine_min_days`,
  new mechanical field); 50 micros; no daily loss limit; no consistency. A bust or an expired term is priced as a new
  €169 purchase (`reset` = `one_time_price`, `combine_max_days=30`). This is conservative: the real reset is €99 and
  keeps the expiry, and an extension keeps progress.
- Funded: same trailing drawdown on equity incl. open profit (`intraday_trail_funded`), locks at the start;
  10 micros, +10 per $2,500 of balance up to 50 (`funded_ladder`); payout = everything above $52,500
  (`payout_buffer=2500`), minimum $50, no cap, 100% split, one payout per 7 days (processing);
  Consistency "Daily Lucky Punch": best day ≤ 20% of the account's **whole-history** net profit
  (`consistency_lifetime`, new mechanical field; whole history = balance + gross paid out). "Lucky Punch" (one trade
  ≤ 30%) is implied for one-trade-a-day books. Max 5 funded accounts.
- Fees: €95 per month per trader (all funded accounts together), charged for the whole period (conservative);
  CrossTrade $49/month per user. EUR priced at 1.20 USD (conservative; not looked up).
- Commission: **not published** → assumed $1.24 per micro round turn (`net = gross − 1.24 × contracts`), marked risk.
  $1.50 printed as information.
- Trading hours: flat by 15:15 CT; Z, W and the session streams are flat before then.

Strategies, windows, choice and PASS bar exactly as FIRMFIT:
- Z / W / session streams at $900 and $1,300, 5 accounts, worse of on-time and 1 min late;
- chosen on 2021–23; PASS = 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000.
- Max cash here includes the monthly fees (FIRMFIT's did not include CrossTrade).
- Coin flip (1 account, 2021–23, 200 runs, seed 1) printed as information.

**When inputs are known:** as FIRMFIT (choice on 2021–23 only; books use signals known at each bar).

**What a pass means:** NextProp goes into the ONE batched question for Jx with $/yr at stake. The two risk points go in
that question: bot approval (Terms vs FAQ) and NinjaTrader through Rithmic.

Command: `uv run python -m scripts.nextprop_20261208 | tee docs/jx_runs/nextprop_20261208.txt`. Re-run once, identical.

## Addendum B (2026-12-08, pass 2 render `prop7_render_phoenixfaq_bulenoxfaq_propshopfaq_bluskyfaq.json.gz`)

| Firm | Finding (official page) | Stage 0 |
|---|---|---|
| Phoenix | faq/detail/2/83 "Prohibited everywhere: ... **HFT and EA bots. Automated systems that trade without you** ... what we cannot fund is software trading in your place"; also bans "account rolling or account stacking" | **KILL (2)** |
| Bulenox | FAQ (JSON-LD): "Yes. Bots, algorithms and trade copiers are permitted ... **Only user-built tools intended solely for the account owner's personal use** ... Commercial, shared, rented or publicly distributed automation tools are not allowed"; +$100/mo for Rithmic via third-party API; NinjaTrader 8 free licence on the Master Account; Malaysia **not** on the restricted list; up to 5 Master accounts | **Survives for Jx's own session streams only** (Z and W run the friend's code: out). Payout/consistency/activation are in the Help Center: pass 3 |
| BluSky | Malaysia not restricted; no automation statement on the pages read; #856 already KILLed it (one account after 3 funded breaches, $10K profit ceiling then accounts merged at call-up, no explicit own-bot permission) | **KILL stands (#856)**; conduct article read in pass 3 for the record only |
| PropShop | OFAC-listed countries only excluded (Malaysia fine); Tickblaze/Rithmic; answer to "Can I automate trades or copy between accounts?" loads only on click | pass 3 (click-to-expand, public text) |

Bulenox pricing (session streams × $900/$1,300, FIRMFIT bar) is pre-registered in addendum C once its Help Center rules are read.

## NextProp result (2026-12-08; `docs/jx_runs/nextprop_20261208.txt`, re-run identical)

Priced as if bots and NinjaTrader-via-Rithmic are allowed; 5 accounts, worse of on-time and late:

| Strategy | 2021–23 | 2024–26 | Max cash |
|---|---|---|---|
| Z $1,300 | −$12,212 | $3,468 | $82,892 |
| W $900 (chosen on 2021–23) | $4,961 | −$11,137 | $32,591 |
| Session $900 | −$8,739 | −$4,952 | $26,194 |

**FAIL.** The drawdown trails open profit in real time (a winner that reverses before its target ratchets the floor up),
and each bust or expired 30-day term costs €169. The coin flip (1 account, 2021–23) median is −$2,432 (6% > 0): the
structure works against the trader. With commission at $1.50 it is worse. No batched question for NextProp.

## Addendum C (2026-12-08, Bulenox Help Center read via passes 4 and 6; before any Bulenox figure)

Other firms closed: BluSky's Ethical Trading & Conduct Policy bans "Account Mirroring: copying trades from another
trader, account, or signal provider" (KILL stands). PropShop: answers not readable after two attempts (pass 7 is a last
try); if still unreadable it stays **unresolved, not priced** (its plan rules sit behind the same items).

### Bulenox 50K, Jx's five session streams only (Z/W excluded: "only user-built tools")

Products (register entry "Bulenox 50K Momentum / Qualification (own session streams)"):

| Cell | Evaluation | Master (funded) |
|---|---|---|
| Momentum Opt 1 | $143 once, rebuy $143 on bust or 30-day expiry; $3,000 / $2,000 trailing incl. open profit; 70 micros | free; trails (incl. open profit) to +$100 then fixed; 5 days ≥ $150 + best day ≤ 35% of cycle profit; balance ≥ $3,000 profit, keep $2,000, min $1,000, cap $1,500 (lowest tier, conservative), later cycles need $2,000 new profit (50K figure not printed: assumed from Fast Track); 90% |
| Momentum Opt 2 | same price; $2,000 EOD (breach checked on open P&L); DLL $1,200 pause; 40 micros | as Opt 1 but EOD trail |
| Qualification Opt 1 | $175, bust = reset $78 (expiry not extended: a 30-day expiry is a $175 rebuy); $3,000 / $2,500 trailing incl. open profit; 70 micros | activation $148; trails to +$100 (locks at +$2,600); 10 trading days + best day ≤ 40% of cycle profit; keep $2,600, min $1,000, cap $1,500; weekly; 90% |
| Qualification Opt 2 | same price; $2,500 EOD; DLL $1,100 pause; scaling 20 / 40 / 70 micros at < $1,500 / < $4,000 / above | as Opt 1 but EOD trail, same scaling |

All cells: after 3 payouts a Master ends (discretionary move to live; live income counted $0, conservative) and a new
evaluation is bought. Commission $1.88 per micro round turn. Fees per user: $100/month third-party-API charge
(conservative; may not apply to native NinjaTrader) + CrossTrade $49/month = $1,788/yr, included in max cash.

Strategies: the five session streams, one per account, `no_cross_hedge`, at $900 and $1,300 (as FIRMFIT's session set),
worse of on-time and 1 min late. Choice of (product, option, risk) on 2021–23 worse-of. PASS (FIRMFIT bar):
2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000. Coin flip (1 account, 2021–23, 200 runs, seed 1) as information.

**What a pass means:** Bulenox becomes a sixth-to-tenth account slot for the session streams alongside Topstep's five
(the streams may run at both firms; no compliance clause links them). The Topstep overlap question is unaffected.

Command: `uv run python -m scripts.bulenox_20261208 | tee docs/jx_runs/bulenox_20261208.txt`. Re-run once, identical.

### PropShop (pass 7, 2026-12-08)

Pass 7 (click-expand on `help?market=Futures`) returned the 13 Futures question titles but no answers: the items are
not standard accordions and the answers load behind them. Three attempts, no rules read. **Unresolved, not priced**
(rules gate cannot be completed from public pages; per the no-email rule it is not sent as a question).

## Result: Bulenox (2026-12-08, `docs/jx_runs/bulenox_20261208.txt`, re-run identical)

Every cell loses money in every window (worse of on-time and 1 min late, after per-user fees):

| Cell | 2021–23 | 2024–26 | Max cash |
|---|---|---|---|
| Qualification Opt 2 $900 (chosen on 2021–23) | −$4,886 | −$4,814 | $14,644 |
| Qualification Opt 2 $1,300 | −$6,506 | −$6,403 | $21,994 |
| Momentum Opt 2 $900 | −$9,510 | −$8,015 | $29,233 |
| Momentum Opt 1 $900 | −$13,746 | −$13,629 | $41,205 |

**FAIL.** Coin flip (1 account, 2021–23): real $795/yr, flips median −$872 (20% > 0), so the first stream alone carries a
small edge; the likely drivers (not measured separately) are 30-day expiries, the $1,500 payout cap, the 3-payout end of each Master and $1,788/yr of per-user fees
outweigh it. Without the $100/mo API charge the best cell is still −$3.6K/yr. Pricing every bust as a $175 rebuy
(information) makes it −$9.6K. No batched question for Bulenox.

## PROPSEARCH8 overall

Nine outside-list firms checked. KILL at Stage 0: Futureify (Malaysia prohibited), Phoenix (EA bots banned), Hyperticks,
Taurus, Halcyon (no NinjaTrader path), BluSky (account mirroring banned, 3 funded max). FAIL when priced: NextProp
(priced as if allowed), Bulenox (session streams). Unresolved, not priced: PropShop. **No new firm passes.** The plan
stays Lucid (Z) + Topstep (session streams).

### Addendum D (2026-12-08): platform kill re-checked (Jx: "any other services?")

The "no NinjaTrader path" kill was too narrow (ATAS/Quantower can run strategies). Re-read on the stored pages
(`prop7_render_taurus_..._blusky.json.gz`); all three stay KILL, now on bot policy:
- Hyperticks (Malaysia not restricted; platforms HyperT, Volumetrica, TradingView, DeepCharts, DeepDOM, ATAS, TradeSea,
  Quantower): help article 11808993 "Fully Automated Trading Is Not Allowed ... API integrations that automatically
  execute orders without human oversight"; semi-automation only if the trader actively monitors and approves entries and
  exits. Also bans risking > 2% per trade idea and "sacrificing" accounts (11808995).
- Taurus: prohibited practices include "algorithmic, AI-driven, or bot trading".
- Halcyon: Terms "Fully automated trading is strictly prohibited".
Only route left at Hyperticks is a human-approved (semi-automated) setup where Jx approves each entry live; not priced
(needs Jx's presence at every session open; his decision).
