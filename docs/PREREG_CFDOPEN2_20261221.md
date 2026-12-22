# PREREG CFDOPEN2 (2026-12-21): the same opening-drive trade on DAX, FTSE and Nikkei at their own cash opens

**Question (Jx: "find more ways to push profit higher"; his pasted plan, avenue 3 "additional instruments").** The CFD
bot takes one trade a day, on US100 at the New York open. US500/US30 were tested before (CFDMORE-B, CFDBOOST) and lost to
US100 because they trade the same open, the same hours and the same news. Untested: indices whose cash session opens at
a different time. If the opening-drive effect exists there, each account gets a second, mostly independent trade a day
that is closed before the US100 trade opens.

## Search gate
- G1 new: `grep -i "dax\|ger40\|uk100\|jp225\|nikkei" docs/CANDIDATES.md docs/NOTES_JX.md` -> no CFD test (only the
  non-prop batch scripts touched these names).
- G2 access: the same CFD firms/accounts Jx already plans; GER40, UK100 and JP225 are standard symbols at these firms
  (to be confirmed per firm in the compliance read before any bot change).
- G3/G5 payer: the prop-firm structure (fees of failing traders, losses capped at the fee), as for the US100 bot.
  The open-drive effect itself is a market regularity; it is tested, not assumed.
- G4 arithmetic: if the per-trade edge were half of US100's (~0.1R), a second trade at the same risk adds roughly a
  third to half of the account's $/yr ($10K+ per account at the larger firms).
- G6 data: Dukascopy 1-minute BID/ASK candles, DEUIDXEUR, GBRIDXGBP, JPNIDXJPY, 2016-2026 (probe 2026-12-21: GBR
  2024-02-12 1,236 minutes, price 7,745.7 = raw/1000; JPN 1,285 minutes, 38,636.5 = raw/1000). Raw data is not committed;
  only a derived per-trade table.
- G7 executable replay: decision table below.
- G8 rules: the firms' rule entries already exist for US100; per-symbol items (availability, news rules for ECB/BoE/BoJ,
  per-symbol leverage) are read before any bot change (Stage 4).

## Rule (fixed now, same as the US100 bot; nothing is tuned)
| | DAX (DEUIDXEUR) | FTSE (GBRIDXGBP) | Nikkei (JPNIDXJPY) |
|---|---|---|---|
| Cash open (local) | 09:00 Europe/Berlin | 08:00 Europe/London | 09:00 Asia/Tokyo |
| Decision | close of the open+5 min bar (09:05 bar) | 08:05 bar close | 09:05 bar close |
| Flat (local) | close of the 14:24 bar | close of the 13:24 bar | close of the 14:54 bar |

Direction = sign(decision-bar close - open-bar open). S = 0.125 x median of the previous 20 sessions' open-to-flat range
(earlier days only). Stop S, target 8S, otherwise flat at the flat bar close; a bar touching both counts as the stop.
Flat times are chosen so the trade is always closed before the US100 entry (09:36 New York), including the weeks when
US and European clocks change on different dates. Days without a bar at the open minute are skipped.

**Decision times:** direction and S at the decision bar close (all inputs earlier); size at entry from S and the account
risk; exits from later bars only. No selection by outcome.

**Costs:** per trade, round-trip cost in points = max(0.000075 x price [the US100 model fraction], the larger Dukascopy
spread of the entry and exit minute). Kill and selection decisions use cost x2.

## Stage 1 (Actions, cheap; KILL-ONLY)
Per index, 2016-2023 trades: mean R = (points - cost)/S. **KILL the index if mean R at cost x2 < +0.03 or its t-stat
< 1.0.** 2024-26 is printed but not used. Output: `docs/jx_runs/cfdopen2_stage1.txt`, derived trades
`data/public/cfdopen2_trades.csv` (index, day, entry/exit UTC, direction, price, S, points, adverse/favourable
excursion, cost).

## Stage 2 (local firm simulator; only surviving indices)
Six CFD accounts at current settings (as CFDREGIME, FunderPro with its funded 20% margin cap = leverage 6). Variants:
BASE (US100 only), +each surviving index, +all survivors. Index trades are sized like the US100 trade (same risk
fraction of the account, stop S, leverage cap on notional) and enter the firm simulator as separate trades of the same
firm day (daily-loss and open-loss checks see both). Engine: CFDLEVER `evaluate` on bars, cost x2.
**Decision per account (as CFDEXIT2):** choose by the best mean of the 3 worst calendar years 2016-23; PASS only if the
choice is not BASE and 2024-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x BASE, cash <= 1.25x BASE.

## Stage 3 (ticks) and Stage 4 (rules), before any bot change
- Stage 3: the passing index's 2024-26 trades replayed on Dukascopy ticks with the bot's quote rule; PASS if mean R per
  trade on ticks >= 0.8x the bar model and > 0. Reported $/yr = Stage 2 with US100 on its real-fill replay plus the
  index trades at cost x1.
- Stage 4: per firm, read that the symbol is offered, its leverage, and its news rules (ECB 14:15 CET falls inside the
  DAX window; BoE 12:00 UK inside FTSE; BoJ during the Tokyo session). A firm whose news rule would hit these trades
  either skips those days (re-priced) or is left out.

**Runs:** Stage 1 by `.github/workflows/cfdopen2.yml` (`uv run python -u -m scripts.cfdopen2_20261221 stage1`);
Stage 2 `uv run python -u -m scripts.cfdopen2_20261221 stage2` -> `docs/jx_runs/cfdopen2_stage2.txt`.

## Addendum (2026-12-21, mechanical, before any Stage 1 result)
The first fetch run hit Dukascopy rate limits (HTTP 429) and every slice ran into the 270-minute limit before writing its
table. Fixes, no rule change: each fetch job now stops requesting new days at 245 minutes and writes what it has (days
already fetched are cached and resumed by the next run); Stage 1 prints, per index, the share of Monday-Friday dates with
data for each year 2016-23 and gives **no verdict** for an index with any year under 90% coverage ("INCOMPLETE DATA, fetch
again"). The kill rule, costs and Stage 2 are unchanged.

## Result (22 Dec, run 50914349002)
Coverage 97-100% per year for all three. All KILLED (see `docs/jx_runs/cfdopen2_stage1.txt`). Stage 2 not run.
