# PREREG PROPSEARCH10 (2026-12-15): more prop firms that pass for Z, Topstep's ROI as the bar

Written before any figure in this file. Jx (2026-12-15): "So only 3 passes? Find more through any means … don't waste time on
rerun if it doesn't pass the first run" and "find and target those which has the same advantage as lucid since it produces
much higher roi but topstep roi is the baseline".

## Why a Z-only re-pricing is a new question
Every firm priced in PROPSEARCH8/9, EODREPRICE and LUCIDLIKE2 was judged on the cell chosen by 2021-23 among Z / W / Session.
W was chosen at most firms and failed. Jx now runs **Z only** (his decision, made before and independent of these firms), so
the Z cells were never judged as a verdict. The same 2016-26 data is reused; the strategy is fixed in advance, not picked by
result. Lucid's edge (LUCIDLIKE A) is mostly a loss limit judged on closed balance, then low/one-time fees, so close-only
firms are listed first, but every modelled firm open to Malaysia with bots allowed (or unclear, priced as allowed) is re-priced.

## Stage A: every already-modelled firm, Z only (script `scripts/propsearch10_20261215.py`)
- **Book:** Z, certain-only fills (FF.build), $900 and $1,300 risk, each figure the worse of on-time and 1 minute late.
- **Firms and models (each firm's own script, unchanged; breach basis as its register entry / BREACHAUDIT):**
  Topstep 50K (`C892.TS_RULES`, baseline), Lucid (reference), TTP Prime (reference, `ttp_reopen`, Daily Pause on),
  DayTraders EOD $99, Elevate X TrueEdge Standard (equity breach, $1,000 DLL), FTMO Futures Growth / Pro (as modelled:
  open-P&L breach; close-only reading printed as information), BluSky Launch (1 account: 3-breach rule), Boxcar Prime,
  Finotive 1-Step, TradeDay EOD / Intraday, Bulenox Opt 2 (close-only) Momentum / Qualification, FFN STEADY (verdict plan,
  Promotion Review), NextPropTrader, IQ Capital (soft DLL).
  Left out with reason: Traders Launch and Livox (Z already negative in every window on their own scripts), Goat (Malaysia
  restricted at checkout, Jx), Blueberry (BlackArrow only), E2T Access (separate engine; −$ on every cell in #882).
- **Account counts:** 1 account and the firm's cap (5; FTMO 3; BluSky 1).
- **Windows:** 2021-23 (VALIDATE) and 2024-26 (HOLDOUT, headline). Cash = max hole over both windows, worse-of.
- **Risk choice per firm:** the $900/$1,300 cell with the better 2021-23 worse-of figure at the cap count (knowable at
  2024-01). Nothing is chosen on 2024-26.
- **PASS (all three, on the chosen cell at the cap count):** 2024-26 ≥ $3,000/yr; 2021-23 ≥ $0; and ROI (2024-26 $/yr ÷
  max cash) ≥ Topstep's ROI for Z at the same risk and account count in the same run. No cash cap (Jx: Topstep ROI is the
  baseline); cash is printed.
- **Decision timing:** entries/exits from the Z book (bar-close signals); breach, payout and reset decisions inside
  `recycle()` see only trades closed so far; the risk choice uses 2021-23 only.
- **Costs:** each script's own (commission, CrossTrade $588/yr per user or the firm's API fee, FX).
- No coin flip (Z's coin flip is known: no edge; the firm structure is the payer). No repeat run for fails (Jx, 2026-12-15).

## Stage 0 for firms not yet modelled (render job, `.github/prop7_render_request.txt`, keys `ps10*`)
- Re-check the Malaysia lists of MFFU, FundedNext Futures, Tradeify, Alpha, Goat (lists change; MFFU reversed its bot ban
  in July 2025) and Apex's bot policy; directory pages for names not in the repo (10FOUR, Hong Kong, founded 2026, is one).
- KILL on: Malaysia restricted, full automation banned, not CME futures, closed. A survivor gets a register entry and is
  priced exactly as Stage A (own addendum, written before its figures).

## Records
Output `docs/jx_runs/propsearch10_20261215.txt`; ledger, CANDIDATES and NOTES_JX rows. A PASS is re-run once (identical) and
goes into Jx's one batched question with its $/yr; nothing is bought.

## Stage A result (2026-12-15, `docs/jx_runs/propsearch10_20261215.txt`, re-run identical)
First run crashed at the verdict print (no Topstep row for 3 accounts); fixed mechanically (Topstep priced at 1/3/5
accounts), table unchanged, then run twice.
| Firm (cap) | Chosen Z cell | 2021-23 | 2024-26 $/yr | cash | ROI | Topstep ROI | Verdict |
|---|---|---|---|---|---|---|---|
| **Elevate X Standard (5)** | $1,300 | 12,694 | **21,736** | 32,378 | **67%** | 49% | **PASS** |
| TradeDay EOD (5) | $900 | 973 | 7,208 | 26,112 | 28% | 25% | PASS (marginal) |
| TradeDay Intraday (5) | $900 | 1,859 | 6,190 | 24,468 | 25% | 25% | PASS (tie, marginal) |
| FTMO Pro (3), open-P&L breach | $900 | −14 | 6,303 | 15,799 | 40% | 24% | FAIL (2021-23 by $14) |
| FTMO Pro (3), close-only (info) | $900 | 7,889 | 18,448 | 13,477 | 137% | 24% | info: decided by FTMO's breach basis |
| DayTraders $99, FTMO Growth, BluSky, Boxcar, Finotive, FFN, NextProp, IQ, Bulenox Opt 2 | | | | | | | FAIL |
References (Z, 5 accounts, $1,300): Lucid $31,321 on $10,420 (301%); TTP $18,808 on $20,296 (93%); Topstep $11,679 on $23,929 (49%).
- Elevate X: the only clear new pass. Risks from its register entry: coordinated/on-behalf trading clause (Z is the friend's
  code run by Jx), high-impact news flat window in Phase 2 (NEARMISS9: Z $1,300 unaffected), $10,000 per-account cap then
  live review (modelled as account end), commission assumed $1.24/micro. 2010-15 loses ~$1.7-2.0K/yr (NEARMISS9), as all Z plans.
- TradeDay passes only because Topstep's Z $900 baseline is weak (25%); its register also has "multiple users making the
  same trades → all shut down" and the Funded-Live purchase ban. Listed, not recommended over Elevate/TTP.
- FTMO Pro: next step is FTMO's own balance-vs-equity article (render pass 2). FTMO also bans replicating decisions that
  originate from someone else (Z is the friend's algorithm): strong risk regardless of the breach basis.

## Stage 0 result (2026-12-15, render passes 1-3: `data/public/prop7_render_ps10*.json.gz`, official pages)
| Firm | Outcome | Evidence (official unless marked) |
|---|---|---|
| FundedNext Futures | KILL (unchanged) | helpfutures.fundednext.com articles 17228971 and 14274473 list Malaysia |
| MFFU | KILL (unchanged) | help.myfundedfutures.com 8229993 lists Malaysia (bots now allowed, but country decides) |
| Alpha Futures | KILL (unchanged) | help.alpha-futures.com 9523389 lists Malaysia |
| Goat Funded Futures | KILL (unchanged) | help.goatfundedfutures.com 14094470 lists Malaysia |
| Tradeify | not settled | help centre timed out (pass 1) then Cloudflare 403 (pass 3); not worked around. Third-party lists say Malaysia restricted |
| Apex Trader Funding | KILL (bots) | New EOD 50K read (one-time 30-day eval, $3,000 target, $2,000 EOD floor enforced on equity, $1,000 DLL, PA 6 payouts $1.5K-$3K, 5 days of $250, 50% consistency). Restricted list and prohibited-activities page: Cloudflare 403 (pass 3), not worked around; most third-party sources say fully automated trading is banned on PAs. Kept out; Jx can read the prohibited-activities page in his browser if he wants it re-opened |
| FTMO Futures | unsettled | balance/equity FAQ defines both terms but the rules pages (script-loaded) do not say which one the Max Drawdown uses |
| 10FOUR | KILL | 10four.com terms: Hong Kong pre-launch social trading app; its prop firm trades crypto perpetuals (moved to 10four.xyz): not CME futures |
| Elevate X Atlas (EOD trail) | not priced | price not readable (toggle click failed); Titan TrueEdge already priced |
| FundedSeat | closed (Sep 2026) | third-party (financemagnates), already in RESEARCH_PROP_DURABILITY |
| Directory sweep (damnpropfirms, tradersforge, propfirmsradar, tradetanto, algopropfirms, finseeds, fundedprogramfinder) | no futures firm new to the repo that is open to Malaysia with bots allowed | names only |

## Addendum A (2026-12-15, before any figure): combined plan, information only
Lucid 5 + TTP Prime 5 + Elevate X 5, all Z $1,300 (each firm's chosen/Jx cell), run together on 2024-26 (and 2021-23):
each firm's own account series (same models as Stage A) summed by day; one CrossTrade subscription ($588/yr) for the
user instead of one per firm; $/yr after FX; cash = max hole of the summed series. Worse of on-time and 1 min late.
No verdict (each firm was judged in Stage A). Script `scripts/propsearch10_combo_20261215.py`.

### Addendum A result (information, `docs/jx_runs/propsearch10_combo_20261215.txt`)
Lucid + TTP + Elevate X, 5 accounts each, Z $1,300, run together: **2024-26 +$73,040/yr**, 2021-23 +$45,573/yr; cash
hole $27,561 if started 2024-01, **$56,780 if started 2021-01** (the 2021-23 start loses at all three firms together).
Per firm (before CrossTrade): Lucid $31.9K, TTP $19.4K, Elevate $22.3K (2024-26).

## Addendum B (2026-12-15, before any figure): bigger accounts at the three passing firms, Z only
Question: does a 100K or 150K account at Lucid, TTP Prime or Elevate X earn more for Z than the 50K already chosen?
(#879 tested Lucid 100K/150K on Jx's own streams only; Z was never priced on bigger accounts.)
- Firms and rules (official pages):
  - Lucid 100K/150K: the #879 register values (`scripts/lucid_levers_879_20261208.SIZES`, base price), same Lucid
    pipeline as Addendum A (recost "A", DLL per size, `L.plan`/`L.series`).
  - TTP Prime 100K / 150K (thetradingpit.com/futures, render ttp2): $189 / $289 one time, reset $149 / $229, max drawdown
    $3,000 / $4,500 close-only, Daily Pause $2,000 / $3,000, target $6,000 / $9,000, Earning contracts 30/40/50 and 50/70/100
    micros by profit (0, $2,500, $5,000), reward 50% of profit capped $2,500 / $3,000 every 7 days, 5 days of $150. Every
    other term as the 50K model (`scripts/ttp_reopen_20261209.RULES`).
  - Elevate X Titan TrueEdge 100K / 150K (elevatexfutures.com): $50.20 / $71.80 a month (5-account price), reset
    $107 / $152, activation $80 / $107, payout $3,500 / $5,000 per session, cap $17,500 / $25,000 per account, buffer
    $103,500 / $155,000. Target, trailing loss and daily loss limit are taken from the official render (pass 5); **if any
    of them is not shown on an official page, Elevate 100K/150K is not priced.**
- Strategy and risk: Z, risk per trade from {$1,300, $1,950, $2,925} (50K risk scaled by the 100K/150K loss-limit ratio).
  Each firm's size and risk are chosen together by the 2021-23 figure (worse of on-time and 1 min late); 2024-26 read once.
- Accounts: 5 per firm (each firm's cap). Costs, FX and CrossTrade as Stage A / Addendum A.
- Decision timing: unchanged from Stage A (every trade decision uses only past data; size/risk chosen on 2021-23 only).
- PASS (per firm): chosen bigger cell has 2021-23 >= 0, 2024-26 $/yr above the same firm's 50K Z $1,300 x5 figure from the
  same script, and ROI (2024-26 $/yr / max cash 2021-26) >= Topstep's Z ROI (49%, Stage A). A pass replaces the 50K at that
  firm (the account caps count accounts of every size together).
- Script: `scripts/propsearch10_sizes_20261215.py`. Fails are not re-run.

### Addendum B result (`docs/jx_runs/propsearch10_sizes_20261215.txt`, single run: fails are not re-run)
| Firm | Chosen bigger cell (by 2021-23) | 2021-23 | 2024-26 $/yr | Cash | ROI | 50K Z $1,300 | Verdict |
|---|---|---|---|---|---|---|---|
| Lucid | 150K, $2,925 | 6,886 | 17,152 | 84,866 | 20% | 31,321 on 11,033 (284%) | FAIL |
| TTP Prime | 100K, $2,925 | 9,129 | 11,930 | 43,569 | 27% | 18,808 on 20,296 (93%) | FAIL |
| Elevate X | not priced | | | | | 21,736 on 32,378 (67%) | official target/loss/DLL not read yet (render pass 5) |
Every 100K/150K cell at Lucid and TTP needs $38-85K cash and most lose in 2021-23: the bigger loss limit is not enough
for Z at the scaled risk, and at $1,300 the slower target and fewer payouts cost more than the extra room saves. Keep 50K.

## Stage 0, render passes 4-5 (2026-12-15; `prop7_render_ps10dir2.json.gz`, `prop7_render_ps10dir3_ps10elite_ps10elev100_ps10velo.json.gz`)
| Firm / source | Outcome | Evidence |
|---|---|---|
| FuturesElite (Quantum SRL, Italy) | KILL (bots, recycling) | Official FAQ "Allowed and prohibited trading practices" (updated 13 Oct 2026): "Not allowed: Fully automated trading with AI or bots" and "Account flipping and rolling: ... buying many accounts and gambling until one hits". Malaysia is **not** on its 10 Dec 2026 restricted list (third-party H2T was wrong); Elite plan breach is on the daily close (Lucid-like), $1,200 optional DLL - but the bot and rolling bans decide |
| Velotrade | KILL | velotrade.com: perpetuals prop (prices from KuCoin), not CME futures |
| Vest Markets (whichprop) | KILL | no API on any Evaluation/Funded account (third-party summary of its terms); not a CME futures prop with NinjaTrader |
| Elevate X 100K/150K | not priced | official pages show price, payout per session ($3,500/$5,000), caps ($17,500/$25,000) and buffers ($103,500/$155,000) but not the target, trailing loss or DLL (size toggle cannot be clicked by the renderer; terms PDF is a download). Prereg rule: not priced. Lucid and TTP 100K/150K both fail by wide margins (Addendum B) |
| PropFirmMatch Malaysia list (19 firms), CrossTrade (17), propfirmcorner (31), whichprop (25), prop-memo (28), trackytrade (16), pipback/proptradingvibes/miltraders EOD lists | no new firm | every name already settled in the repo |
| propfirmmap platform lists (Volumetrica/NinjaTrader/Tradovate/Rithmic) + FundedFast Volumetrica list | **27 names new to the repo** | 18th Street Trading, Astrofund, Atlas Funded, BestProp4U, CypherTicks, DojoTraders, Emerge Profit, FLI Capital, FundedHero Futures, Iceberg Funding, Kingdom Wealth Funding, Lvlup Futures, Miltraders, NETRICO, PropEd Capital, PropTime USA, Shark Futures, Solo Clash, Sparrow Funding (Talon Futures), TradePath Funding, TradeSport, Trader on the Street, Uzo Markets, Veridium Trading, Vertex Funding, Winbance, Zenit Funding (+ YRM Prop, not selling per prop-memo). Official sites rendered in passes 6a/6b |

## Stage 0, render pass 6a (2026-12-15; `prop7_render_n18th_..._ps10pfm.json.gz`, official sites)
| Firm | Outcome | Evidence (official unless marked) |
|---|---|---|
| **FundedHero Futures** | **open: Lucid-like** | fundedherofutures.com/rules/end-of-day-trailing-drawdown-rule: "Only your end-of-day balance is checked against the drawdown level. Intraday swings don't count." CME futures; NinjaTrader 8 via its free "FundedHero Connect" add-on (copies NT8 trades to the account); one-time fees, Hero ZERO/Hero X no activation fee; positions closed 4:10 PM ET. Bot policy, account cap, countries, Hero X funded terms: render pass 7 |
| **18th Street Trading** | open | trade18th.com: CME futures, Rithmic (NinjaTrader mentioned), "permits traders to use their own automated strategies, subject to its prohibited trading policy"; only OFAC countries excluded (Malaysia eligible); 5% EOD trailing loss; four simulated phases with payouts from Phase 1, then Live; Prop Account LLC affiliate (same back office as Elevate's sister brand: breach basis to check). FAQ answers collapsed: pass 7 (expanded) |
| FLI Capital | open | Tickblaze / Rithmic / Volumetrica; terms: "expert advisors, automation tools ... used entirely at your own risk". Rules/countries: pass 7 |
| Miltraders | KILL (bots) | miltraders.com/terms 11.1: automated trading prohibited; allowed only on ALGO accounts, which "never give rise to a Payout" |
| Atlas Funded (futures) | KILL (no bot path) | EAs allowed (rules s.13), but futures trade only on Volumetrica, HyperProp, Tradara or Atlas Pro (no NinjaTrader/Rithmic/Tradovate route for our bot). Note: Atlas Access Futures = $5 challenge, funded fee ($249 50K) only after a pass; re-open if a NinjaTrader route appears |
| CypherTicks | KILL (no bot path) | Volumetrica DeepChart only; $109/month; "EOD trailing balance based drawdown" |
| Lvlup Futures | KILL (no bot path) | Volumetrica only (directories: Volumetrica sole platform) |
| BestProp4U | KILL | cTrader (forex/CFD); terms ban "automated trading systems (EAs) or third-party strategies that facilitate copy trading" |
| Emerge Profit | not read | Cloudflare check page; not worked around |
| Astrofund | not read | empty pages (135 chars) |

## Stage 0, render pass 6b (2026-12-15; `prop7_render_npropedc_..._nyrm.json.gz`, official sites)
| Firm | Outcome | Evidence (official unless marked) |
|---|---|---|
| Shark Futures | KILL (Malaysia) | official help article 13934578 lists Malaysia as a restricted country |
| TradeSport | deprioritised | trailing loss follows intraday equity (no Lucid-like edge) |
| Veridium Trading | deprioritised | intraday equity trailing |
| Uzo Markets / Zenit Funding | KILL (no bot path) | MT5 / ATAS / Volumetrica only, no NinjaTrader/Rithmic/Tradovate route |
| YRM Prop | KILL | not selling |
| Trader on the Street | not read | no rules on rendered pages |
| **PropEd Capital** | open (breach basis unknown) | Sanctions-list countries only (Malaysia OK); "EAs / Bots / Automated" among allowed styles; max 5 funded accounts; bans coordinated hedging incl. opposite NQ/ES across own accounts. Standard Eval 50K $175, $2,000 EOD drawdown, $0 buffer, 40% consistency, 80% split, payout min $500 / cap $2,000 biweekly. Platform Onyx/Nexus Connect (browser); terms: "Traders may use supported third-party Rithmic screens at their own cost" (NinjaTrader-over-Rithmic plausible, not named). Breach timing "per account agreement" (not public) |
| PropTime USA | open (odd) | OFAC only; automation allowed on Funded Futures; four phases, 9% target each, 5% trailing on EOD balance, 14 idle days = breach; DXFutures/Volumetrica, Rithmic on request for $100 (Prop Account LLC back office) |
| Winbance | open | NinjaTrader/Quantower/R|Trader via Rithmic; one-time payment; rules/countries not on rendered pages |

## Addendum C (2026-12-15, before any figure): PropEd Capital Standard Eval 50K, Z
Source: propedcapital.com official pages rendered in pass 6b (plans/standard-evaluation, faq/drawdowns, consistency-rule,
withdrawal-buffer, payouts-profit-splits, trading-rules, evaluation-queueing, live-funded-accounts, blacklist-ban-policy,
restricted-countries, terms).
- **Model** (`XFARules` from LucidFlex 50K with PropEd's values): one-time $175, re-buy $175 after a breach (no reset
  product shown), no activation fee, no monthly; target $3,000; $2,000 EOD trailing loss, locks at the start balance once
  the peak reaches +$2,000 (lock level not published: assumption); 50 micros max (5 minis); evaluation consistency 40%
  (best day <= 40% of profit); evaluation passes on unrealised P&L (realtime_eval=True, official); no daily loss limit
  shown (none modelled); funded: $0 withdrawal buffer (payout = profit up to the cap), cap $2,000, min $500, every 14 days
  (biweekly), 40% funded consistency plus 5 winning days of $150 (days not published: Lucid's count as assumption),
  80% split, account retired after 4 payouts (live review; the live account's value is ignored).
- **Breach basis:** "EOD" with timing "per account agreement" (not public). Priced as if allowed (close-only,
  realtime_mll=False, the Lucid reading) for the verdict; the open-P&L reading is printed as information.
- **Book, windows, risk choice, costs, PASS bar:** exactly Stage A ($900/$1,300 chosen on 2021-23 at 5 accounts, the
  firm cap; worse of on-time and 1 min late; CrossTrade $588/yr; FX; PASS = 2024-26 >= $3,000/yr, 2021-23 >= 0, ROI >=
  Topstep's Z ROI at the same risk and count, computed in the same run).
- **Decision timing:** as Stage A; payout/breach/re-buy decisions inside `recycle()` see only closed trades and the
  day's close.
- **Known unmodelled risks (stated, not priced):** a live move closes all sim accounts ("You cannot hold sim-funded accounts
  while a live account is open"); NinjaTrader is not named (only "supported third-party Rithmic screens"); hedging rule
  bans opposite NQ/ES across own accounts (Z on 5 accounts is same-direction: no conflict).
- A PASS goes into Jx's one batched question (breach timing, NinjaTrader route, live-move rule) with its $/yr.
- Script `scripts/propsearch10_proped_20261215.py`, output `docs/jx_runs/propsearch10_proped_20261215.txt`.

### Addendum C result (2026-12-15, `docs/jx_runs/propsearch10_proped_20261215.txt`, single run: FAIL, no repeat per Jx)
| Plan | Risk | 2021-23 | 2024-26 | Cash | ROI | Topstep ROI | Verdict |
|---|---|---|---|---|---|---|---|
| PropEd 50K close-only | $900 (chosen) | −6,842 | 2,157 | 44,271 | 5% | 25% | FAIL |
| PropEd 50K close-only | $1,300 | −10,261 | 7,169 | 54,526 | 13% | 49% | — |
| PropEd 50K open-P&L (info) | $900 | −14,764 | −4,702 | 56,497 | −8% | | info |
Sanity check (scratch, on-time $1,300 book, information only): LucidFlex's own rules through the same pricer give 2024-26
+$36.4K; PropEd with Lucid's $80 price gives +$3.6K / +$19.9K. The $175 re-buy per breach is the main cost.

## Stage 0, render pass 7 (2026-12-15; `prop7_render_nfhero2_n18th2_nfli2.json.gz`, official sites)
| Firm | Outcome | Evidence (official) |
|---|---|---|
| FundedHero Futures | KILL for Z (bot policy) | /rules/can-i-automate-my-trading: allowed only "A bot or EA built on your own strategy and your own code" with active monitoring; "If multiple accounts are detected running the same strategy, those accounts may be breached"; /rules/can-i-copy-trade: "Automated trading, group trading and reverse trading (these stay strictly prohibited)". Z is the friend's code on 5 accounts. (Facts kept: close-only EOD breach, 10 accounts / 5 funded, Hero X 50K target $3,000, DD $2,000, eval reset $83, funded reset $599, 5 winning days of $150, 60% of profit up to $2,000, 90% split, 30-second hold rule.) |
| 18th Street Trading | KILL for Z | FAQ: automation "Yes, if the strategy is your own ... Purchased, third-party or off-the-shelf strategies ... are prohibited"; "NinjaTrader is not currently available"; one account per size. (50K $525, 9% target per phase, 5% EOD, fixed phase payouts $1,000/$1,500/$1,500/$3,000.) |
| FLI Capital | KILL | 50K $162.50 **per month**; one assessment per size per Step framework; third-party / off-the-shelf strategies not permitted on funded; 50% withdrawal limit and 6-8% processing fee per payout; Tickblaze/Rithmic/Volumetrica |
Pattern: the 2026 entrants increasingly allow bots only when the strategy and code are the trader's own; Z (the friend's
code) fails that wording. A firm with that wording stays out for Z (compliance first).

## Stage 0, render pass 8 (2026-12-15; `prop7_render_ps10news_nwinb2.json.gz`)
| Source / firm | Outcome | Evidence |
|---|---|---|
| Winbance | KILL (bots) | help.winbance.com "Which trading platforms are compatible?": "Bots and automated trading are not allowed, even if your platform supports them" |
| NinjaTrader news (NT Technologies prop brands), PropFirmMatch announcements p1-3, tradersforge, thefalconai, alphatradecircle, propfirmsradar, finseeds, thepropfirmguide, fundedtrading, damnpropfirms, crosstrade guide | no new futures firm | every name already settled (TradeDay one-time pricing already in Stage A; FFF/Futureify Malaysia; Top One bots banned; AquaFunded manual only; FundedNext Malaysia; Traders Launch Z negative; FXIFY no bots; Swiss Firmup no NinjaTrader). PineX Capital (Germany) is a CFD firm |

## Addendum D (2026-12-15, before any figure): PropTime USA "Funded Futures" 50K, Z
Source: proptime-usa.com official pages (pass 6b): futures-evaluation, faq, can-i-use-automated-strategies, rules.
- **Access:** OFAC-only exclusion (Malaysia eligible); "Automated strategies are permitted on ... Funded Futures, subject to
  the Prohibited Trading policy" (no own-strategy clause on PropTime's pages; its sister brand 18th Street has one: risk);
  platform DXFutures/Volumetrica, Rithmic on request for $100 (NinjaTrader over Rithmic: not named, risk).
- **Product (50K):** four simulated phases, each from a fresh $50,000 balance: target 9% ($4,500); 5% ($2,500) trailing on
  the end-of-day balance, locking at the start balance after a 5% gain (lock per 18th Street's identical sheet: assumption);
  25% consistency (best day <= 25% of phase profit) and at least 4 trading days; 60 calendar days per phase from the first
  trade (expiry = fail); 30 micros max; fixed phase payouts $1,000 / $1,500 / $1,500 / $3,000 paid on completion (no
  split); live stage after phase 4 ignored (account ends); no resets: a breach or expiry = buy a new plan.
- **Price:** verdict at the current CHRISTMAS26 price $288.75 + $100 Rithmic per plan; list $525 + $100 printed as info.
- **Replay (executable, day by day, `scripts/propsearch10_proptime_20261215.py`):** trades in exit order; P&L scaled by
  min(contracts, 30)/contracts; at each day's close: breach if close-only balance <= floor (verdict) — information variant
  breaches when balance − MAE while a trade is open <= floor; then phase complete if balance >= target, best day <= 25%
  of profit and >= 4 trading days; then 60-day expiry. Every decision uses only trades closed so far that day.
- **Book, windows, risk choice, accounts, costs, PASS bar:** Stage A exactly (Z $900/$1,300 chosen on 2021-23; worse of
  on-time and 1 min late; 5 accounts priced (per-person cap $1M of evaluation plans; one-per-size not stated for Funded
  Futures: as-if-allowed); CrossTrade $588/yr; FX; PASS = 2024-26 >= $3,000/yr, 2021-23 >= 0, ROI >= Topstep's Z ROI at
  the same risk/count in the same run). 1-account figures printed as information (the one-per-size reading).
- A PASS goes into Jx's batched question (account count per size, own-strategy wording, NinjaTrader via Rithmic).

### Addendum D result (2026-12-15, `docs/jx_runs/propsearch10_proptime_20261215.txt`, single run: FAIL, no repeat per Jx)
| Plan (5 accounts) | Risk | 2021-23 | 2024-26 | Cash | ROI | Verdict |
|---|---|---|---|---|---|---|
| close-only, promo $388.75 | $900 (chosen) | −14,106 | −3,922 | 56,342 | −7% | FAIL |
| close-only, promo | $1,300 | −19,382 | −7,653 | 70,191 | −11% | — |
| close-only, list $625 (info) | $900 | −31,442 | −19,611 | 98,867 | −20% | info |
| open-P&L breach, promo (info) | $900 | −19,015 | −6,673 | 61,091 | −11% | info |

## Stage 0, render pass 9 (2026-12-15; `prop7_render_ps10ftmo3.json.gz`): FTMO Futures breach basis
FTMO's futures rules page again rendered without its script-loaded rule text (2.8K chars; FAQ lists only question titles).
Not settled from an official page. Third-party summaries of that page (search result, newyorkcityservers.com,
fundedtrading.com) quote it as an end-of-day trailing limit "which your account equity (i.e., Balance + Open Positions
P&L – Commissions) cannot hit at any point": the open-P&L reading, under which FTMO Pro FAILS for Z (2021-23 −$14).
Status unchanged: FTMO Pro stays in Jx's pending question (close-only reading $18.4K/yr on $13.5K), now marked
"likely equity (third-party)", plus FTMO's ban on replicating decisions that originate from someone else (Z).

## Addendum E (2026-12-15, before any figure): FundedHero Hero X 50K with Jx's own session streams, one per account
Why: FundedHero (close-only EOD breach, Malaysia not named as restricted, NinjaTrader 8 via its free Connect add-on) allows
"A bot or EA built on your own strategy and your own code" that is actively monitored, and breaches "multiple accounts
... running the same strategy". Z fails that wording; Jx's five #829 session streams are his own code and are five
different strategies, so one stream per account fits it. The copy-trade page's "Automated trading ... strictly prohibited"
(listed under copying between different users) is a stated risk.
- **Book:** the five #829 session streams (`FF.accounts("Session", risk, late)`, certain-only fills, no cross-hedge
  filter), one per account, scaled to $900 / $1,300; worse of on-time and 1 min late.
- **Model (XFARules, official FundedHero pages, pass 7):** price $135.80 (Hero X 50K list $388 with HOLIDAYHERO 65% off;
  list $388 printed as info), evaluation reset $83, no activation, no monthly; target $3,000; $2,000 trailing on the 6 PM
  ET closing balance, never decreasing, no lock (close-only, realtime_mll=False); evaluation consistency 50%; 40 micros
  max; no daily loss limit; funded: same $2,000 close-only trailing until the first payout, then the floor is the start
  balance (Hero Live example in the "Trailing withdrawable balance" policy; applied to Hero X as the as-if-allowed reading;
  never-locking printed as info); 5 winning days of >= $150 per payout; payout = 60% of profit since the last payout, up
  to $2,000; no minimum; 90% split; 5 funded accounts max. Engine: new mechanical XFARules flag `payout_share_since`
  (payout share applied to profit since the last payout; default off, existing results unchanged).
- **Info lines:** list price; floor never locks; the share of profitable trades closed in under 30 s (the 30-second rule).
- **Risk choice, windows, costs, bar:** Stage A (risk on 2021-23; CrossTrade $588/yr; FX; PASS = 2024-26 >= $3,000,
  2021-23 >= 0, ROI >= Topstep's ROI for the same session streams at the same risk and 5 accounts, same run).
- Script `scripts/propsearch10_fhero_20261215.py`; a PASS goes into Jx's batched question (own-code / monitoring wording,
  copy-page conflict) with its $/yr.

### Addendum E result (2026-12-15, `docs/jx_runs/propsearch10_fhero_20261215.txt`, re-run identical)
| Plan (5 accounts, one stream each) | Risk | 2021-23 | 2024-26 | Cash | ROI | Topstep ROI | Verdict |
|---|---|---|---|---|---|---|---|
| Hero X promo $135.80, floor locks after payout | $900 (chosen) | 4,057 | 7,239 | 4,211 | 172% | 87% | **PASS** |
| same | $1,300 | 2,768 | 8,823 | 9,122 | 97% | 121% | — |
| list $388 (info) | $900 | 80 | 3,194 | 8,982 | 36% | | info |
| floor never locks (info) | $900 | 1,757 | 2,923 | 4,634 | 63% | | info |
30-second rule: 0 of 6,822 stream trades closed in profit within 30 s. Rules gate: blocked (malaysia_access unknown;
8 risks incl. own-code + monitoring wording, copy-page conflict, floor lock reading, promo price). Not counted in any plan
until the restricted-country list is read (render pass 10).

## Stage 0, render pass 10 (2026-12-15; `prop7_render_nfhero3.json.gz`): FundedHero access and conduct
- Restricted-country list: not on any official page rendered (who-can-trade in 8 languages, terms, privacy, fundedhero.com;
  the sign-up dashboard renders empty). Malaysia stays **unknown** → the rules gate blocks the product. Per Jx's
  2026-12-08 rule it goes into the one batched question with its $/yr (Addendum E: $7.2K/yr on $4.2K cash).
- Prohibited practices (official): account cycling "recklessly blowing accounts and buying new ones to hit one lucky
  trade" (risk: the plan re-buys after breaches at normal risk); hedging across own accounts "even in technically
  different markets" (streams are cross-hedge filtered); ultra-short scalping < 2 min (0.0-0.2% of stream trades; median
  holds 67-167 min); logins must come from the profile address, travel reported before trading, VPN = termination.

## Jx decisions (2026-12-15 evening)
- **FundedHero Malaysia:** Jx: "count as pass for Malaysia since it points that way" (no published restricted list; nothing
  names Malaysia). Register `malaysia_access` set to risk (not unknown); the gate no longer blocks. **Addendum E PASS
  counts:** FundedHero Hero X 50K with Jx's five session streams, one per account, $7.2K/yr 2024-26 on $4.2K cash (172%).
  Remaining risks: own-code bot page vs copy-trade page ("automated trading ... strictly prohibited"); floor-after-payout
  example is Hero Live; account-cycling clause; promo price (list fails the bar).
- **FTMO Futures Pro:** Jx's pasted review quotes FTMO's official futures rules: "Your account equity (Balance + Open
  Positions P&L − Commissions) cannot hit the Maximum Drawdown Limit at any point." That is the open-P&L reading already
  modelled in Stage A → **FAIL** (2021-23 −$14). The close-only info line is void; FTMO leaves the pending question.

## Stage 0, render pass 11 (2026-12-16; `prop7_render_nice_ntpath_nsparrow_nvertex_ndojo_nkingdom_nnetrico.json.gz`, official sites)
| Firm | Outcome | Evidence (official unless marked) |
|---|---|---|
| Elevate X Atlas (re-read, pass 5 data) | not priced (no gain for Z) | Atlas trails at the session close, Titan after each closed winning trade: for Z (one trade a day) the floor moves the same. Atlas drops the $1,000 daily pause in Phase 2 (losses at $1,300 risk run to the stop) and adds a paid Phase 2 reset; Atlas price not readable. Cannot beat the Titan pass for Z |
| Iceberg Funding | same as PropTime (FAIL by analogy) | Futures 4-Phase Challenge: 9% target/phase, 5% trailing on EOD balance, 25% consistency, 60 days/phase, 3/30 contracts on 50K, fixed payouts $1,000/$1,500/$1,500/$3,000, one funded account per size; OFAC-only countries; automated strategies allowed; Rithmic/DXFutures/Volumetrica. Price not shown. PropTime (same programme) failed Addendum D by −$14K (2021-23) |
| TradePath Funding | **open** (Prop Account LLC menu) | OFAC-only; automation allowed except "signal services ... any other method that bypasses individual strategy" (risk for the friend's code, like Elevate's on-behalf clause). Futures plans: Funded Futures (4-phase, as Iceberg), One Step Futures Assessment ($159.99/mo at 25K, 6% target, payout on demand), **One Step Basecamp** (one-time, 6% target, 2.5% DLL, **5% EOD trailing**), **Two Step Trailhead** (one-time, 4%+3%, 3% DLL, 5% EOD trailing), One Step Summit (9%, 2.5% static), Instant Ridge (3% EOD trail, 60/40). 50K prices and breach basis: pass 12 |
| NETRICO, Sparrow (Talon), Vertex, Kingdom Wealth | same back office (propaccount.com dashboards) | same plan family; NETRICO FAQ: drawdown trails closed balance, breach when equity touches it (open-P&L breach); first withdrawal on demand, then 30 days, drawdown locks at start after a withdrawal |
| DojoTraders | not read | 403 on every page; not worked around |

## Stage 0, render passes 12-13 (2026-12-16; `prop7_render_ntpath2.json.gz`): TradePath / Prop Account LLC futures plans at 50K
| Plan (50K) | Outcome | Evidence (tradepathfunding.com/plans, official) |
|---|---|---|
| One Step Basecamp | KILL (no bot path; fails by analogy) | $275.40 with code (list $459), one-time, **no resets**; $3,000 target; $1,250 DLL hard breach; 5% EOD trail in eval ($2,500), 4% funded ($2,000), "does not trail intraday", stops at start; 40% consistency; 3/30 contracts; first 3 payouts capped at $1,500 before the 80% split; automated strategies allowed. **Platforms DXFutures, TickBlaze or Volumetrica only** (no NinjaTrader/Rithmic/Tradovate route for our bot, same rule as Atlas Funded and CypherTicks). Economics: PropEd ($175 re-buy, same EOD $2,000 shape) already failed Addendum C; a $275 re-buy is worse |
| Two Step Trailhead | KILL (same) | $191.40 (list $319); 4% + 3% steps; 3% DLL hard breach; same EOD trail, payouts and platforms |
| One Step Summit | KILL | 2.5% static drawdown ($1,250 on 50K) is below one Z loss at $900 plus a second; 70/30 split; same platforms |
| One Step Futures | KILL | trailing **intraday** drawdown (trading-objectives table) |
| Funded Futures (4-phase; also Iceberg, PropTime) | FAIL by analogy | $317.99 (list $529.99): the PropTime programme, which failed Addendum D |
Pass 11-13 conclusion: every unread white-label name (Iceberg, TradePath, NETRICO, Sparrow/Talon, Vertex, Kingdom Wealth) sells the
same Prop Account LLC futures menu; none passes for Z. DojoTraders (403), Emerge (Cloudflare), Tradeify (Cloudflare) stay unread.

## Stage 0, render pass 14 (2026-12-16; `prop7_render_plat14.json.gz`): platform partner lists
ProjectX, Quantower, Rithmic, NinjaTrader, Volumetrica, Tickblaze, WealthCharts partner pages: 404 (no public list). Tradovate's
"Find a Prop Firm" page lists 28 firms; 27 are already settled in the repo ("FN Futures" = FundedNext Futures, settled). The one gap:
**Legends Trading** ("EOD Max Trailing Loss & No Daily Loss Limit", 70% off evaluations) was killed in #856/LUCIDLIKE only because
the wrong domain (legendstrading.com) returned an empty page. Its official domain is thelegendstrading.com: render pass 15.

## Stage 0, render passes 15-16 (2026-12-16; `prop7_render_nlegends.json.gz`, `prop7_render_nlegends3p.json.gz`)
Legends Trading Group (Calabasas CA; thelegendstrading.com, official home/plans pages):
- 50K Apprentice $59/mo list, **$41.30/mo with the current code**, activation $74; $3,000 target; **$2,000 EOD trailing max loss**
  ("We calculate your Max Drawdown at the end of each trading day"); **no daily loss limit**; no consistency in the evaluation;
  pass in 1 day; max 2 contracts / 20 micros. Master (funded sim): 30% consistency ("If you exceed it, we adjust the extra, no
  account deactivation"), payouts up to twice a month after the consistency rule is met, 90/10 split, live after the 2nd payout.
- **Not readable:** bot/automation policy, countries, breach basis (closed balance vs open P&L touching the EOD floor), payout
  min/cap/buffer, reset price, account cap. All live on knowledge.thelegendstrading.com, which serves a Cloudflare
  "security verification" page (403); not worked around. Third-party: Trustpilot 3.8 from 302 reviews (payouts made; one
  reviewer held 10 accounts); propfirmmap blocked; whichprop/propfirmmatch have no page.

## Addendum F (2026-12-16, written before any figure): Legends 50K Apprentice, kill-only upper bound
- Question: could Legends 50K be a Lucid-like pass for Z even on the most favourable reading of every unread rule? If NOT,
  Legends is dropped silently (Jx rule 2026-12-08). If it does, it enters the one batched question with the unread rules
  listed; it is NOT a pass (no official rules gate).
- Rules (official where read; favourable assumptions marked A): target $3,000; EOD trailing $2,000 in both phases, locks at start
  after +$2,000 (A) and on the first payout (A); **close-only breach** (A, the Lucid reading); no DLL; eval consistency none;
  funded consistency 30% of profit (best day) with payout after 1 day of the rule met (A: no winning-day count); payouts every
  14 days (twice a month), no minimum, **no cap, no buffer** (A); split 90%; 20 micros cap in both phases; monthly $41.30 (promo)
  and $59 (list), reset = one month's fee (A), activation $74; CrossTrade $588/yr; 5 accounts (A, as other firms).
- Strategy/risk: Z, $900 and $1,300, chosen on 2021-23 (worse of on-time and 1 min late); 2024-26 read once. Topstep 50K baseline
  from the same script (FF.price). Decision timing: unchanged from Stage A (every trade decision uses only past data; the
  engine sees each day's trades in order; risk chosen on 2021-23 only).
- Kill-only bar: KILL if the upper bound fails any of 2024-26 >= $3,000/yr, 2021-23 >= 0, ROI >= Topstep's ROI at the same risk.
  Open-P&L breach printed as info. Script `scripts/propsearch10_legends_20261216.py`; single run if it fails.

### Addendum F result (`docs/jx_runs/propsearch10_legends_20261216.txt`; verdict rows identical on 2 runs)
| Reading | Risk | 2021-23 | 2024-26 $/yr | Cash | ROI | Topstep ROI |
|---|---|---|---|---|---|---|
| Upper bound, promo (verdict) | $1,300 | 3,833 | 40,622 | 25,140 | 162% | 49% |
| Upper bound, list $59 (info) | $1,300 | 751 | 37,691 | 32,928 | 114% | 49% |
| Upper bound, open-P&L breach (info) | $1,300 | 2,731 | 18,190 | 26,379 | 69% | 49% |
| Post-hoc info: $2,000 cap, 50% of balance (+/- 5 days of $150: same) | $900 | 861 | 13,932 | 20,322 | 69% | 25% |
| Post-hoc info: same + open-P&L breach | $900 | -278 | 1,435 | 22,387 | 6% | 25% |
**Survives the kill-only bar. Not a pass:** 14 of 22 rule categories are unread (rules gate). The deciding unknowns are the breach basis
(close-only vs open P&L touching the EOD floor) and the bot/country policy: with open-P&L breach plus Topstep-like payouts it fails.
Per Jx's 2026-12-08 rule it goes into the one batched question (bots for third-party NinjaTrader code, Malaysia, breach basis, payout cap).
Cash ($20-25K) is above Lucid's $11K for the same Z: the 20-micro cap and $2,000 trail make busts more frequent.
**Update 2026-12-16 (Jx): Malaysia is not allowed at Legends -> KILL.** Dropped from the batched question.

## Stage 0, render pass 18 (2026-12-16; `prop7_render_ps10new18.json.gz`): new-firm lists, web search
Web search (new futures firms Nov-Dec 2026) + Phidias "new futures prop firms", PropFirmMatch announcements p1-2, PropNavi:
| Firm | Outcome | Evidence |
|---|---|---|
| Axis Funded (ACG Technology, SVG/UK) | KILL | axisfunded.com: CFD/FX on Match-Trader (not CME futures); "EAs or algorithmic bots ... are not permitted on any AXIS account type" |
| Gladiator Futures | KILL (no site) | gladiatorfutures.com does not resolve; only a third-party April 2026 price listing |
| Take Profit Trader EOD PRO (23 Nov 2026) | unchanged KILL | product change only; terms still want "discretionary traders, not automated trading robots" |
| Top One Launchpad X-HYPER, FFF CHOICE, FundedNext Lab drops, E2T Access, TradeDay one-time | unchanged | Top One/FFF bots banned; FundedNext lists Malaysia; E2T Access priced in #882; TradeDay one-time priced in Stage A |
| Phidias (50K Fundamental OTP $116 on promo to 23 Dec, $2,500 EOD, no DLL, Rithmic) | re-check bot rule | #861 kill rests on a 21 Nov crawl ("semi-automated with active management"): render pass 19 reads the current rules |

## Stage 0, render pass 19 (2026-12-16; `prop7_render_phidias2.json.gz`): Phidias re-check
phidiaspropfirm.com/rules (current): "3. No Automated / HFT Trading: The use of robots, fully automated trading algorithms, or any other
form of automated trading is not permitted. Only semi-automated software is permitted, provided the trader actively monitors and
manually adjusts all trades." -> **KILL unchanged** (Malaysia is not on its restricted list; EOD $2,500 on realized balance; max 5 CASH).
**PROPSEARCH10 search status (2026-12-16):** every name from the directories, platform partner lists, announcement feeds and web search is
settled. Unread only behind Cloudflare/403: DojoTraders, Emerge Profit, Tradeify rule pages. No new pass beyond Elevate X (Stage A).

## Stage 0, Jx's pasted screening (2026-12-16; third-party, not official pages) + render pass 20
Jx pasted an outside screening. Standard adopted (matches ours): a firm counts only if (1) Malaysia explicitly permitted, (2) own-coded
NinjaTrader automation explicitly permitted, (3) breach on end-of-day balance only; unverified firms never enter plan figures.
Exclusions it lists (third-party, recorded as such): Tradeify (Malaysia), Hola Prime Futures (bots), Emerge Profit (bots), Savius
(third-party bots), E8 (automation), Apex (automation), The5ers Futures (futures FAQ bans algos), Alpha Funded (Malaysia, automation),
NexGen (inactive), Precision Funding (closed), Gladiator (no firm), Legends and Goat (Malaysia). All were already unpriced or KILL here.
To investigate (its list): Swiss Firmup, DojoTraders, PropShopTrader, Elevate X Atlas, Imperial Trader Funding, Humble Futures Funding,
OneUp Trader. Render pass 20 retries their official domains as given (no workaround of any security check).

### Render passes 20-22 result (`prop7_render_unver20`, `..humble21_humble21p_pst21`, `..hum22_pst22_pst22p`), official pages, against the 3-check standard
| Firm | Verdict | Evidence |
|---|---|---|
| Swiss Firmup | unverified (403) | swissfirmup.com returns 403 on every page; not worked around |
| DojoTraders | unverified (403) | dojotraders.com 403 |
| Imperial Trader Funding | KILL (no site) | imperialfunding.com is a California mortgage lender |
| Humble Futures Funding | **KILL (checks 2 and 3)** | FAQ (site bundle): "Use of automated trading bots or algorithms not approved by Humble Futures Funding is strictly prohibited"; "If your account balance - through realized or unrealized losses - reaches or falls below the Minimum Account Balance at any time, the account is immediately liquidated" (EOD path trails at the close but breaches on live equity). Malaysia not on its restricted list. 50K Standard trailing $2,000, payout cap $1,500/period, 4 PA per path |
| PropShopTrader (Prop Account LLC) | **KILL (check 2)** | Client terms (dashboardanalytix.com): "Using automated trading systems (EAs) or third-party trading strategies that facilitate copy trading is strictly prohibited"; "signal services ... or any other methods that bypass individual strategy are not allowed"; "trades that mirror or closely align with another trader ... across multiple accounts" prohibited (Z = the friend's strategy, also traded by him). OFAC-only countries; EOD trailing; Tickblaze/Rithmic. Same terms cover TradePath and the other Prop Account LLC brands |
| OneUp Trader | HOLD (unverified) | $65/mo 50K-class evaluation, trailing drawdown on "Account Balance" (intraday basis not stated), 80%-of-best-day consistency, 10 min days; bot policy and countries not on the pages read |
| Elevate X Atlas | unchanged | FAQ: Atlas EOD trailing at session close; "Algorithmic trading is permitted on Atlas and Titan TrueEdge, subject to platform availability"; Titan already the Elevate pass; Atlas no gain for Z (Stage 0 pass 11) |

## Stage 0, render passes 23-26 (2026-12-16): new futures names from directories, then official sites
Sources: pass 24 PropTraderz "What Prop Firms Allow" (292 firms) and radar, 1PAlgos finder (third-party); pass 25
PropTraderz profiles of 24 futures firms new to the repo (third-party, each cites the firm's official pages, checked
Nov-Dec 2026); pass 26 official sites (`prop7_render_off26.json.gz`). Standard (Jx's 3 checks): Malaysia not barred, own
bot through a NinjaTrader route (Rithmic/Tradovate), close-only/EOD breach.
| Firm | Outcome | Evidence |
|---|---|---|
| Fund Your Edge | KILL (no bot route) | profile: "NinjaTrader is no longer supported"; Rithmic via TradeSea/MotiveWave/Quantower/ATAS/Bookmap/Sierra only, "unapproved platforms" banned; also 3 funded max, own algos only (off-the-shelf banned). Official home: EOD max loss, Rithmic |
| Quantum X Futures | KILL (no bot route) | Volumetrica/DeepCharts only (profile); official home: "End-of-day drawdown only", bots allowed, 5 Performance accounts, $113 50K no activation |
| Swiss Firmup | KILL on platform (unverified: site 403) | profile: dxFeed platforms only (ATAS, DeepCharts, Volfix, TradingView); EOD on **realized** balance (the Lucid mechanic), $49 + $99 activation, 5 funded, algos allowed. Priced in Addendum G as if a NinjaTrader route existed (its "Algo account" is unexplained) |
| Rev One Trading | open (bot route unclear) | official home: "EOD Trail", "automated systems" allowed, 102 countries (Malaysia not on its OFAC-style list); platform BlackArrow (Zimtra web terminal) only, no NinjaTrader route named. Priced in Addendum G |
| TradeShield (EOD) | unverified (no official site found) | 1PAlgos only: $164 50K, EOD $2,000, NinjaTrader/Tradovate, bots yes, 3 accounts, buffer $2,100, 25% consistency, caps $1,250 rising $250 per payout to $2,250. Four guessed domains do not resolve. Priced in Addendum G |
| The Futures Desk | open, not priceable | official home: "Static or EOD", "Microscalping + Algos Allowed"; Rithmic option; owned by TS TFD Buyer LLC (Topstep affiliate). Funded = real live account at Dorman (broker risk in real time, not Lucid-like); total drawdown across accounts capped $6,000, max 2 live; prices only in the member plan builder (login) |
| Certa Futures | open, weak | official home: "your preferred Rithmic platform" (NinjaTrader route plausible); one evaluation at a time and ONE live real-money account (later passes add to it); live floor touch = breach; VPS banned. Capacity too small to reach $3,000/yr arithmetic without one big account; not priced |
| Fandora Futures | KILL (realtime) | own platform; "net open loss over 2% of balance closes the account" (terms) |
| Papaya Funding Futures | KILL (by back office) | run with Prop Account LLC (dashboardanalytix.com), whose client terms ban EAs (PropShopTrader pass 22) |
| Whitepips | KILL | "No automated trading" |
| Upcomers, NYS Markets, Lvlup, Day One, Halcyon, Alpha Trader | KILL | Volumetrica/dxFeed-only or bot ban (Alpha), unchanged where already in the repo |
| Funded Forge, FundedCore, Paragon, TraderFunder, Tradexprop, Funded Traders Global, NextGen | KILL | CFD platforms (DXTrade/MatchTrader/cTrader/MT4-5), not CME futures through NinjaTrader |

## Addendum G (2026-12-16, written before any figure): Rev One, Swiss Firmup, TradeShield 50K, kill-only upper bounds
- Question: could any of the three be a Lucid-like pass for Z on the most favourable reading of every unread rule? If NOT,
  dropped silently. If yes, it goes into the batched question for Jx (not a pass: rules gate not cleared).
- Common: Z, $900 and $1,300 chosen on 2021-23 (worse of on-time / 1 min late), 2024-26 read once; **close-only breach**
  (A) in both phases; CrossTrade $588/yr; FX as Stage A; Topstep 50K baseline from the same script; script
  `scripts/propsearch10_g_20261216.py`, output `docs/jx_runs/propsearch10_g_20261216.txt`; single run if all fail.
  Open-P&L breach printed as info. Decision timing unchanged from Stage A (each trade decision uses only past data; the
  engine sees each day's trades in order; payouts/breaches/re-buys use closed trades only; risk chosen on 2021-23).
- **Rev One Flex 50K** (official home + profile): one-time $125, eval reset $112.50, no activation; target $2,500, EOD $2,000,
  50% best-day consistency in eval, 2 min days, 40 micros cap; funded EOD $4,000 (8%) locking at start (A); payout after 5
  days of $150, 50% of profit capped $2,000, min $500; 5 payouts then account ends (Rev One Live not modelled); split 90% (A:
  behaviour score at max); 5 funded accounts.
- **Swiss Firmup Classic 50K** (profile; site 403): one-time $49, restart $39, activation $99; target $3,000, EOD $2,000 on
  realized balance, eval consistency 50% (delays, not a fail), 2 min days, 100 micros eval / 20 micros funded; funded floor
  locks at start; payout: 5 days of $150 AND best day <= 40%, 50% of profit capped $2,000, min $200, any business day;
  split 90%; 5 funded accounts.
- **TradeShield EOD 50K** (1PAlgos only): $164 one-time (A; monthly as info), setup $25 (activation), reset $85; target $3,000,
  EOD $2,000, 50 micros, no eval consistency; funded: buffer $2,100 (payout = balance above start + $2,100), 25% consistency,
  payout cap $2,250 (A; $1,250 first-payout cap as info), every 10 days; split 90%; 3 accounts.
- Kill-only bar: KILL if the upper bound fails any of 2024-26 >= $3,000/yr, 2021-23 >= 0, ROI >= Topstep's ROI at the same risk.

### Addendum G result (`docs/jx_runs/propsearch10_g_20261216.txt`; whole output identical on 2 runs)
| Plan (accounts) | Risk | 2021-23 | 2024-26 $/yr | Cash | ROI | Topstep ROI | Verdict |
|---|---|---|---|---|---|---|---|
| **Rev One Flex 50K (5)** | $1,300 | 14,706 | **38,799** | 13,582 | **286%** | 49% | survives (not a pass) |
| Rev One, open-P&L breach (info) | $1,300 | 10,044 | 26,386 | 26,307 | 100% | 49% | info: still clears the bar |
| **Swiss Firmup Classic 50K (5)** | $900 | 5,920 | 19,901 | 19,493 | 102% | 25% | survives (not a pass) |
| Swiss Firmup $1,300 (info, not chosen on 2021-23) | $1,300 | 5,633 | 29,815 | 11,927 | 250% | 49% | info |
| Swiss Firmup, open-P&L breach (info) | $1,300 | 4,237 | 16,744 | 15,242 | 110% | 49% | info |
| TradeShield EOD 50K (3) | $900 | 886 | 5,151 | 19,086 | 27% | 25% | survives by 2 points (marginal) |
| TradeShield, first payout cap $1,250 (info) | $900 | 537 | 4,008 | 19,086 | 21% | 25% | info: fails |
| TradeShield, $164 monthly (info) | $900 | -7,681 | -2,521 | 41,394 | -6% | 25% | info: fails |
- **Rev One** is the strongest new name of PROPSEARCH10: its funded account breaches only at 8% ($4,000 on 50K) and the eval is
  $125 one-time, so busts are rare and cheap; it clears the bar even with an open-P&L breach. Rules gate: 21 of 22 read (10
  risk). Deciding points: (1) the platform is BlackArrow only; Z must be rebuilt in BlackArrow's Strategy Builder (no
  NinjaTrader route), (2) Malaysia not named on its sanctions-style list, (3) mirror/copy-across-accounts clause, (4) a very
  young firm (~$12K paid in total, third-party), (5) behaviour-score split (modelled at 90%).
- **Swiss Firmup**: the exact Lucid mechanic (EOD drawdown on realized balance) but all rules are third-party (site 403) and its
  platforms are dxFeed only (ATAS/DeepCharts/Volfix/TradingView): no route for Z's NinjaTrader code.
- **TradeShield**: survives only on the one-time-price assumption; with the first-payout cap or monthly billing it fails. No
  official site found. Weak.

## Stage 0, render passes 28-29 (2026-12-16): platform pages, feeds, CME data rule
- PropTraderz NinjaTrader/Tradovate/Rithmic pages list only firms already settled (Boxcar, BrightFunded, Finotive, Futureify,
  LifeUp, OneUp, Phoenix, FLI, Midgard). Chronos Funding (1PAlgos): intraday trail -> KILL. DojoTraders profile: DXTrade/
  cTrader/MatchTrader/Volumetrica platforms -> KILL (no NinjaTrader route; third-party).
- **CME Non-Professional rule (third-party reading of CME's 1 Dec 2026 vendor notice; CME text not read):** from 1 Mar 2027
  Non-Pro requires no profit-sharing arrangement and own capital; pro real-time device $139.20/month per exchange per user.
  Plan-wide risk, recorded in NOTES_JX; not modelled (CME has not said how simulated prop accounts are treated).
- Topstep Labs Best Trading Combine (limited drop): static floor, payouts on demand from $125, 80/20, $50K lifetime cap,
  3 accounts per size. Not for Z (Topstep out for the friend until 2028); a possible own-stream product, not priced.
- List compiled for Jx: `docs/PROPSEARCH10_LIST_FOR_JX.md` (2 high-potential: Rev One, Swiss Firmup).

## Stage 0, Jx's pasted check (2026-12-16, third-party AI summary) + render pass 30
- Paste (third-party): BlackArrow automation supports condition-triggered orders, fixed quantity / max position, OCO stop and
  target, daily loss/gain limits; strategy code is NTSL (Nelogica); dynamic quantity from a $-risk not confirmed; ordinary
  strategies evaluate at candle close. Rise's country page does not list Malaysia as restricted. Swiss Firmup's $29 Algo
  account is a $5,000 sim on dxFeed with no payouts (testing only). TradeShield: "tradeshield.com", $139 one-time EOD 50K,
  NinjaTrader/Tradovate, 30% funded consistency.
- Pass 30 (GitHub Actions, US): **tradeshield.com and www.tradeshield.com do not resolve (no DNS record)**, so the pasted
  "official site" cannot be confirmed; TradeShield stays unverified and is not re-priced (it only survived by 2 points).
  swissfirmup.com still 403; help.blackarrowtrading.com 403; the other BlackArrow URLs serve the home page only.
- Z's order shape (from `ideas_orders_NQ.parquet`): every signal is fixed at a 1m bar close (15m pool sweep, then 1m CHoCH,
  FVG level); it rests a LIMIT order at `entry_price` from `valid_from` to `expires_at` (19:30 UTC), fixed stop and target,
  time exit 20:00 UTC; size = floor($risk / (risk_points x $2 per MNQ)), capped. Bar-close evaluation is therefore enough;
  the open points for BlackArrow are (1) a variable order quantity and (2) a resting limit order that lasts across bars.

## Pass 34 (2026-12-16): full futures-firm directory + 2026 news (`data/public/prop7_render_dir34.json.gz`)
Sources: Funded Program Finder "Futures prop firms list" (97 firms with founding year and status: 63 active, 23 closed,
11 not live), propfirmprice.com, bestprops (futures compare), spicyfutures (63 plans, 18 firms), Finance Magnates
prop-firm tag (to 9 Dec 2026), TradeInformer, El Trader Financiado.
- Every **active** firm on the 97-firm list already has a verdict in the repo (CANDIDATES / PROPSEARCH4-10 / LUCIDLIKE).
  None is new. Names with no repo row are all closed or not yet live.
- **TradeShield: listed as shut down** (FPF closed list) -> PS10-G3 KILLED.
- **Swiss Firmup:** Jx's paste (16 Dec) says its "$29 Algo account" is a $5,000 sim with no payouts, and its platforms
  are dxFeed only (no NinjaTrader route) -> PS10-G2 out.
- Not live yet (watch list, re-check when they open): Certa Futures, EdgeProp, Finotive Futures, FLI Capital,
  FundYourEdge, Onyx Futures, P1 Futures, QuantGeeks, Squirrel Futures, TradeFunded, Velocity Funds.
- News checked for kill reasons that may have lapsed: MFFU now allows bots but still lists Malaysia (KILL unchanged);
  Tradeify cut funded-account limits in 51 countries (8 Dec) and still bans running the bot at other firms (KILL
  unchanged); Take Profit Trader's new EOD plan (23 Nov) keeps its bot ban (KILL unchanged); 2026 closures FundingTicks,
  Rev One, FundedSeat, Alpha Premium (Finance Magnates 13 Nov).
- **Result: no new candidate. The search space is exhausted for Z under the 3 checks**; 7 high-potential new firms do
  not exist on the current market.
