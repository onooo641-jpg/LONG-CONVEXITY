# PREREG CFDSWEEP (2026-12-16): Z and W at CFD prop rule shapes, full grid

**Why (Jx, 2026-12-16):** "Did you try thousands of combinations for CFD?" No. #296 priced only FTMO 2-Step, with the
old friend book (not Z) at one risk. #862 priced only the own session streams, on 4 templates, at one risk.
**Z and W were never priced at any CFD prop shape.** This test is the grid.

**What is searched:** rule shapes × account sizes × risk per trade × breach basis, for Z and W. Strategies are not
searched: Z and W are already the survivors of earlier searches (#868 tried 1,000 W configs). Picking the best of
thousands of new strategies on one window would select luck, so the grid is chosen on 2021-23 and read once on 2024-26.

## Data and book (all inputs known at decision time)
- Z = `LTFSweepConfig()` defaults; W = `P877.STRATS["W"]`; book `C875._book(bars, kw, 1300, late)`, certain-only
  fills, snapped orders, on-time and 1-min-late books, **worse of the two** reported.
  Entry, size, stop, target and exit are the book's own (all known at the order's `valid_from`).
- US100 stands for NQ. Trades are scaled linearly to the grid's risk (CFD lots are fractional, 0.01 lot).
- **CFD cost:** 1.5 index points per round trip per NQ-equivalent micro ($3 per micro), replacing the futures commission
  (#296/#862 registered value). Info only: 1.0 point and 3.0 points.
- FX 1.5% on positive $/yr (as AUDITW). No CrossTrade fee (MT5 route; connector not built, noted).
- Engine `recycle()` through `own_portfolio_822.series` (as #862). Breach basis per cell: real-time on open equity
  (`realtime_mll=True`, the CFD standard) or close-only (exists at few CFD firms; a close-only pass counts only if a
  real firm with that basis is then found and verified).
- Daily loss: the engine's day limit (closed day P&L). Z/W take at most ~1 trade per day, so the risk cap
  (risk < daily limit) is the binding guard; a cell with risk ≥ daily limit is skipped.

## Grid (fixed before any figure)
Shapes (targets, daily, max loss as % of size; split 80%; fee refunded on first payout for evaluations):

| key | type | target(s) | daily | max loss | other |
|---|---|---|---|---|---|
| A | 2-step | 10% / 5% | 5% | 10% static | |
| B | 2-step | 8% / 5% | 5% | 10% static | |
| C | 2-step | 8% / 4% | 4% | 8% static | 90% split |
| D | 1-step | 10% | 3% | 6% static | |
| E | 1-step | 10% | 4% | 6% trailing, locks at start | no refund |
| F | 1-step | 8% | 4% | 5% trailing, locks at start | no refund |
| G | instant | — | 3% | 5% trailing, locks at start | 15% consistency, no refund |
| H | instant | — | 4% | 6% static | 20% consistency, no refund |
| I | instant | — | none | 8% trailing, locks at start | 15% consistency, no refund |

- Sizes: 10K, 25K, 50K, 100K, 200K. Prices: evaluations $90 / $190 / $300 / $500 / $1,000; instant ×2.
- Risk per trade: 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0 % of size (skipped where ≥ daily limit).
- Breach basis: real-time, close-only.
- Plan = 5 accounts of the cell (same book, as the Lucid plan). Total cells ≈ 2 × 9 × 5 × 9 × 2 = 1,620.

## Selection and pass (registered)
1. Rank cells by 2021-23 ROI ($/yr ÷ cash) among cells with 2021-23 $/yr ≥ 0. Top 10 per basis go to step 2.
2. Read 2024-26 once for those. **PASS** needs all of:
   - 2024-26 ≥ $3,000/yr (5 accounts) and 2021-23 ≥ $0;
   - ROI 2024-26 ≥ Topstep's at $1,300 (49%), cash = max hole over 2021-26;
   - 2× cost (3.0 points) 2024-26 $/yr > 0 (#862's T4 failed exactly here);
   - both neighbouring risk steps have 2024-26 $/yr > 0 (not a knife-edge cell).
3. A real-time PASS → read the firms with that shape (Stage 0: Malaysia, own EAs, US100 on MT5/cTrader, no cross-firm
   strategy ban), rules gate, then price on their own rules. A close-only-only PASS → search for a firm with that basis.
4. Reported for every selected cell (not a pass condition): coin-flip median and share positive (200 runs, seed 1,
   `M.single`'s flip), worst dip.
5. If nothing passes: CFD prop family stays KILLED for Z and W as well.

Kill-only: this stage can kill; a pass here only opens firm reading, never a plan figure.

Command: `uv run python -m scripts.cfdsweep_20261216 | tee docs/jx_runs/cfdsweep_20261216.txt`

## Result (2026-12-16; `docs/jx_runs/cfdsweep_20261216.txt`): W passes on one shape; Z fails everywhere
- 1,580 cells run (risk ≥ daily limit skipped). 418 have 2021-23 $/yr > 0.
- **Z: no cell reaches the selected top 10.** Best Z cell is H (instant, 6% static) realtime 2.5%: 2021-23 $78,776/yr but
  cash $69,731 (113%); it is out-ranked by W cells. Every trailing shape (E, F, G) loses money for Z.
- **W, shape H (instant, 4% daily, 6% static, 20% consistency):** registered PASS at 2% and 3% risk, both bases.
  Realtime 100K at 3%: 2021-23 $138,971/yr, **2024-26 $67,724/yr**, cash $65,000 (ROI 104%), 2× cost +$16,619/yr,
  neighbours positive, **coin flip median +$10,946 (69% positive)** → the shape itself pays random play.
  Realtime 100K at 2%: 2024-26 $36,121/yr, cash $40,000 (90%), 2× cost +$4,278. (Per 5 accounts; 200K rows are ×2.)
- W fails the 2× cost check at 1.5% and 2.5% (realtime) and at 2.0/2.5% (close-only): the pass is cost-sensitive.
- **What the pass rests on (not a plan figure):** payouts as soon as profit exists, no payout cycle, no cap, 80% split,
  instant price = 2× an evaluation ($1,000 per 100K), static floor that never moves. Real instant accounts usually add
  14-day cycles, minimum profit days, caps and lower splits. Stage 0 now reads real firms with this shape and prices
  them on their own rules (same engine). Candidates found so far (third-party lists, to verify): City Traders Imperium,
  FundYourFX Instant, Sure Leverage Funding, Blue Guardian, FXIFY Instant, Instant Funding, Vanta Trading Instant,
  Iceberg, Mubite.
- Re-run: identical (`diff` of the two outputs, 2026-12-16).

## Addendum A (2026-12-16, before any firm page is read or priced): Stage 1 pricing of real instant-static firms
Each Stage-0 survivor is priced with the same books and engine, on its **own** published rules, plus:
1. **Leverage cap.** Contracts per trade are capped so notional ≤ leverage × account size (NQ-equivalent micro
   notional = entry price × $2). A capped trade keeps its stop and scales P&L/MAE down. Leverage = the firm's published
   index leverage; if unpublished, priced at 1:20 and 1:50 and the worse is judged.
2. **Payout timing** as published (first payout after N days, then every N days; minimum; caps; split). If a rule is
   unclear, the firm is priced "as if allowed" (CLAUDE.md 2026-12-08) and marked risk.
3. **Risk per trade** chosen by 2021-23 among the CFDSWEEP grid steps (0.25–3%, < daily limit); 2024-26 read once.
4. Same PASS bar as the sweep (2024-26 ≥ $3,000/yr, 2021-23 ≥ 0, ROI ≥ 49%, 2× cost > 0, neighbours > 0), plus the
   rules gate (22 categories) before any plan figure. Strategy W only for the verdict (Z context).

## Addendum B (2026-12-16, before pricing): real instant-static products (PropFirmStats table "verified 9 Oct 2026",
`data/public/prop7_render_inst38.json.gz`; third-party, so a pass still needs the firm's own pages + rules gate)
| Product (100K) | Floor | Daily | Consistency | Payout timing modelled | Split | Price |
|---|---|---|---|---|---|---|
| Blue Guardian Instant | 10% static | 4% | 20% | immediate (on-demand) | 90% | **unknown → $1,000 and $2,000** |
| IFUNDS Instant | 6% static | none | none | immediate (none published) | 50% (scales to 90%; 50% judged) | $2,200 |
| OFP Instant | 5% static | 3% | none | every 30 days (monthly) | 80% | $1,499 |
| Evercrest Static Instant | 5% static | 3% | 20% | every 14 days | 80% | $1,699 |
| PropXP Instant | 6% static | 3% | 20% | every 14 days | 90% | **unknown → $1,000** |
Leverage 1:20 and 1:50 (worse judged); W verdict, one account (CFD firms usually ban identical trades across own
accounts as copy trading; the 5-account figure is ×5 only if the firm allows it). Same PASS bar as Addendum A.
Minimum-profitable-day rules (0.5% days) are not modelled (favourable).

## Addendum B result (`docs/jx_runs/cfdsweep_instant_20261216.txt`): W passes only at an assumed price
- Blue Guardian Instant 100K at **assumed $1,000**: W PASS (1:20 worse case, 3%): 2021-23 $23,147, **2024-26 $8,944/yr
  per account**, cash $5,000, ROI 179%, 2× cost +$5,323. At $2,000: fail (2× cost −$259). Price decides it.
- PropXP Instant 100K at **assumed $1,000**: W PASS on a knife edge (2× cost +$128).
- IFUNDS ($2,200, 50% split), OFP ($1,499, monthly), Evercrest ($1,699, 14 d): W fail.
- Context, Z (not judged): OFP 2024-26 $27,483/yr per account (cash $10,402, 264%, 2× cost +$19,350); Blue Guardian
  $22,129 ($1,000) / $17,597 ($2,000); PropXP $21,978; IFUNDS $14,249; Evercrest none.

## Addendum C (2026-12-16, before running): Z out-of-sample on 2016-2020 for these products
Z's figures above were context, so they are not a pass. A clean check on data not used by any step here:
for each product, Z at the risk step chosen above (by 2021-23 ROI, worse leverage), run **2016-01..2020-12** once.
Z survives a product only if 2016-20 $/yr > 0 **and** 2016-20 at 2× cost > 0. Survivors then need the firm's own pages
(Malaysia, EAs on US100, leverage, real price, per-trade risk caps such as OFP's "1% rule", copy rules) and the rules gate.

## Addendum C result (`docs/jx_runs/cfdsweep_zoos_20261216.txt`): Z KILLED on all five products
2016-2020, one account, chosen risk/leverage: Blue Guardian ($1,000) −$4,066/yr (cash $40,214), Blue Guardian ($2,000)
−$15,261, IFUNDS −$24,468 (cash $133,198), OFP −$13,770 (cash $102,493), PropXP −$5,661; all negative at 2× cost too.
Z's 2021-26 profit on these shapes does not hold in 2016-20: era-specific, not structural.

## Addendum D (2026-12-16, before running): Blue Guardian and PropXP on their real published rules
Source: `data/public/prop7_render_inst39.json.gz` (PropFirmStats firm pages, third-party; blueguardian.com/pricing 404,
propxp.com/instant-funding 404, so official pages could not confirm). Addendum B's Blue Guardian row was wrong:
| Product (100K) | Floor | Daily | Cons. | Split | Payouts | Index leverage | Price | Extra rule modelled |
|---|---|---|---|---|---|---|---|---|
| Blue Guardian Instant Standard | **6% trailing** (closed balance, locks at start, as the template) | 3% | 20% | 80% | on demand | **1:10** | **$779 list** ($506 with code, context) | "Guardian Shield" closes a trade at 1% open loss: run with and without, worse judged |
| PropXP Instant | 6% static | 3% | 20% | 90% | every 14 days | 1:50 (and 1:20, worse judged) | **not published** → grid $500/$750/$1,000/$1,250/$1,500/$2,000 | 2-minute minimum hold: profit of winning trades held < 2 min set to 0 (cost kept) |
W verdict, one account (PropXP bans copy trading; Blue Guardian copy rules unread). Same PASS bar and risk selection as
Addendum A/B. Blue Guardian: PASS/fail at $779. PropXP: the highest grid price at which W passes is reported as the
breakeven; verdict OPEN (price needed) if W passes at ≥ $750, KILL if it fails at every price. Not modelled (favourable):
Blue Guardian's ban on news trading on Instant Standard; PropXP's 6% first target / 3% per-cycle target and news add-on.
Malaysia not confirmed for either (Blue Guardian "160+ countries"). Z context only (killed in Addendum C).
Inputs known at each decision: same as Addendum A (trade-level, pre-trade size; Shield and 2-min rule act on the trade's own path).

## Addendum D result (`docs/jx_runs/cfdsweep_real_20261216.txt`): W KILLED at both; CFDSWEEP closed
- Blue Guardian Instant Standard 100K on its real rules (6% trailing, 3% daily, 1:10 index leverage, Shield worse case),
  $779 list: W 2024-26 **−$371/yr**, 2× cost −$4,687 → fail (at the $506 code price: $967/yr, 27%, 2× cost −$3,044 → fail).
- PropXP Instant 100K with the 2-minute hold rule (20.9% of W's trades are winners held < 2 min): W fails at $500 and has
  no risk step with 2021-23 ≥ 0 at $750 and above → KILL.
- Z context only (killed out-of-sample in Addendum C): Blue Guardian $779 $5,130/yr (82%); PropXP $500 $7,944/yr.
- Addendum B's W passes came from rules that were wrong (Blue Guardian static 10%, 1:20+ leverage) or a price assumed.
  On the published rules no CFD product passes for W or Z. CFDSWEEP verdict: **KILL**.
