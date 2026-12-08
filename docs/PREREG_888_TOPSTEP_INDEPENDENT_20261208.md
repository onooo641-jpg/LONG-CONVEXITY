# PREREG #888 (2026-12-08): strategies that make money at Topstep on their own, independent of the friend

**Why (Jx's option 3).**
- W cannot run at Topstep beside the friend: 69.5% of W's trades match his (#884).
- Jx's Asia/London streams fail there (#885).
- This test searches every strategy family already in the repo except the friend's own (`ltf_sweep`). Streams are chosen
  only for profit at Topstep, and only if they trade independently of the friend.
- This is not a rewrite of W. No W variant is in the pool, and no parameter is tuned to lower the overlap.

## Rules gate
`backtest/rules_register.py` entry "Topstep 50K Consistency (own independent strategies #888)": 0 unknown.

Risks:
- coordination (measured here);
- news (NY-hours entries);
- call-up;
- 30-day inactivity;
- stacking.

Firm model `A.FIRMS_COST["Topstep"]` (as #885):
- Consistency path;
- $2,000 EOD trailing floor checked on open P&L in real time;
- $49/mo, reset $49, activation $149, API $14.50/mo.

List price is the base case.

## Pool (fixed now, frozen parameters, nothing tuned)
- **ICT families** (`strategies/registry.py`, published parameters) on NQ and ES (5-minute bars resampled from 1-minute):
  `po3_judas`, `silver_bullet`, `turtle_soup`, `ob_retest`, `breaker_retest`, `sfp_reversal`.
  `ote_retracement` is excluded: it failed #822's replay gate.
- **or5_retest** on NQ and ES (defaults).
- **Session ORB, New York** (#828 code, 1.25R, #832 range filters): NQ/ES/YM/RTY × 15/30/60 min.
- **#886 GAP and ONB grids** on NQ/ES (36 settings, as registered in #886).
- **Fills:** `C875.FILLS` (through entries and exits, certain-only fill bar). Risk $900 per trade.

## Decisions and when their inputs are known
| Decision | Input | Known when |
|---|---|---|
| Enter, size, exit | Each strategy's own bar logic | At the bar it acts on (existing code) |
| Select | SEARCH 2016–20 results only | Before 2021 |
| Independence filter | SEARCH-period overlap with the friend's original | Before 2021 |
| Anti-hedge | Jx's own open positions | Real time (`no_cross_hedge`) |

## Selection
1. Each stream is run alone on one Topstep account. SEARCH $/yr is the score.
2. **Independence filter (SEARCH trades only).** Uses the bands fixed in #884 before any result:
   - "same" = share of the stream's trades with a friend-original trade in the same direction within 5 min;
   - "opposite" = share of the stream's trades with an opposite friend trade open at the same time;
   - a stream is kept only if both shares are below 10%;
   - 10–30% is a grey zone, reported to Jx but not selected;
   - above 30% is out.
3. Rank the kept streams with SEARCH > 0. Take the top 5, at most one per (family, market).
4. Run `no_cross_hedge` across the 5 Topstep streams and the 5 Lucid #829 streams (Topstep bans opposite positions
   across a user's accounts).
   - **Addendum A (before any run):** the friend's trades are not in this filter. Skipping trades because of his open
     positions would need his live positions, and that sharing is itself coordination. Opposite overlap with him is
     measured instead.

## Measures
- Topstep set at $900 (and $1,300 for information): net $/yr after FX and API for SEARCH / VALIDATE / HOLDOUT / JUDGED,
  plus max cash.
- Each selected stream's overlap on 2016–26: same, opposite, and a chance level. The chance level is the overlap with the
  friend's trades moved to the next trading day at the same clock time, i.e. the overlap that session timing alone
  produces.
- W's overlap and chance level, for context.
- Each selected stream's longest gap between trades, 2021–26 (30-day inactivity rule).

## Pass (same bars as #885)
At list price, $900 risk:
- JUDGED ≥ $5,000/yr;
- HOLDOUT ≥ $3,000/yr;
- max cash ≤ $10,000;
- every selected stream is below 10% same and below 10% opposite on 2016–26.

A pass here makes the streams **candidates only**. Before any money they need the executable replay gate (bridge
replay, as #822/#829) and a Sim forward run.

Kill early if no stream survives step 2 with SEARCH > 0.

## Addendum B (after a crash, before any result was printed)
The first run crashed in the loss-limit model on `OR5 ES`, which has 1 trade in 10 years (`OR5 NQ` has 0). Mechanical fix:
a stream with fewer than 2 trades in a window scores $0 there. No rule, pool or bar changed.
Second crash, also before any result was printed: `OR5 NQ` (4 trades in HOLDOUT) gives the account model an empty timeline.
Same treatment: it scores $0 in that window.

## Result (`docs/jx_runs/topstep_indep_888_20261208.txt`): FAIL
- **Pool:** 64 streams, each on one Topstep 50K account at $900.
- **Selected:** only one stream is both independent of the friend (below 10% same and opposite) and positive in
  2016–20: GAP NQ 0.25/0.5/0.5.
  - $/yr: SEARCH $1,447, VALIDATE −$555, HOLDOUT $2,017, JUDGED $754.
  - At $1,300 risk: JUDGED $2,455.
  - Bar: $5,000. FAIL.
- **Without the overlap filter it still fails** (information). The top 5 by SEARCH, one per family and market (ORB YM 15,
  GAP NQ 0.25/1.0/0.5, ORB RTY 30, ONB NQ 1.0 mid, GAP ES 0.5/1.0/0.5), sum to about $3.7K/yr JUDGED before FX and API.
  Topstep's real-time floor is the limit, as in #885.
- **Overlap is coincidence for the independent family:**
  - Selected stream: same 0.0% (chance 0.0%), opposite 7.4% (chance 7.3%).
  - Every New York session-ORB stream has 25–39% "opposite while both open", because both bots hold positions in the
    same hours.
- **Context, W:** same 69.5% against a chance level of 2.9%.
- **The ICT families lose at Topstep** in every window (−$0.3K to −$2.5K/yr).
