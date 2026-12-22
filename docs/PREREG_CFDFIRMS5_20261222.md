# PREREG CFDFIRMS5 (2026-12-22): CFD firm search, round 3

**Why (Jx, 2026-12-22):** "Find more cfd firms like you said you would."

**Lesson from CFDAUDIT4 (same day):** two outside audits found firm rules the CFD model had missed (FunderPro commission,
Finotive profitable days/strikes, WSFunded payout timing). So in this round **no firm gets a figure on the dashboard
until its entry in `backtest/rules_register.py` shows 0 unknown in `uv run python -m scripts.rule_gate`.**

## Discovery (Stage 0a)
Directory pages not used in rounds 1-2, rendered by `scripts/prop7_render.py` key `cfd89dir` (GitHub Actions):
track360.io directory (63 firms), thetrustedprop EA list, propfirmsdata EA list, brokeranalysis EA list, h2tfunding EA
list, fundedtrading EA lists, PFM UK/US EA lists (to catch firms PFM lists outside its Malaysia filter), propfirmmap
weekly reports 2026 weeks 44-51, PFM "new" tab. Every firm name not already in `docs/PREREG_CFD*.md`,
`docs/jx_runs/cfddeep_stage0_group*.md` or `docs/jx_runs/cfdfirms2_stage0_20261217.md` goes to Stage 0b.

## Stage 0b desk screen (official pages only, render keys `cfd90*`)
In order: MT5 offered; own EA allowed on funded accounts without approval; Malaysia not restricted; US100/NAS100 CFD
offered; rules and 100K (or largest) price shown. Any fail = out, with the reason and page in an addendum.

## Stage 0c rules gate
Each survivor gets a full 22-category `REGISTER` entry from its own pages before pricing. "unknown" = out (no support
emails rule). "risk" items are listed with the result.

## Pricing (Stage 1 and B): identical to CFDFIRMS4
`scripts/cfdfirms4_20261221.py` with a new `BATCH`: 650-setting grid, choice by best mean of the 3 worst calendar years
2016-23, 2024-26 read once after the choice; costs, 10:00 news rule, decision times and gates C1-C4 / SIMILAR as
CFDFIRMS4. Stage B for SIMILAR "rules read" programs on the current engine (US100 trades as the bot takes them,
`CFDUS100=1`, official rules), reported next to the four current CFD accounts. Joining the book is Jx's choice (money).

## AIFO 2-Step (from round 2)
Its three open points (2-Step funded leverage; "unique strategy per account"; account cycling) are read again from
its own pages in the same render and it goes through Stage 0c like any new firm; then Stage B on the current engine.

## Re-run
PASS programs re-run from the saved choice (`VMODE=rerun`) and must match; fails are not re-run (Jx 2026-12-15).
Outputs: `docs/jx_runs/cfdfirms5_*.txt`; ledger, CANDIDATES, NOTES_JX, dashboard, `3_ALL_FIRMS_ONE_ACCOUNT.md`.

## Addendum A (2026-12-22, before any screening verdict): discovery result
Render `data/public/prop7_render_cfd89dir.json.gz` (24 pages; quantvps blocked). 94 names not found in any earlier CFD
doc; 23 dropped as non-firms (comparison/aggregator sites) or crypto/futures-only (coinprop, cointracts, cryptostreet,
fundedbit, primeperps, tradeify crypto, wencrypto, hashhedge, lumen futures, fx2futures, fundingpredicts). EverFunded is
kept. The remaining 71 get a fast third-party screen from their propfirmmap.com profiles (render `cfd90pfm`, with the
AIFO pages still unread: VPN/VPS, violation policy, platform/commission); survivors' official sites are read next.

## Addendum B (2026-12-22, before any verdict): official sites of the 68 remaining firms
Render `cfd90pfm` profiles gave each firm's official domain (and market: Carrot Funding, Prop Hub, Prop.Market are
crypto-only and QATS is US-only: out). The 68 others' official sites (home, FAQ, terms, rules, help centre; up to 14
pages each, following rule/FAQ links on the same domain) are rendered as keys `c91*`, split across three parallel
workflow runs (`prop7_render.yml`, `prop7_render_b.yml`, `prop7_render_c.yml`) to save time. Stage 0b tests unchanged.

## AIFO 2-Step 100K: Stage B on the corrected engine (US100-own signals, official rules)
Command: `CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv CFDF4_BATCH=1 CFDF4_FIRSTPAY=1 uv run python -u -m scripts.cfdfirms4b_20261221`
(add `CFDF5_COMM_USD=8` for the commission context). Output `docs/jx_runs/cfdfirms5_aifo_us100_20261222.txt` and `..._comm8_...`.

| lev 20 | 2024-26 $/yr | 2021-23 | 2016-20 | cash | 1st payout median days |
|---|---|---|---|---|---|
| no commission | 25,941 | 28,724 | 14,485 | 3,143 | 100 |
| $8/lot RT | 8,432 | 9,745 | −2,670 | 4,041 | |

Official pages read (render cfd90pfm): VPN/VPS allowed (fixed IP, paid VPN); bots allowed "where permitted under the
selected account rules"; stop loss not required; US-index news blackout ±5 min around Fed rate/FOMC minutes, NFP, advance
GDP, CPI (open or close blocked; 1st violation = excess profit confiscated). Only FOMC (14:00 NY) falls in the bot's
hours: not modelled (risk). "No trading within 30 minutes before market close": the CFD closes 17:00 NY, the bot is flat
15:55 (ok, but wording is loose: risk). Index commission: still not on any rendered AIFO page.
**Verdict: not adopted yet.** It clears the bar ($25.9K, ratio 8) only if indices carry no commission; at $8/lot it fails
(2016-20 negative). The commission is the one fact left; it shows on the MT5 contract spec of AIFO's free trial.

## AIFO Stage 0c (render cfd92aifo, official pages, 22 Dec)
Register entry added: 8 modelled, 9 ok, 5 risk, 0 unknown. New from the pages: "Step accounts do not have a Consistency
Score requirement" (2-Step page: "Consistency Rule None" for challenge and funded; leverage "up to 1:100"); scaling plan
doubles the account after 4 months and 4 payouts without violation (not modelled, upside); one MT5 login at a time;
idle 21 days frozen. Spread page gives no numbers; commission still on no public page. Verdict unchanged: on hold until
the free-trial MT5 shows the US100 commission ($0 → $25.9K/yr; $8/lot → fails).

## Addendum C (before running): AIFO at sizing leverage 1:50 (Jx, 22 Dec)
Jx's check: 2-Step challenge and funded indices leverage 1:50. Context run with the notional cap at 50x balance instead
of 20x (`CFDF5_LEV=50`), with and without $8/lot commission. Note before running: AIFO's gambling clause (>40% of margin
in one instrument) equals a 20x notional cap at 1:50, so 50x is reported as context only; the verdict uses whichever
cap keeps margin ≤40%.
**Result (Addendum C):** identical at 50x: $25,941/yr (no commission), $8,432 ($8/lot); 2016-20 14,485 / −2,670; cash
3,143 / 4,041. The notional cap never binds above 20x (risk 1% on the stop gives ~5-10x), so 1:50 vs 1:20 changes nothing.
Outputs `docs/jx_runs/cfdfirms5_aifo_lev50_20261222.txt`, `..._lev50_comm8_...`.

## Stage 0b, group c (render c91cmcfunded_n22, 22 firms)
Out: no MT5 / no readable platform (CMC Funded, Funded Cove, Funded Mission [cTrader], JoinX, Living Off 4x [blocked],
Monetro [cTrader], Nedoxe, OnePass [empty], Planet4 Funded, Propanium [cTrader], Propips, Rindertrade [blocked], Stealth
Trader [DXTrade/cTrader], The Trademakers, Traderscale [blocked], WeFund Traders [blocked]); bots banned (ForexFundsFlow:
"EAs have temporarily been disabled by our broker"); GoldFunding (MatchTrader, 40% best-day rule); Zeno Traders (trust F
34/100, crypto-first). To Stage 0b detail: **Venus Funded** (MT5, EAs + own-account copiers allowed, "We accept all
countries", 2-Step 8%/5%, 15% static max loss, daily 6% of initial from the higher of balance/equity (FAQ; site table
says 7%: use 6%), no consistency, 0 min days in challenge, 5 days funded, 95%, payouts 14 days, 1:200, funded news
±5 min margin ≤25%); **Falcon Funded** (MT5, Regular 2-Step 7.5%/6%, 11% / 10% funded, daily 4% of start balance,
4 min days, funded 1:30, funded best day ≤45% until 3rd payout (delays payout only), Malaysia not restricted; EA and news
pages unread); **Funded Traders Pro** (MT5, 1-Step 10%, daily 5% with a floor that ratchets up from the best reset,
10% static, EAs allowed, weekly payouts 90%, $550; jurisdiction undisclosed and terms contradict the rules page on
third-party trading: trust flag).

## Addendum D (before running): Venus Funded 1-Step 100K priced
Detail pages (render cfd93det, cfd94ven): Falcon Funded OUT ("The use of automated trading systems ... is strictly
prohibited"); Funded Traders Pro OUT on trust (no company or jurisdiction named, "Compliance & Independence Disclosure"
locked behind a key, live-visitor counters, "established 2020" vs founding not disclosed on PFM). Venus Funded 1-Step
100K ($450 list, 8%, daily 6% of initial below higher of balance/equity, 15% static, funded 5 days, every 14 days, 95%)
goes through Stage A as `CFDF4_BATCH=6` (CFDFIRMS4 grid, choice and gates unchanged), then Stage B on the current
engine if SIMILAR, with `CFDF5_COMM_USD=8` as commission context. Venus terms-of-service page returns "not found": the
rules gate entry records that as risk.

## Venus Funded 1-Step 100K: result (re-run identical)
Stage A (`CFDF4_BATCH=6`, `docs/jx_runs/cfdfirms4_b6_20261222.txt`): SIMILAR, f0.125 k8, 2024-26 $54,963, cash $1,350,
ratio 40.7; coin flip median $29,519 (real at 99th pct). Stage B, current engine, US100-own signals
(`docs/jx_runs/cfdfirms5_venus_us100_20261222.txt`): **2024-26 $50,308/yr, 2021-23 $56,208, 2016-20 $39,670, cash
$1,350**; first payout median 65 days (90%: 195), fees by then $450, median first payout $5,662, never paid 2%. With
$8/lot commission: $26,384 / $22,165 / $1,235, cash $1,800. Rules register: 8 modelled, 11 ok, 3 risk (commission,
terms page 404, VPS not stated), 0 unknown. Stage B re-run byte-identical. **Verdict: PASS on paper, one account priced.**
Caveats: firm trust middling (PropFirmMap C 58/100, est. 2024, jurisdiction not disclosed, 26 Trustpilot reviews); much
of the profit is structural (coin flip $29.5K: the 15% static loss limit and 95% split carry it), which is also what a
firm is most likely to change. Start with one account.

## Stage 0b, groups a and b (46 firms) and Addendum E (before running)
Out: no MT5 / platform unreadable or site blocked (Athena Edge, Core Funded [Match-Trader only], Flagship, Forge of
Traders, Funded Forex, Funded Right, Funding Rock, Hyper Funding, Kudo, LivX, MyPropCapital, Prestige, PropExOne, Tiaris,
TrueFund, Volt, Wilson Blanc, Zonex, Bloom, Daycano, Funded Guru, FundMyTrading, Minta, Nova, Pivex, Primetime,
PropHelix, Rhodium, Siegpath, TheFundedPro, TradeApp, Vanquish, Warbux, Yodoya); bots banned or limited (Fondeo, Funded
Cobra [also Malaysia restricted], OneTraders "unless explicitly permitted", Legion "trade-management only", FundedTick
"trading EAs once approved"); Shark Funded and T4T Capital (EA policy not stated; Shark also 1% floating-loss cap and
3%/6% limits); NairaFunded (Naira/PalmPay only); Quant Tekel (already priced as QT, round 2); NEOM Funded (current
programmes forex and metals only, US100 not confirmed; also no VPN and 1:15 indices); iFunds (instant only, $700 for
$10K at 50%: under the $10K/yr bar). To pricing: **EverFunded 1-Step 100K** as `CFDF4_BATCH=7` (rules in the batch
comment; list $915; funded best day ≤35% at payout modelled with `cons=.35`; Malaysia unread → rules gate "risk" if it
passes). Same grid, choice and gates.
**EverFunded result:** FAIL C4 (see `docs/jx_runs/cfdfirms4_b7_20261222.txt`); the 35% best-day payout gate and 3%/6%
limits leave too little. Failed idea: no repeat run.

## Round 3 conclusion (22 Dec)
71 new firms read. One new pass: **Venus Funded 1-Step 100K** ($50.3K/yr on $1.35K cash; $26.4K if $8/lot). AIFO 2-Step
stays on hold for its commission. Everything else out (platform, bot ban, trust, rules or too small).

## Addendum F (22 Dec, Jx asked): blocked sites retried, non-MT5 firms that allow bots
18 firms whose sites returned nothing are rendered again with the default full-load wait (no blocking is bypassed; a
site that refuses stays out). 9 non-MT5 firms (cTrader / DXtrade / TradeLocker / Match-Trader) whose pages allow EAs or
did not say are read in full. A non-MT5 firm can only be priced once the bot exists on that platform (port of
OpeningDriveScaled to a cTrader cBot is the cheapest); same pricing and gates.

## Addendum F screen and Addendum G (before running)
Blocked sites retried (18): still empty or blocked: Living Off 4x, Traderscale, WeFund, Hyper Funding, Minta, Prestige,
TrueFund, Funded Guru, Rhodium, The Funded Pro, Warbux, Primetime, OnePass. Loaded but out: Kudo Funded (35% best day in
challenge and funded, high-risk exposure under 25% of balance), Volt Funded (best day 40%, 3% daily; EA policy unread),
Pivex (Match-Trader, 50% daily-profit consistency), Tiaris (a broker, Vellouris, not a prop firm), Rindertrade (a
mentorship). Non-MT5: Nova (EA clause bans EAs "that facilitate copy trading", programme rules unread), Core Funded
(Match-Trader only, no way to run the bot), Stealth (nothing), Flagship (EA add-on fee, FDR score, $5/lot), Vanquish
(DXtrade options firm, 30% best trade) out; Propanium (cTrader, EAs allowed, no consistency) kept for a later read: its
100K price and drawdown are in a configurator not captured. Priced now: **Funded Right Two-Step 100K** (`CFDF4_BATCH=8`)
and **Wilson Blanc Two Step 100K** (`CFDF4_BATCH=9`), rules in the batch comments; lock-upon-payout modelled as floor at
start after the 1st payout with 3% kept in the account; sizing cap 4 (0.4 × 1:10). Both need a cTrader cBot port before
any purchase. Same grid, choice and gates.
**Addendum G result:** Funded Right −$901/yr and Wilson Blanc −$951/yr (2024-26), both FAIL C1–C4
(`docs/jx_runs/cfdfirms4_b8_20261222.txt`, `_b9_`). Cause: indices leverage 1:10 caps the position at a fraction of the
size the strategy needs, and the floor moving to the start at the first payout. No cTrader port is worth building for
them. Failed ideas: no repeat run.

## Correction (22 Dec): "Platform 5" firms
Four sites name their platform "Platform 5" (MT5 under another name, to avoid the MetaTrader trademark); they had been
filed as "no MT5". Re-read on the same pages: Bloom Funded (personal EAs allowed, but synthetic indices only, no US100,
regular accounts "coming soon 2027"), Funded Forex (EAs strictly prohibited), ProPips (35% funded consistency, 3
profitable days), FundedCove (35% funded consistency; EA clauses contradict) all stay out. No result changes.

## Addendum H (22 Dec, Jx: "investigate the in-house platform firms first"), before running
22 firms on non-MT5 or in-house platforms re-read for platform, API/bot policy, US100 and rules. A firm can run the bot
only if its platform has an API (or EA host) AND its rules allow automation.
- Out: Zonex (crypto only), The Trade Market (futures), PropExOne (prediction markets), Falcon, Funded Mission,
  Monetro, Forge (bots banned), Core Funded and Pivex (Match-Trader without a stated API), TradeApp, JoinX, LivX,
  Athena, Siegpath, Nedoxe, Planet4Fun (own platform, no API or bot statement), Yodoya (API and bots allowed, NAS100,
  no consistency, but brand new with $0 ever paid out, and 0.09% round-trip fee), FundMyTrading (40% best day on
  funded, 4% / 6%, web terminal without stated API), Daycano (Leverate platform, 40% best day, EA answer not captured),
  MyPropCapital (Hyperliquid-based terminal, API not stated).
- To pricing: **CMC Funded** Classic and Direct 100K (`CFDF4_BATCH=10`; Trader API, EAs and bots allowed on every
  account; identical trades, shared EA and VPS not breaches; rules in the batch comment) and **PropHelix Odyssey**
  (`CFDF4_BATCH=11`; TradeLocker; automation "where the product rules allow it" = risk). Same grid, choice and gates.
  CMC context runs: reward-stage limits 5/10, and `CFDF5_COMM_USD=8` in Stage B if it passes.
**Addendum H result.** Stage A (`docs/jx_runs/cfdfirms4_b10_20261222.txt`): CMC Classic 100K SIMILAR $18,064 (flip
median $8,632, real 92nd pct), Classic with reward 5/10 $38,229 (context), **Direct 100K SIMILAR $35,107 on $3,594, flip
median $16,309, real 100th pct**. PropHelix Odyssey FAIL (−$333/yr, `_b11_`).
Stage B, current engine (`docs/jx_runs/cfdfirms5_cmc_us100_20261222.txt`, re-run identical):
- **CMC Funded Direct 100K: 2024-26 $29,465, 2021-23 $36,561, 2016-20 $24,114, cash $4,792; first payout median 58
  days (90%: 188), fees by then $1,797, median first payout $4,500, never paid 0%. PASS on paper (≥$10K, ratio 6.1).**
- Classic 100K: $8,711 (2024-26) → below the $10K bar on the current engine: FAIL.
- Classic with reward 5/10 (context): no pass in 2024-26 on ticks with its chosen setting (OD590), only fees.
At $8/lot commission (`..._comm8_...`): Direct $13,641 / $15,370 / $2,610, cash $9,649 (ratio 1.4: fails the ratio).
Rules gate: 6 modelled, 12 ok, 4 risk (country list, Direct price, commission, reward-stage limits), 0 unknown.
Mechanical fix: `cfdboost.first_pay` returned a crash on a program that never pays; now returns NaN / 100% unpaid.
Before money: the bot must be ported to CMC's Trader API (Match-Trader platform), and the four risks read.
**CMC legal PDFs read (fetch job `ucmcpdf`, `data/public/cmc_funded_pdfs.txt.gz`):** Programme Rules s.7 "The same
daily and maximum loss limits apply in the Reward Stage" (Direct 4% / 6%: as modelled; Classic 5% / 10%: the context row,
which on the current engine never passed in 2024-26 with its pre-registered setting OD590 — tick R of OD590 is +0.28 /
+0.04 / −0.14 a trade in 2024 / 25 / 26, so not a bug; Classic stays FAIL). Direct 100K costs $549 (run used $599:
conservative). No limit on number of accounts or total size (Terms 3.12-3.13); no maximum Reward; no scaling plan.
Commission "as shown on the Platform"; Restricted Jurisdictions list "published on the Website" (not at the URLs tried).
Rules gate now: 8 modelled, 12 ok, 2 risk (country list, commission), 0 unknown.

## Addendum I (22 Dec): outside AI review of the 26 unreadable firms (pasted by Jx), before running
Treated as third-party leads, not official reads. Out on its findings (each would also need an official check to
reverse): Traderscale (all automation banned), TrueFund and Rhodium FX (EAs banned), RZR (Malaysia restricted on its
help centre), Funded Guru (indices 1:5), Prestige (no indices), Top Trader Prime (25% best day), Prop Number One (50% best
day, $15K per 21 days cap, FIX automation banned), OspreyFX (reported closing), WeFund ($700, 6% trailing), Primetime,
Warbux, OnePass, Pip Traders (nothing found). Not priceable yet (no 100K price): Trio (MT5, EAs allowed, 10 days per
phase, monthly payouts after the first), Moneta and Equity Edge (MT5, EA policy unknown), Texaris and Funding Rock
(TradeLocker, custom EAs allowed), Living Off 4x 2-Step (cTrader/DXtrade, 1:30), Hyper Funding (EA approval unclear),
Propanium Two-Step Prime (no price; Smart Exit at 2% floating loss does not trigger on a 1% stop).
Priced now as `CFDF4_BATCH=12`, all flagged third-party, index leverage unverified (sizing cap 8): **Plutus Two-Step
100K, Plutus Freedom 100K, Minta 2-Step 100K, The Funded Pro 2-Step 100K** (rules in the batch comments). Minta's
$5/lot runs as `CFDF5_COMM_USD=5` in Stage B. Same grid, choice and gates. A pass here is "on paper, third-party": no
purchase before the official pages pass the rules gate (render queued for Plutus, Trio, Minta, Moneta, Equity Edge, The
Funded Pro, Texaris, Living Off 4x).
**Addendum I result** (`docs/jx_runs/cfdfirms4_b12_20261222.txt`), 2024-26 $/yr: Plutus Two-Step $1,025, Plutus Freedom
$11,700 but −$1,874 / −$2,919 in 2016-20 / 2021-23, Minta 2-Step −$2,721, The Funded Pro 2-Step −$2,794. All FAIL (C1–C4).
Failed ideas: no repeat run.
**Addendum I official-page check** (renders `data/public/prop7_render_cfd97*.json.gz`, 22 Dec):
- Texaris (texaris.com, academy rules): own terminal, leverage **1:5** on 1-/2-Step (1:2 Instant), **40% best day** at payout
  (25% Instant), 5 profitable days (≥0.4%) per 14-day cycle, payout cap 10% / $8K, auto-close at 2% combined open loss,
  indices $0 commission. OUT (leverage cap 2 and best day).
- Plutus (plutustradebase.com T&C §22–24, §29): EAs allowed on Lightning, Freedom, Two-Step and the Adventure challenge
  (≤50 trades/day); banned on Adventure funded and Instant; hedging banned across accounts; MT5 for Malaysia (not on the
  MT5 exclusion list, not on the 11-country ban list). Two-Step has a Best Day Rule (§29), which the third-party review
  missed. Freedom official: 7 profitable days to pass, funded 4% trailing with **no** daily limit, Skill Score caps
  withdrawals, positions closed at session end unless add-on (the bot is flat by 15:55 anyway). Correction to the batch:
  the assumed funded 3% daily limit never binds at 1% risk with one trade a day, so the FAIL stands; no re-run.
- Minta, Trio, Moneta, Equity Edge, The Funded Pro, Living Off 4x: pages loaded without rules (cookie walls or
  collapsed answers). Minta and The Funded Pro already fail on the third-party rules; the rest stay unpriced.

## Addendum J (22 Dec): second outside review (pasted by Jx), before running
Equity Edge: official EA policy "The use of Expert Advisors is not permitted" (quoted by the review): OUT. Propanium
Two-Step Prime rules read on its official page (render cfd98): 5%/5%, daily 4% equity, max 7% ("Equity, EoD reset"),
4% buffer, 90%, funded 5% daily profit cap (purchases after 27 Nov 2026), Smart Exit at 2% floating loss, 1:100,
Malaysia not on its 22-country ban list; price only in a configurator. Moneta 2-Step (review citing its official MY
page): 5%/10%, daily 4%, 8% static, 3 profitable days ≥0.5%, 88%, 14 days; indices 1:25, $0 index commission
(fxempire). Trio: no targets or loss limits published, not priceable. Priced as `CFDF4_BATCH=12`'s sibling
`CFDF4_BATCH=13` with **fee assumed $499** for both; same grid, choice and gates. Propanium run twice (7% static and
7% EOD-trailing) since the page is ambiguous; the trailing row decides. A pass is "on paper, fee assumed": the real
fee comes from Jx before anything else.
**Addendum J result** (`docs/jx_runs/cfdfirms4_b13_20261222.txt`), 2024-26 $/yr at the assumed $499: Propanium −$6,033
(static) / −$2,828 (EOD trailing), Moneta $3,572. All FAIL. The fee does not decide it: Propanium also loses in 2016-20
and 2021-23 (tight 4%/7% limits plus the 5% daily profit cap); Moneta's ratio is 0.7 and would need a fee far below
any 100K 2-Step price to reach $10K. Both OUT whatever the real price. No repeat run (fail).

## Addendum K (22 Dec): third outside review (pasted by Jx), before running
New third-party rules: Hyper Funding Downforce Pro 2-Step 100K $499, 8%/5%, daily 4%, 10% static, 85%, up to 1:100
(indices unknown: sizing 8), payout 14 days assumed, own-EA rule unknown. FundingRock 2-Step 100K $245 promo ($350
list), 6%/6%, daily 3%, 6% static, indices 1:100, 80%, payouts every 14 days, TradeLocker/cTrader (rewrite needed).
Also noted: the review says CMC charges commission on both opening and closing (rate unknown), so CMC's $0 case is
less likely. Priced as `CFDF4_BATCH=14`, same grid, choice and gates; pass = "on paper, third-party".
**Addendum K result.** Stage A (`docs/jx_runs/cfdfirms4_b14_20261222.txt`): Hyper Funding SIMILAR $29,615 (cash $3,493,
flip median $12,770, real at 96th pct); FundingRock SIMILAR $28,282 promo / $26,781 list. Stage B on ticks, run as
context because the rules are third-party (`CFDF5_ALLOW_FLAGGED=1`, `docs/jx_runs/cfdfirms5_k_us100_20261222.txt`):
**Hyper Funding $24,425** (2021-23 $28,761, 2016-20 $12,972, cash $2,994; first payout median 108 days, 90% 224, 20% never
paid); **FundingRock −$607 / −$867, never pays on ticks** (6% static with 3% daily is too tight): FAIL.
Official-page check (render cfd99, 22 Dec, US servers): every thehyperfunding.com page returns **HTTP 402 "This
deployment is temporarily paused"** (a paused hosting deployment) and help.thehyperfunding.com does not resolve.
fundingrock.com timed out. Verdict: Hyper Funding passes on paper on third-party rules only, with no readable official
site, unknown indices leverage and unknown EA rule: NOT a candidate until its site is up and the rules gate passes.
No repeat run (not adopted).

## Addendum L (22 Dec): fourth outside review (pasted by Jx), before running
The review reports www.thehyperfunding.com loads (our render used the bare domain, which returned 402 "deployment
paused"); re-render the www pages. Hyper Funding Downforce Pro 2-Step 100K now $399 Pro ($279 Standard, HYPER30), 8%/5%,
4% daily, 10% max, 5 minimum trading days, up to 90% (85% kept). Priced as `CFDF4_BATCH=15`, same grid and gates;
Stage B as context. Living Off 4x 2-Step 100K is $600 with indices 1:10: OUT without pricing (both 1:10 firms priced in
round 3 lost money). Trio still has no targets or loss limits.
**Addendum L result.** Stage A (`docs/jx_runs/cfdfirms4_b15_20261222.txt`): Hyper Funding at $399 SIMILAR $30,069 (cash
$2,793, flip median $12,542, real at 97th pct). Stage B ticks, context (`docs/jx_runs/cfdfirms5_l_us100_20261222.txt`):
**$25,044** (2021-23 $26,899, 2016-20 $11,457, cash $2,394; first payout median 111 days, 90% 224, 19% never paid).
www.thehyperfunding.com re-rendered from US servers: all six pages still **HTTP 402 "deployment paused"**. The outside
review's "website loads" may come from a cached copy; unverified. Status unchanged: on paper only, on hold until Jx sees
the live site and its EA rule and indices leverage pass the rules gate.

## Round 4 (22 Dec, Jx: "Find more cfd firms"): Stage 0 search
Sources: propfirmmap firm-page links and its MT5 / Match-Trader / cTrader platform lists (renders cfdr4pfm, cfdr4dir,
cfdr4a, cfdr4b), the Prop Firm Match llms file, and web search. Strict name diff against every doc, run log and script in
the repo: 33 firms never mentioned. Out at Stage 0 (propfirmmap summary): futures (Alpha Dog), crypto (HyperPNL),
fixed payout cap (Gold Forex Funds), own platform (We Fund You Trade), brokers not fee-funded prop firms (AvaTrade, Axi
Select, Darwinex Zero, FP Markets, Plus500, Purple Trading, FN Markets), Bullwaves Prime (already screened: pre-approved
EAs only). Non-MT5 (bot rewrite; parked unless an MT5 list runs dry): ATS Capital Partners, Gemscend, TakeCap,
AI Prop, Axiqon, Blink, FNC, FundedBull, FundedFX, Funded Trader Network, FX2, Get Funded Pro, Investiqa, Jasper,
Master Funders, Paid To Trade, TradeForFund, Trader Funding Program. **MT5, official pages queued** (renders c4*):
Cyber Funded, Foxx Funded, FXC Funded, The Proven Trader, XPIPS, Propify, Fill88, Alpha Forex Capital, NextGen Funding;
plus Velaris Markets, Lark Beta and FXIFY Pass Now Pay Later (render cfdr4new). Same Stage 0 filter (bots allowed,
Malaysia, indices ≥1:10, no best-day rule ≤40% on funded payouts), then the CFDFIRMS4 pipeline unchanged.
**Round 4, batch 16 (before running):** Lark Beta Build 001 100K ($329, official page: 9% target, 4% static, no daily,
1% max per trade, weekly rewards, EAs allowed, 200 keys) and FXIFY Pass Now Pay Later 1-Step 100K ($5 + $569
activation on pass, official page: 5%, 4% daily, 8% trailing, 1:30, EAs permitted; funded 7 profitable days ≥0.5% and
1% risk per symbol per day). Velaris Markets is a broker (out). `CFDF4_BATCH=16`, same grid and gates.
**Round 4 official reads (renders c4*), before batch 17:** Cyber Funded OUT (Malaysia on its "no-go" list); Foxx OUT (25%
consistency); The Proven Trader OUT (challenges unavailable online, 50% consistency); XPIPS OUT (20% funded consistency
rule plus 5% cycle cap until the 4th reward); NextGen Funding OUT (30% best day, indices 1:10); Propify OUT (35% funded
consistency, 1% per instrument incl. slippage); Fill88 unreadable. Priced as `CFDF4_BATCH=17`: **FXC Funded Two Phase 100K**
(official, rules read) and **Alpha Forex Capital Pro One Phase 100K** (challenge official, funded rules and index leverage
not published: flagged). Batch 16 result: Lark Beta FAIL C4 ($11,884, ratio 1.9); FXIFY Pass Now Pay Later PASS on Stage A
($17,343 at OD615 f0.1 k6), but Stage B (context) found OD615 has no tick data: the old code ran it on near-empty frames
(−$11, a pipeline bug, now guarded); at the pre-registered Stage B setting (bot OD575 f0.125 k8) it makes $1,237 on ticks
(2021-23 $707, 2016-20 $1,712, 61% never paid). Not usable with the bot as built; an OD615 bot setting would need its own
tick data and test. Earlier Stage B runs all used OD575/OD590 and are unaffected.

**Batch 17 result (22 Dec).** FXC Funded Two Phase 100K: FAIL C4 ($8,189/yr 2024-26 at OD600 f0.15 k8; ratio 1.5; the 5%
first-payout cap with reset and 14-day cycles eat it). Alpha Forex Capital Pro One Phase 100K: Stage A SIMILAR $45,005
(2016-20 $25,767, 2021-23 $43,346, cash $2,745, ratio 16.4, flip median $23,114, real at the 98th percentile); Stage B
ticks (context) $39,418, cash $3,294, first payout median 69 days (90%: 190), 2% never paid. A second render of its
/funding page then showed the funded rules officially: 5% daily, 10% max, 1:100 max, rewards every 7 days, split up to
100% (we priced 90%), so the "assumed" funded rules are now read. Not published: index leverage (sized at 8), a
restricted-country list. **Credibility red flags (third-party, 22 Dec):** Trustpilot withholds its rating after removing
fake reviews, and the newest reviews say funded payouts went unpaid for weeks to months; PropFirmMap trust score 0/100,
payout reliability F, "high risk"; its own terms say payouts are discretionary and fees non-refundable; it says
"registered in Geneva" while Trustpilot lists the United States. Verdict: priced pass, **not recommended** (payout risk);
listed for Jx as a your-call item only.

**Batch 18 (pre-registered 22 Dec, before running): CMC Funded Direct at its official fee.** The challenges page lists
Direct at $149/$249/$349/$549 for 10K/25K/50K/100K; batch 10 assumed $599. Same rules (10% target, 4% daily, 6% static,
3 days, fee refunded at first reward). Stage A then Stage B ticks at $0 and $8/lot (`CFDF5_COMM_USD=8`), same pass bar.
Also checked on official pages after Jx's fifth outside review: AIFO's EA page, homepage and rules page all say EAs are
allowed on 1-Step and 2-Step and their funded accounts; the "automated means" clause in its T&C (8.5.6) is about scraping
the website, not trading. No conflict. Its "no identical strategies across different accounts" line stands (one account).

**Batch 18 result.** CMC Funded Direct 100K at $549: Stage A $35,508 (cash $3,294, ratio 10.8, SIMILAR). Stage B ticks
$0 commission: 2024-26 $29,971, 2021-23 $36,988, 2016-20 $24,734, cash $4,392, first payout 58 / 188 days, 0% never paid
(re-run identical). At $8/lot: $14,268 / $15,961 / $3,319, cash $8,749 (ratio 1.6: fails the bar). Unchanged open points:
Malaysia (no restricted list readable; its privacy policy names support desks in Malaysia, which points to yes but is not
proof), US100 commission, and a bot port to its Trader API.
