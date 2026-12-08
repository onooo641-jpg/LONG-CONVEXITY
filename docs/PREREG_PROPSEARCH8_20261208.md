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
