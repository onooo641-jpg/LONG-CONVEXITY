# #876 Jx's five own streams (#829 P5, Lucid) under the conservative fill-bar rule (pre-registered 2026-12-08)

## Why
FILLBAR (7 Dec) found that the engine let a fill bar's high/low hit the target when 1-minute OHLC cannot show that the
target came after the fill. FILLBAR-B (real NQ trades) showed that in about 74–78% of such trades the target came first, so
the conservative reading (`fill_bar_target="certain_only"`) is close to reality. The #829 streams (session ORB, 1.25R)
have never been checked under this rule. Their planning figure is #850's: **through entries, Lucid micro commissions,
$12,920/yr 2021–26 and $11,812/yr HOLDOUT** for 5 Lucid accounts.

## Data and model
- Same streams, sessions, ranges and anti-hedge as #829/#850 (`scripts.p5_through_829_20261201` book: NQ ASIA/LONDON/NY,
  ES NY/LONDON, 1.25R, $900), Lucid model as #850 (`L.plan`, #842 scaling, #843 move-to-live), commission variant A
  (Lucid micros $1.00).
- Windows: JUDGED 2021-01..2026-10, HOLDOUT 2024-01..2026-10.

## Variants (all reported)
| # | Entry fill | Exit fill | Fill-bar target |
|---|---|---|---|
| V0 | touch | touch | allow (check: should reproduce #850 touch A, $13,926 / $13,730) |
| V1 | through | touch | allow (check: #850 through A, $12,920 / $11,812) |
| V2 | through | touch | certain_only |
| **V3 (headline)** | **through** | **through** | **certain_only** |
| V4 (descriptive) | V3 + entries 1 minute late | | |

Same-bar exit share (`exit_ts == entry_ts`) per stream for V1.

## Time each input becomes known
Orders come from the session's opening range, known at the range's end; entries are limit orders valid after that; exits
are the bracket's stop/target or session end. Nothing uses later data. The fill-bar rule only removes target exits that
OHLC cannot order; it never chooses trades by outcome.

## Decision
- **#829 STANDS** if V3 is at least 80% of the planning figure in both windows (≥ $10,336 JUDGED and ≥ $9,450 HOLDOUT).
- Otherwise **#829 REVISED**: V3 becomes the planning figure in README and START_HERE.
- If V0 or V1 do not reproduce #850 within $50, stop and find why before reading V2–V4.

## Execution
`uv run python -m scripts.own_streams_876_20261208 | tee docs/jx_runs/own_streams_876_20261208.txt`; re-run once and
confirm identical; ledger row OWN876; CANDIDATES #876.
