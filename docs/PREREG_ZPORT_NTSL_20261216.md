# PREREG ZPORT-NTSL (2026-12-16): port Z to BlackArrow NTSL for Rev One

**Question.** Can Z (frozen default settings) run on Rev One's only platform, BlackArrow (Nelogica NTSL), and trade
the same trades as the research book? Rev One priced at $38,799/yr upper bound (PROPSEARCH10 Addendum G); it is
usable only if this port works.

**Already done (pre-port check).** `scripts/zport_reference.py`: Z rewritten in the shape NTSL allows (one pass, candle
by candle, only data up to that candle) reproduces `generate_orders` on 3,514 of 3,514 days, 0 extra, 0 missing
(`docs/jx_runs/zport_reference.txt`).

**Port.** `strategies/ntsl/z_ltf_sweep.ntsl`, a line-by-line translation of `zport_reference.z_day`, design and test
items in `docs/ZPORT_NTSL_SPEC.md`. It cannot be compiled here (no NTSL compiler outside Profit/BlackArrow).

## Decisions and when their inputs are known
| Decision | Input known at |
|---|---|
| Pool (4 previous non-empty 15-minute candles) | close of the last of those candles |
| Sweep, swing, structure break, gap, CHoCH | close of the candle concerned (swing: 2 candles later) |
| Order (side, entry, stop, target) | close of the CHoCH candle |
| Size = floor($1,300 / (stop ticks x tick value)), cap 40 micros | close of the CHoCH candle |
| Premise skip (first candle opens beyond the entry) | close of the first candle after the CHoCH; first send then |
| One trade per day | candle history: entry traded one tick through since the order started |
| Entry cancel | last send at the 15:28 candle's close (order lives through the 15:29 candle) |
| Exit | stop / target re-sent every candle; ClosePosition at the 15:59 candle's close |

## Expected trades (written before any BlackArrow run)
`uv run python -m scripts.zport_ntsl_expected` (window 2024-01..2026-10, Rev One cap 40 micros, $1,300) writes
`docs/jx_runs/zport_ntsl_expected.csv`: the book's trades with the three designed differences marked
(firstbar, 1530, timeexit).

## Replay gate (Jx runs the port in BlackArrow's backtest on NQ or MNQ 1-minute, exports the trade list)
- **Signal parity PASS:** on days inside the exported window, the port's entries match the expected file on side,
  entry, stop and target on at least 98% of expected trades, and every other difference is one of: firstbar, 1530,
  timeexit, a BlackArrow data difference shown by different candle highs/lows on that day.
- **Fill parity (information):** fill and exit candles; BlackArrow's own backtest fill model may differ (touch vs one
  tick through); reported, not gating, because live fills are what count.
- **FAIL:** an unexplained extra or missing trade on more than 2% of expected trades, or any second trade on one day.
- Kill-only before the replay: if BlackArrow cannot compile the code, cannot read 1-minute history back over a full day
  (about 1,400 candles), or cannot keep two cover orders (stop + target) working together, the port is shelved and Rev
  One stays out.

No pass is declared from this file or the expected-trade file. Pass needs the BlackArrow export.

## Result before the BlackArrow run (2026-12-16)
- Expected trades written (`docs/jx_runs/zport_ntsl_expected.csv`): 541 port trades 2024-01..2026-10; 538 identical
  to the late book; 1 book trade skipped and 3 extra trades from the close-for-open stand-in (net -$2,548).
- Rev One on the port's trades (`uv run python -m scripts.zport_ntsl_revone`): $1,300, 2024-26 $39,220/yr, cash
  $13,748, ROI 285% (upper bound, close-only breach). Unchanged verdict: survives, not a pass.
- Waiting for the BlackArrow export; no pass declared.

## Shelved (2026-12-16)
Rev One closed in August 2026 (founder's X post 21 Aug 2026, Finance Magnates 21/08/2026; rendered
`data/public/prop7_render_revnews31.json.gz`). No other priced firm uses BlackArrow, so the port is shelved; the code
and expected-trade file stay in the repo. No BlackArrow run is needed.
