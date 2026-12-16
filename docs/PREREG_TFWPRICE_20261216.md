# PREREG TFWPRICE (2026-12-16): The Funded Way Instant Rapid PRO Way on its own rules

Why: INSTMAP (`docs/PREREG_INSTMAP_20261216.md`, `docs/jx_runs/instmap_20261216.txt`) shows every static-floor instant
shape pays a zero-edge strategy at fees well above $600/100K. The Funded Way (TFW) is the bot-friendly instant firm with
the best record found so far (PropFirmStats: 206 verified payouts, $372K; PropFirmMatch: unlisted, 0 warnings).

## Stage 0 (desk check, sources)
- Price (thefundedway.com store table, 2026-12-16): Rapid PRO Way 50K **$439**, 100K **$679**; live code WINTER40 (-40%):
  $263 / $407. Official.
- Rules (TFW's own article "instant account sizes", 2026): 3% daily (from the higher of balance/equity at 00:00 broker
  time), **6% Smart Drawdown trailing the equity peak until 3% below the start, then locked**, no consistency, 80% split,
  on-demand rewards, ≥ 5 qualifying days between rewards (a day counts if it closes ≥ +0.5% of size on closed trades),
  5% profit threshold, minimum request 1%, **first two rewards capped at 10% of size and ≤ $5,000 (excess removed)**,
  indices 1:10. Official.
- Malaysia: not on TFW's restricted list (T&C §5, updated 09.01.2026). Official.
- Bots: "EAs allowed (pre-approval on funded)", copy trading across different holders banned (PropFirmStats,
  third-party); TFW's help-centre wording is being fetched (render `inst48`); if it bans EAs on instant, TFW is out.
- Discretion: T&C 1.5/12 (refuse service; terminate for abuse/prohibited conduct per FAQ). Same class as every firm.

## Stage 1 (this test)
Trades: CFDNEW random brackets (structure test; US100 = NQ 1m; one entry/day 09:35-14:30 NY, random side, exit 15:55)
with S ∈ {15,30,60} pts, k ∈ {1,2,4}, risk {0.5,1,1.5,2}% capped by 1:10 notional, 20 seeds; and N3 (turn of month,
L ∈ {0.5,1,2,3,5}, swap 7%/yr). Costs 1.5 pts/round trip (2x check). Inputs known at each decision: entry time/side
(random, at entry), size (fixed risk, at entry), exits (stop/target/time), reward request (balance and qualifying days
known at the close that triggers it).
Simulator: `scripts/tfw_price_20261216.py` (independent, no recycle()). Breach when balance − trade MAE ≤ floor or MAE ≥
3%; judged order is pessimistic (the trade's MFE raises the trailing floor before its MAE is checked).
After a reward: judged 'lock' (floor stays at −3% of start; a reward needs ≥ 5% profit so the floor has always locked),
context 'reset' (floor back to −6% trailing).
Selection: cell with the best 2016-20 median at the list fee, 'lock', 1x cost; 2021-23 and 2024-26 read once.
PASS (per account, list fee, 'lock'): 2021-23 ≥ 0, 2024-26 ≥ $3,000/yr, ROI ≥ 49% (cash = median worst dip), 2x cost
2024-26 > 0. A random-bracket pass is a structure finding: before money it needs the help-centre bot rule, a rule-based
entry with the same bracket shape, and Jx's go-ahead (one account at a time; no copy trading).
