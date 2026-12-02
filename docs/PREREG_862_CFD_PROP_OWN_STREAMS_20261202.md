# PREREG #862 (2026-12-02): Jx's own streams (#829) at CFD prop firms that allow bots (MT5 US100/US500)

**Why.** Futures prop firms that fit Jx's setup are exhausted (#821, #841, #856, #860, #861). CFD prop firms are the last
untested family:
- #296 priced only FTMO, and only for the friend's strategy (FAIL: coin flip ≈ 0).
- Jx's own five streams were never priced at any CFD firm.

Asked by Jx ("continue").

**Candidates** (from `docs/radar/prop_firms.csv` and the directory sweep; CFD/MT5, bots allowed per earlier reads):
FTMO, Alpha Capital Group, Audacity Capital, Goat Funded Trader, FundedNext (CFD), The5ers (CFD), FundingPips,
E8 Markets, BrightFunded.

**Stage 0 (official pages, rendered on GitHub; `data/public/prop7_render_<firms>.json.gz`).** KILL a firm if any of
these fails:
1. Malaysia not restricted;
2. own fully automated EAs allowed in evaluation and funded;
3. US100 and US500 offered on MT5 (the execution path to build: the MetaTrader5 Python package on Jx's Windows PC; no
   connector exists yet, so a pass also needs the build);
4. rules published (target, static/trailing loss, daily loss, consistency, payouts, price);
5. no clause banning the same strategy at other firms.

Then **rules gate:** all 22 categories, no unknown.

**Stage 1 (pricing), the #841 method with the #296 CFD settings:**
- #829 book; each stream on its own account, 5 accounts;
- NQ trades stand for US100 and ES trades for US500;
- risk per trade = min(0.45 × max loss, 0.875 × daily loss) (#296 registered rule), trades scaled risk/900;
- CFD cost: 1.5 index points per round trip per NQ-equivalent (replacing the futures commission), as #296;
- real-time loss limit; JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

**PASS (the #841 bar):**
1. 5 accounts ≥ $5,000/yr;
2. holdout ≥ $3,000/yr;
3. cash ≤ $5,000.

**Reported with it (not a pass condition):**
- the coin flip (200 runs, seed 1);
- the worst dip.

A pass is usable only after the MT5 connector is built and dry-run tested.

## Addendum A (before any firm page is read or any figure computed): ES-stream cost and payout cadence
- **US500 cost (ES streams):** 0.5 index points per round trip per ES-equivalent ($2.50 per micro). Typical US500 spread
  is 0.4–0.6 points. US100: 1.5 points, as #296 ($3 per micro).
- **Payouts:** modelled as soon as eligible, as #296. A firm's 14-day cycle is noted, not modelled.
- **Consistency (if any) and min days:** modelled with the existing `XFARules` fields.
- **Sensitivities (information only, not judged):** 2× cost, and 20% lower risk per trade.

## Addendum B (2026-12-02 12:35 UTC, before any figure): structure-class test first (faster)
- Before reading nine firms' pages, the own streams are priced on **standard CFD rule templates** that span the market.
  All 50K, 80% split, payout as soon as eligible, fee refunded on the first payout where noted:
  - **T1 2-step:** 8% then 5% targets, 5% daily, 10% static max loss, $350, refund.
  - **T2 2-step generous:** 8% / 4%, 5% daily, 10% static, $250, refund, 90% split.
  - **T3 1-step:** 10% target, 4% daily, 6% trailing max loss (locks at start), $300.
  - **T4 instant:** no evaluation, 5% trailing max loss (locks at start), 3% daily, $500, 15% consistency, 80%.
- Same #841/#296 method, the Addendum A costs, and the #296 registered risk = min(0.45 × max loss, 0.875 × daily).
- **If no template meets the #841 bar** (≥ $5,000/yr, holdout ≥ $3,000/yr, cash ≤ $5,000), the CFD family is KILLED
  without page reads: the real firms' rules sit inside or below these templates.
- If any template passes, the firms matching it are read and priced on their own rules (Stage 0 as registered).

## Result (2026-12-02; `docs/jx_runs/own_streams_862_20261202.txt`, identical on re-run): CFD family KILLED
| Template | 2021–26 $/yr | Holdout $/yr | Cash | Verdict |
|---|---|---|---|---|
| T1 2-step 8%/5%, 10% static | −$11,419 | −$13,998 | $66,500 | fail |
| T2 2-step 8%/4%, 90% split | −$8,328 | −$10,175 | $48,500 | fail |
| T3 1-step 10%, 6% trailing | −$10,166 | −$12,308 | $60,350 | fail |
| T4 instant, 5% trailing, 15% consistency | +$18,758 | +$15,963 | **$20,732** | fail (cash) |

- **Why:** CFD rules size risk in percent of a static or trailing loss limit. At the registered risk ($1,100–2,200 per
  trade) the streams' losing runs breach accounts faster than evaluations pass.
- **T4 note:** instant funding is the one positive shape, but it needs ~4× the cash bar. With 2× cost it falls to
  $1,964/yr, so it is fragile.
- **No firm pages need reading.** The firm render already started is kept for reference only.
