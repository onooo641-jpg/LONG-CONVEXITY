# PREREG LUCIDLIKE (2026-12-09): why Lucid earns ~3x the others, W at Topstep, and a search for Lucid-like firms

Jx asked:
- why every firm except Lucid earns about a third as much;
- whether the session streams are really the best use of Topstep;
- to find more firms with Lucid-like profits.

## A. Decomposition (information only, no pass/fail)
- **Base:** the FIRMFIT Lucid pipeline (`FF.price("Lucid", …)`, 5 accounts), cells W $1,300, Z $1,300 and Session $1,300.
- **Variants, each worse-of on-time and 1 min late, all four windows:**
  - (i) as modelled: the loss limit is checked on end-of-day closed balance (`realtime_mll=False` in `L.RULES`,
    `L.FUNDED` and `L.LIVE`);
  - (ii) the loss limit is checked on open P&L in real time in all three stages (`realtime_mll=True`, `realtime_eval=True`);
  - (iii) = (ii) minus $49/month per account ($2,940/yr for 5), the typical monthly fee elsewhere; $/yr only, cash
    not recomputed.
- **Reported:** 2024–26 $/yr and max cash for each. The share of the gap explained by (ii) versus (iii) is stated as
  arithmetic on these figures.

## B. W at Topstep (test)
- **Why now:** W was kept out of Topstep only for its ~70% same/opposite overlap with the friend (#884). The friend will
  not trade until 2028 (Jx, 2026-12-09), and W is Jx's own setting.
- **Method:** FIRMFIT Topstep branch exactly as TOPSTEPZ:
  - `C892.TS_RULES`, API $174/yr, FX;
  - 5 accounts, worse of on-time and 1-min-late;
  - cells W $900 and W $1,300, choice by 2021–23.
- **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash 2021–26 ≤ $15,000.
- **Comparison (information):** the existing Topstep figures:
  - Session $1,300: +$9,702 / $8,029 cash;
  - Z $1,300: +$11,679 / $23,929.

## C. Lucid-like firms (Stage 0, then FIRMFIT pricing for survivors)
**Lucid-like means all of:**
- bots allowed (own strategy at least);
- Malaysia not restricted, and the site reachable without a VPN;
- the loss limit is judged on closed end-of-day balance, not open P&L;
- at most $150 per account one-time, or $60/month.

**Firms checked:**
- Re-opened because their kill reason was the friend clause, and W and the session streams are Jx's own:
  - Goat Funded Futures;
  - Blueberry Futures (Z stays out: "system obtained from a friend").
- Apex Trader Funding: its bot policy is unresolved in the repo.
- Any firm a directory scan for "end of day drawdown" futures firms surfaces that is not already in
  `docs/radar/prop_firms.csv` or PROPSEARCH4–9.
- **Out:**
  - The Trading Pit: site not reachable from Malaysia without a VPN;
  - Tradeify, MFFU, FundedNext and Alpha: Malaysia restricted on their own pages.

**Steps:**
- Official pages are rendered via `scripts/prop7_render.py` (GitHub Actions).
- Each survivor gets:
  - a 22-category register entry (0 unknown; unclear points priced as allowed and marked risk);
  - an addendum here pushed before its run;
  - the FIRMFIT method (Z, W, Session × $900/$1,300, the firm's cap or 5 accounts, worse-of, choice by 2021–23, same pass bar).

## Decision times
As FIRMFIT:
- trade entries and exits come from each strategy's own bars;
- account events from account state at each close;
- the cell is chosen on 2021–23.

## Records
- `uv run python -m scripts.lucidlike_20261209 | tee docs/jx_runs/lucidlike_20261209.txt` (A and B), re-run identical.
- Ledger rows LL-A, LL-B (+ one per priced firm), CANDIDATES rows, NOTES_JX line.
