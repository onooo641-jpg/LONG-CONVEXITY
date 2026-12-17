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

## Addendum A (2026-12-16, after the first run, before the re-run): the first run is VOID
TFW's help centre (render `inst48`, official, read after the first run) corrects two inputs:
1. **Price.** The store table's prices already include the live 40% code (2-Step 10K shows "$92 ... $55, 40% OFF" and
   the table lists $55). Rapid PRO Way list (help article 12903576, 15 Oct 2026): 50K **$733**, 100K **$1,133**;
   with the 40% code: **$439 / $679**. The first run's "$407 with code" was a double discount.
2. **Rapid PRO Way risk rules** (Prohibited Trading Practices §9, 26 Oct 2026, accounts bought after 1 July 2026): max
   risk per Trading Idea **1% of initial balance** (stop-loss within 1 minute), **max floating loss 1%** at any moment;
   1st violation soft breach (split cut to 40% and/or profit removed), 2nd hard breach.
Also confirmed: EAs allowed if own and pre-approved on funded/instant (source or compiled file submitted); identical
trades across accounts = copy trading (banned); indices commission $0; VPS allowed for stability; Malaysia not
restricted; 3 paid payouts on an instant account refund its fee (not modelled; favourable).
Re-run (same simulator plus): risk ∈ {0.5, 0.75, 0.9}% (1% cap with a margin); **a trade whose MAE ≥ 1% of size =
account lost** (MAE plus the trade's cost, i.e. floating loss incl. spread; judged; context: ignored); N3 dropped (overnight holds breach the 1% floating cap). Fees judged at
list ($733 / $1,133); current-code price ($439 / $679) reported. Selection, windows and PASS bar as before.

## Result (re-run under Addendum A) — `docs/jx_runs/tfw_price_20261216.txt` (void first run: `tfw_price_20261216_void.txt`)
Random brackets (structure test), median of 20 seeds, judged reading ('lock', 1% floating rule, list fee):
- **100K at $1,133 (list): S=60 k=4 risk 0.9%: 2016-20 $1,222, 2021-23 $9,462, 2024-26 $8,209/yr, cash $8,428, ROI 97%,
  2x cost $6,497 → PASS (structure).** At the live code price $679: $3,100 / $13,191 / $12,779, cash $4,753, ROI 269%.
  ~11 accounts bought and ~5 rewards per year.
- 50K at $733 (list): 2024-26 $285/yr → fail; at $439: $4,042/yr, ROI 92%.
The 1% floating rule never bound at these settings ('nofloat' rows identical). Not modelled: fee refund after 3 paid
rewards (favourable), spreads beyond 1.5 pts (2x row covers 3 pts). Before money: Jx's go-ahead, a rule-based entry
with the same bracket (60-pt stop, 4:1 target, flat by 15:55, ≤ 0.9% risk), EA pre-approval by TFW, one account at a
time (identical trades on several accounts = copy trading).

## Addendum B (2026-12-16, before running): rule-based entries with the passing bracket
A live bot should not trade coin flips (TFW asks for the EA's logic at pre-approval). Three fixed rules, no tuning,
each with the bracket that passed (stop 60 pts, target 240 pts, flat by 15:55 NY, risk 0.9%, 1:10 cap), one trade/day:
- **RB1 opening drive:** at 10:00 NY, trade in the direction of the 09:30→10:00 move (skip if flat).
- **RB2 prior day:** at 09:45, trade in the direction of the prior session's 09:30→15:55 move.
- **RB3 gap fade:** at 09:45, trade against the overnight gap (09:30 open vs prior 15:55 close; skip if |gap| < 5 pts).
Inputs known at entry (bars up to the entry minute). Same simulator, judged reading, PASS bar and fees as Addendum A
(list $1,133 judged, $679 reported). Own-capital net on $100K at the same size reported as context.

### Addendum B result (`docs/jx_runs/tfw_rules_20261216.txt`; re-run identical; Addendum A re-run identical)
| rule | list $1,133: 16-20 | 21-23 | 24-26 | cash | ROI | 2x cost 24-26 | $679: 24-26 | own capital $/yr | verdict |
|---|---|---|---|---|---|---|---|---|---|
| RB1 opening drive | $2,996 | $12,511 | $6,812 | $9,064 | 75% | $4,537 | $13,618 (ROI 251%) | −$2,022 | **PASS** |
| RB2 prior day | $1,331 | $3,532 | $27,219 | $5,665 | 480% | $23,310 | $32,284 | −$190 | **PASS** |
| RB3 gap fade | $4,439 | −$841 | $3,377 | $17,458 | 19% | $2,538 | $10,025 | −$7,331 | fail |
Both passing rules lose money on own capital: the profit is TFW's structure (fees capped, rewards paid), as at Lucid.
RB1 is the steadier (all windows positive at list and 2x cost); RB2's 2024-26 is regime-heavy (2021-23 $3.5K).
Open risks: TFW's discretion (EA pre-approval can be refused; "highly correlated activity" review), the first two
rewards capped at $5,000, one account at a time, slippage through the stop could breach the 1% floating cap (soft
breach first).

## Erratum (2026-12-17): Addendum B's rules were not what they were called
`scripts/tfw_rules_20261216.py` took the first bar with minutes ≥ 570/585/600, which is the 18:00 NY evening-session open.
"RB1 opening drive at 10:00" actually traded the direction of the first 18:00 bar and held to 15:55 next day (RB2/RB3 the
same timing). The Addendum B figures ($6,812/yr at list etc.) describe that overnight rule, not an opening drive. The
random-bracket result (Addendum A, entries 09:35-14:30) is unaffected. The real opening drive is priced in
`docs/PREREG_CFDDEEP_20261217.md` (TFW 100K OD 09:45 S30 k3: 2024-26 $20,338/yr at list; $13,855 at 0.75% with +2 pts slip).
