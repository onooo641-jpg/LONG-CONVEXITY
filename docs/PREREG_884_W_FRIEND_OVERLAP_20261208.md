# PREREG #884 (2026-12-08): how often does W trade with or against the friend's original?

**Why.** Jx asks whether rewriting the code would let W run at Topstep.
- Topstep's API page (11187768, official) already allows "third-party tools built by others", so who wrote the code
  is not the issue.
- The remaining compliance question is coordinated trading between two people at the same firm. The friend runs his
  original on Topstep (his launcher, 2026-12-02).
- Rewriting the code would not change the trades, so the honest measure is trade overlap. A code rewrite meant to hide a
  shared origin would be evasion, and is not done.

## Data
- W at $1,300 and the original at $1,300 (the friend runs $900; overlap does not depend on size).
- Settings: `certain_only`, strict fills (#875 `_book`), 2016-01..2026-10.

## Measures (per W trade)
- **same:** an original trade on the same day, same direction, entry within 5 minutes.
  - Also reported within 1 minute and within 30 minutes.
- **opposite:** an original trade open at the same time in the opposite direction (cross-person hedge).
- **any:** an original trade on the same day.
- The same three figures for 2024–26.

## Reading (fixed now)
| W trades matching the original (same, 5 min) | Reading |
|---|---|
| < 10% | W is a different strategy in practice. Topstep W is not a coordinated-trading pattern. |
| 10–30% | Grey zone. |
| > 30% | Matches too often. W at Topstep stays out while the friend trades the original there. |

Opposite overlap above 5% is flagged as a hedging risk.

`uv run python -m scripts.w_overlap_884_20261208 | tee docs/jx_runs/w_overlap_884_20261208.txt`. Re-run once, identical.

## Result (2026-12-08; `docs/jx_runs/w_overlap_884_20261208.txt`, re-run identical)
**69.5% of W's trades are the friend's trade:** same day, same direction, entry within 5 minutes (68.8% in 2024–26).
Almost all of these match within 1 minute. Opposite positions open at the same time: 1.2%.

**Reading: > 30%. W at Topstep stays out while the friend trades the original at Topstep.**
- A rewrite of the code produces the same trades, so it cannot change this. Hiding the shared origin would be evasion.
- Two legitimate routes:
  - the friend trades somewhere other than Topstep;
  - Jx uses Topstep for a strategy whose trades do not match the friend's, such as his own session streams (Topstep's
    real-time loss limit made those weak in #854, static).
