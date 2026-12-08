# PREREG FINOTIVE (2026-12-09): Finotive Futures 1-Step 50K priced as if the open points are allowed

Written before any Finotive figure. Jx (2026-12-08): firms dropped for copy-trading clauses come back now that the friend
does not trade there. Finotive passed Stage 0 for Jx's own streams on 2026-12-02 (#860: Malaysia OK, own bots allowed,
NinjaTrader path) and was never priced: its commission is not published (Support Q21, no answer). Under the refined
no-email rule an unclear point is priced as if allowed (rules gate "risk"), not dropped unpriced.

## Question
Does Finotive 1-Step 50K pass the FIRMFIT bar with Z, W or Jx's five session streams?

## Rules (register entry "Finotive 1-Step 50K (own streams #860)", official help centre read 2026-12-02)
- Evaluation: $3,000 target, $2,000 EOD trailing drawdown (breach checked on open P&L in real time: conservative),
  locks at the start; 40 micros; no consistency, no minimum days, no time limit.
- Price: $179 list (decision), $107 40%-off promo (information); reset at the same price; no activation; no monthly fee.
- Daily loss limit $1,250, soft (flat for the day): modelled as a per-trade cap of $1,250.
- Funded: $2,000 EOD trailing, locks at the start when profit reaches $2,000. Payout: keep a $2,000 buffer; first payout
  needs balance ≥ +$2,500 (buffer + $500 minimum), later cycles +$500 new profit; 3 days ≥ $125 and best day ≤ 40% of
  the cycle's profit (both); min $500; cap $2,000 (first $2,000, later $2,500: $2,000 all, conservative); 90% split.
- After payout 5 the account goes to a discretionary live review: modelled as the account ending (live income $0).
- Account closed after 15 calendar days without a trade (modelled: at least 1 trading day in every 15-day window).
- Commission **unknown**: priced at **$1.88 per micro round turn** (Bulenox level, conservative); information rows at
  $1.24 and $2.50.
- Fees per user: CrossTrade $588/yr (NinjaTrader path), subtracted from $/yr and accrued daily in max cash.

## Risks carried (rules gate "risk", priced as allowed)
- Commission (above). Z and W are the friend's code: Finotive allows "personal automated strategies" and may ask to
  verify ownership; coordination with another person is banned (the friend does not trade now: Jx 2026-12-07).
- Opposite positions across own accounts or other prop firms are banned: the plan-level anti-hedge must cover Finotive.
- "Account rolling" (repeated purchases with aggressive exposure) goes to manual review.
- News: no orders 2 min either side of high-impact releases in funded (not modelled).

## Method (as FIRMFIT / NextProp / Bulenox)
Cells: Z, W, Session (five streams, one per account, anti-hedged) × $900 / $1,300; 5 accounts; corrected engine
(certain-only fills, AUDITW); every figure the worse of on-time and 1 min late. Decision inputs known at each step: the
engine sees only trades up to the current bar (executable replay via `recycle()`).
Choice of (strategy, risk) on 2021–23 worse-of. **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash ≤ $15,000.
Coin flip (1 account, 2021–23, 200 runs, seed 1) as information. A pass goes into the one batched question to Jx
(commission + ownership verification), with the $/yr at stake.

Command: `uv run python -m scripts.finotive_20261209 | tee docs/jx_runs/finotive_20261209.txt`. Re-run once, identical.

## Result (2026-12-09, `docs/jx_runs/finotive_20261209.txt`, re-run identical)

| Cell (5 accounts, worse of on-time / late) | 2021–23 | 2024–26 | Max cash |
|---|---|---|---|
| W $1,300 (chosen on 2021–23) | $6,135 | −$13,781 | $59,456 |
| Session $1,300 | −$10,504 | −$8,322 | $32,327 |
| Z $900 | −$15,495 | −$1,345 | $62,261 |

**FAIL.** Every cell loses in 2024–26. Coin flip (1 account, 2021–23): real $2,484/yr, flips median −$4,324 (0% > 0):
Finotive's rules ($1,000 drawdown room to $2,000 lock, +$500 cycles, $2,000 cap, end after 5 payouts) take money
from a zero-edge trader. Information: commission $1.24 → 2024–26 −$9,214; $2.50 → −$13,292; $107 promo → −$3,970.
No batched question for Finotive.
