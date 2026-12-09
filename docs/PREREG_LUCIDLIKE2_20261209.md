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

## Stage 0 so far (2026-12-09)
- **FFN Standard MAX 50K meets all four criteria, from its own rules pages** (captures in `data/public/propverify/`):
  - Article 3.1: "An intraday dip below the drawdown during an open trade is NOT caught by the system (unlike live
    drawdown systems)"; "updates once at the END of each trading session". This is Lucid's rule.
  - Article 12.1: Malaysia is not on the restricted list.
  - FAQ: "Automated trading is allowed but at the discretion of FFN" (risk).
  - Article 7.1: the same bot may run on at most 5 FFN accounts.
  - Live funding comes only by promotion review, not forced. FFN's live accounts check the floor continuously.
- **Already priced:** FFN2 PASS priced as allowed. W $1,300: 2024-26 $10,626/yr on $11,600 cash.
  - coin flip real $6,995 vs median −$1,655 (4% > 0);
  - $178 list price → $8,920/yr.
  - Source: `docs/jx_runs/ffn2a_20261209.txt`, re-run identical.
- Pending: render of breach-basis directories, Atlas Futures and Hydra Futures (GitHub Actions).

## Stage 0 kills (render landed, 62 pages, `data/public/prop7_render_dirbreach_atlasfut_hydrafut.json.gz`)
- Atlas Funded Futures: the official rules page breaches on equity in real time. KILL on criterion 1.
- Hydra Futures: official pages breach on equity and ban automated trading. KILL on criteria 1 and 2.
- The breach-basis directories named no close-only firm that is not already checked.

## Addendum B (2026-12-09, written before any run): FFN STEADY 50K, and the Promotion Review fix for Standard MAX
**New fact from FFN's own article 4.3 (captured 2026-12-09):** a Promotion Review starts at a trader's 4th payout
request on one Sim Funded account, OR at 10 payouts in total since the last review. In every outcome **all** the
trader's Sim Funded accounts close. The payout that triggered the review is still paid. The optional $1,000 for
declining an offered promotion is discretionary, so it is counted as $0. This covers every FFN Sim Funded account, so
the FFN2 Standard MAX result ($10,626/yr) did not model it. That is a mechanical fix, not a parameter change.

**How the review is modelled.** The engine runs each account chain on its own and cannot close all five chains at
once, so two readings are used:
- **Verdict:** each funded account ends after its **2nd** payout. 10 per review across 5 accounts works out to 2 each.
  A new evaluation is then bought.
- **Information:** each funded account ends after its **4th** payout. This ignores the 10-in-total trigger and is an
  upper bound.

**FFN STEADY 50K (article 2.5):**

| Phase | Rule | Model |
|---|---|---|
| Price | $229 list, "often" 50% off at $114.50; no activation | Verdict $114.50; information $229 |
| Reset | $180 list, $90 at 50% off | $90 with $114.50; $180 with $229 |
| Evaluation | Target $3,000; $2,000 EOD trailing drawdown, locks at start + $100 | |
| Evaluation | No daily loss limit | No per-trade cap |
| Evaluation | 52% consistency; at least 2 winning days of $150 or more | |
| Funded | Buffer $2,000; no consistency | |
| Funded | 5 winning days of $150 or more per payout cycle | The counter resets after each payout |
| Funded | Net rule | The balance must exceed the balance left after the last payout |
| Funded | Payouts | Min $500; cap $1,000 for payouts 1–3, $1,250 from the 4th; 90% split |
| Funded | $10,000 global cap per payout event | Not binding with 5 × $1,250 |
| All | Activity rule as Standard MAX: 3 days with realised P&L in every 29 | |
| All | Contract cap not stated for STEADY | Standard MAX's 4 minis / 40 micros used (risk) |
| All | News flat ±1 min for T1 events | Not modelled (risk, as FFN2) |
| All | Funded reset ($625) | Not used |

**Breach basis.** The STEADY page contradicts itself:
- "intraday swings don't fail the account, only the EOD trailing balance matters";
- "If you hit your drawdown at any point at all this will result in a failed account".

So the verdict uses close-only (FFN's general article 3.1), and **live check** is run as information. If live check
fails the bar, the STEADY result is marked as depending on the close-only reading.

**Cells and bar:** same as FFN2 and FIRMFIT:
- Cells: Z / W / Session × $900 / $1,300, on 5 accounts. Every figure is the worse of on-time and 1-min-late entry.
- Choice is made on 2021–23.
- PASS: 2021–23 ≥ $0, 2024–26 ≥ $3,000/yr, cash ≤ $15K.
- Coin flip: 1 account, 200 runs, seed 1.
- Also reported: Standard MAX re-priced under the verdict and information review readings (same cells, FFN2's $89 price).

**Script and output:**
- Script: `scripts/ffn_steady_20261209.py`. Output: `docs/jx_runs/ffn_steady_20261209.txt`.
- Run twice and check the output is identical. The register entry is written before the run.

## Addendum B results (2026-12-09; `docs/jx_runs/ffn_steady_20261209.txt`, re-run identical)

| Plan | Chosen | 2021–23 | 2024–26 | Cash | Verdict |
|---|---|---|---|---|---|
| **STEADY close-only, review after 2nd payout (verdict)** | W $1,300 | $5,548 | **−$1,400** | $11,178 | **FAIL** |
| STEADY close-only, review after 4th (upper bound) | W $1,300 | $13,653 | $6,070 | $9,589 | would pass |
| STEADY live check | W $1,300 | $898 | −$6,742 | $22,634 | fail |
| STEADY at $229 list | W $900 | −$930 | −$7,733 | $26,269 | fail |
| **Standard MAX, review after 2nd (corrected FFN2)** | W $1,300 | $6,783 | **−$1,193** | $11,600 | **FAIL** |
| Standard MAX, review after 4th (upper bound) | W $1,300 | $12,916 | $3,688 | $11,600 | would pass |

- Coin flips: STEADY median −$278 (38% > 0); Standard MAX median −$1,722 (0% > 0).
- **Why the result flipped:** FFN closes all sim accounts at the 10th payout in total. Five accounts then share about
  10 payouts of ≤ $1,000 between rebuys, and every rebuy costs a new evaluation (plus activation on Standard MAX).
  Without the closure, Standard MAX made $10,626/yr.
- Even the upper bound (4th payout on one account, 10-in-total ignored) gives Standard MAX only $3.7K/yr. The true
  figure lies between the two readings. Because it is 5 accounts against a 10-payout pool, it sits nearer the verdict.
- **FFN verdict: FAIL.** The FFN2 PASS is superseded.

## LUCIDLIKE2 conclusion
Firms whose loss limit ignores open P&L, with Malaysia and bots checked on official pages:

| Firm | Outcome |
|---|---|
| Lucid | Only one that passes |
| FFN | Fails once the Promotion Review closure is modelled |
| Goat | Malaysia restricted at checkout |
| TTP | Geoblocked |
| IQ | Fails on price |

Every other futures firm in the repo's lists breaches on equity, bans bots, or is restricted:
- Atlas and Hydra: this search.
- Alpha Futures: restricted.
- Take Profit Trader and Elite Trader Funding: bots banned.
- FundingTicks: wound down January 2026.
- Tradeify: restricted.

## Addendum C (2026-12-09, written before the run): Bulenox 50K Option 2 (EOD), re-priced close-only
- **Why re-open.** Bulenox's own Qualification page says of Option 2: "The End-of-Day (EOD) drawdown ... is based only
  on your closing account balance. Intraday fluctuations do not affect your threshold." The FAQ adds that it "updates
  once a day at the close on realised profit".
- **What PROPSEARCH8 got wrong.** It priced Option 2 with live breach checks (`realtime_mll=True`), so this is the same
  mechanical mis-reading EODREPRICE fixed.
- **What the page does not say.** It never states that an intraday dip below the threshold is allowed. Close-only is
  the verdict reading, marked **risk**. The live-check figures stay from PROPSEARCH8.
- **Daily loss limit.** Option 2's DLL ($1,200 on Momentum 50K, $1,100 on Qualification 50K) counts realised AND
  unrealised P&L, and stops trading for the day. It is not a breach. Model: any trade whose worst open loss reaches
  −DLL is closed at −DLL (via `mae_usd`), otherwise net P&L is capped at −DLL. It is applied in the evaluation and
  funded phases. The DLL is removed once the Master threshold locks; that removal is ignored (conservative).
- **Streams.** Bulenox allows only "user-built tools intended solely for the account owner's personal use", so the
  strategies are **Session streams only**. Z and W are out, as in PROPSEARCH8.
- **Products, rules, fees, cells.**
  - Products: Momentum Opt 2 and Qualification Opt 2.
  - Rules, fees ($1,788/yr per user incl. the $100/mo API charge) and cells ($900/$1,300, 5 accounts, worse of
    on-time/late, choice on 2021–23): all as `scripts/bulenox_20261208.py`.
  - The only changes are `realtime_mll=False, realtime_eval=False` and the DLL treatment above.
- **Pass bar and outputs.**
  - Pass bar as FIRMFIT; coin flip on 1 account.
  - Register: the Bulenox entry's drawdown line is updated before the run.
  - Script `scripts/bulenox_eod_20261209.py`, output `docs/jx_runs/bulenox_eod_20261209.txt`. Run twice.

## Addendum C result (`docs/jx_runs/bulenox_eod_20261209.txt`)

Session streams only. Rows are 2024–26 $/yr, with max cash in brackets:

| Product | $900 | $1,300 |
|---|---|---|
| Momentum Opt 2 | −$5,040 ($15,753) | −$4,937 ($20,438) |
| Qualification Opt 2 | −$4,594 ($12,974) | −$2,994 ($10,098) |

- **Chosen cell:** Qualification Opt 2 $1,300 (choice on 2021–23). 2021–23 −$2,512, 2024–26 −$2,994, cash $10,098.
  **FAIL.**
- **Coin flip:** median −$166 (46% > 0).
- **Without the $100/mo API charge:** still −$1,794/yr.
- **Why it fails:** fixing the breach basis is not enough. The Option 2 DLL counts open losses. The fees run to
  $1,788/yr per user. Session's 2024–26 edge is too thin to cover both.

## Addendum D (2026-12-09): Jx's outside list (another assistant's directory cross-check)

**Already covered in the repo:**
- TradeFundrr and 4PropTrader: KILL in PROPSEARCH9 pass 1 (automation banned).
- PropShopTrader: unresolved after 3 render passes in PROPSEARCH8 (answers not public).
- Funded Family One: the same operator as Futureify, already in PROPSEARCH8.
- Top One Futures: bots banned in Round 3 (2026-11-20).

**Stage 0 now, on official pages, with the four LUCIDLIKE2 criteria:**
- Top One Futures: re-read, because its ruling is three weeks old.
- Imperial Trader Funding: new.

The render goes through GitHub Actions (`firm:topone2 firm:imperial`). Any survivor gets a register entry, then an
addendum with pricing, before it is run.

### Addendum D result (render `data/public/prop7_render_topone2_imperial.json.gz`, 49 pages)
- **Top One Futures: KILL. It fails two of the criteria.**
  - Criterion 2 (bots): the terms list "Using bots, Expert Advisors (EAs), or automated trading systems" as
    prohibited. The help centre says "automated trading is not allowed on any account".
  - Criterion 1 (closing balance): Elite drawdown articles say the threshold moves on end-of-day balance, but "The
    breach level is checked in real time. If your equity goes at or below it at any moment, the account is breached."
- **Imperial Trader Funding: not assessed.** All three site URLs timed out after 60 s and the help subdomain does not
  resolve. No official rules could be read, so it is not priced (rules gate). It is not counted as a pass or a kill.
- **Imperial (D2, 2026-12-09).** Jx pasted third-party claims:
  - EAs and bots are allowed on at least one plan.
  - Elite 1-step uses an EOD trailing drawdown ($3,500 on 50K) with no DLL.
  - Foundation 2-step is static with a DLL.
  - Instant uses a 5% EOD trailing drawdown.

  The official help centre is on `imperialtraderfunding.zendesk.com`; it is rendered now (`firm:imperial2`). Stage 0
  uses the four criteria, judged on the official pages only.
- **Imperial D2 result (official Zendesk, `data/public/prop7_render_imperial2.json.gz`): KILL on criterion 1 and on
  recycling.**
  - **Elite 50K:** "Your equity is not allowed to drop below your peak EOD equity - 3500 ... provided you stay above
    the hard breach limit". The floor is set at the close, but the breach is on intraday equity, as at Top One.
  - **Foundation:** the floor is static, and a DLL on intraday equity is a hard breach.
  - **Instant Funding:** "If you ... fail the account, you must wait 180 days before purchasing any new account".
    That rules out recycling.
  - Bot and Malaysia pages were not needed.

## Addendum E (2026-12-09): re-try firms whose rules were unreadable (BREACHAUDIT section 4)
- **Firms:** The5ers Futures, Hola Prime Futures, Savius, Swiss Firmup, Leeloo, OneUp and TradersYard.
- **Method:** re-render their official pages (`firm:` keys as before).
- **Stage 0:** apply the four LUCIDLIKE2 criteria on official wording only. Any survivor gets a register entry and a
  pricing addendum before it is run.
- **PropShop:** not re-tried. It failed after 3 passes because its answers are not public.

### Addendum E, first render (`prop7_render_the5ers_holaprime_savius_..._saviusllc.json.gz`)

**Unreadable again (0 text), so not assessed:** Hola Prime, Savius, Swiss Firmup.

**Leeloo: KILL on criterion 2.** The terms restrict "Unauthorized bots, scripts, APIs ... Product rules may expressly
permit specified tools". No product rule permitting a bot was found.

**OneUp: open.** Pages read, but no bot or breach wording was found. It has a monthly subscription and Trade Navigator,
ATAS and NinjaTrader on Rithmic.

**TradersYard: open, strongest lead.**
- Malaysia is explicitly eligible, but funded allocation is capped at $100K, so 2 × 50K.
- EoD trailing drawdown of 3% (Standard), set at 17:00 EST, locks at the initial balance.
- One-time fee; no daily drawdown; up to 5 funded accounts.
- Breach basis, bot policy and platform are not yet read. Terms ban "VPNs, VPS, or malicious algorithms to mask
  identity or manipulate order flow".

**The5ers Futures: open.**
- DayTrade 50K: $83 one-time, refunded at the 3rd payout; $2,000 EOD; 5 payouts max, $1,250 cap.
- Malaysia is not on its restricted-countries page.
- Automated software needs the firm's prior written approval, which means a question to the firm; that falls under
  the batched-question rule.
- Platform is BlackArrow, and it is not known whether that is the only platform. Breach basis is not yet read.

**Second render:** TradersYard futures rule articles and the The5ers futures FAQ (`firm:ty2 firm:the5ers2`).

### Addendum E, second render (`prop7_render_ty2_the5ers2.json.gz`)

**TradersYard: KILL on criterion 1.** Article 18852724 says the floor "applies throughout the trading day. If your
equity falls below the current floor, the account fails, even before 17:00. The end-of-day check only determines
whether the floor moves up." Two further clauses also count against it:
- VPN or VPS use brings a permanent ban.
- "Account churning" is prohibited.

**The5ers Futures: unresolved, not priced.** The futures FAQ articles load only by script (the category tabs gave 3
shells and no articles), so the rules gate cannot reach 0 unknown. Missing items:
- breach basis;
- daily-pause amount;
- contract caps;
- platforms (only BlackArrow is referenced).

Bots also need prior written approval. It stays in the residual list with PropShop, Hola Prime, Savius, Swiss Firmup
and OneUp.

### LUCIDLIKE2 status after addenda D and E
No new Lucid-like firm passes:
- Top One, Imperial and TradersYard: the floor is set at end of day, but the breach is on intraday equity.
- Leeloo: bots not permitted.
- Unresolved, rules not readable: PropShop, Hola Prime, Savius, Swiss Firmup, The5ers Futures, OneUp.
