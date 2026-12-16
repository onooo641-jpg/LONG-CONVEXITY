# Z on BlackArrow (NTSL): port spec

For Rev One Flex 50K, whose only platform is BlackArrow (Nelogica). Code: `strategies/ntsl/z_ltf_sweep.ntsl`.
Gate: `docs/PREREG_ZPORT_NTSL_20261216.md`. Status: **draft, not compiled** (NTSL compiles only inside BlackArrow/Profit).

## What is proven here
| Check | Result | Command |
|---|---|---|
| Z rewritten candle by candle, only past data, NTSL-shaped | 3,514 / 3,514 days identical to `generate_orders` | `uv run python -m scripts.zport_reference` |
| Trades the port should make, 2024-01..2026-10, $1,300, cap 40 | matches the research book's "1 minute late" variant on 538 of 542 trades | `uv run python -m scripts.zport_ntsl_expected` |
| Rev One re-priced on the port's own trades | see `docs/jx_runs/zport_ntsl_revone.txt` | `uv run python -m scripts.zport_ntsl_revone` |

## Design
- **Rebuild the day every run.** NTSL re-runs code on past candles and several times on the last two candles (manual,
  "Execution Flow"). So nothing is carried between runs except a belt-and-braces "traded today" date. Each run walks back
  through today's candles and recomputes the pool, swings, gaps, sweeps and the order from scratch. The first order the
  day produces is the day's only trade.
- **Time.** `TimeExchange` (Chicago) + 60 minutes = New York, year-round. The candle's opening minute is stored in a
  series so past candles' times can be read back.
- **Pool.** 15-minute clock buckets built from today's 1-minute candles; pool = high/low of the 4 previous non-empty
  buckets (the strategy's `rolling(4).shift(1)` over resampled 15-minute candles).
- **Entry (LateMode=1, default).** The order starts one candle after the CHoCH close, as the research book's "1 minute
  late" variant. It is first sent at the close of the candle after the CHoCH, and skipped when that candle closed
  beyond the entry (stands in for the book's "next candle opens beyond the entry" skip, which NTSL cannot see before
  sending). Re-sent every candle (NTSL cancels an order not re-sent after one candle) until it trades one tick through
  the entry or 15:30 ET (last send at the 15:28 close).
  - Why not on time: the on-time book takes the first-minute fills (+$4,946 in 2024-26), but NTSL cannot check the next
    candle's open before sending, so it would also take the trades the book skips (they lost about $30.5K over 2016-23
    in the NinjaTrader check). LateMode=0 exists for comparison only.
- **Prices and size.** Entry snapped to the tick (buy down, sell up); stop and target each a whole number of ticks
  from it (as the live bot). Size = floor($1,300 / (stop points x $2)) micros, capped at 40.
- **Exits.** Stop (stop-limit, limit 5 points beyond) and 1R target, re-sent every candle while in position;
  `ClosePosition` at the 15:59 candle's close (flat at 16:00:00, as the other bots).
- **Automation setting.** "Send orders at the close of the candle", executing at candle close or position update.

## Must be checked in BlackArrow (only Jx can)
1. It compiles (array syntax `array[0..450]`, `while`, `downto`, `Ceiling`, `TimeToMinutes(TimeExchange)`).
2. A 1-minute chart gives at least a full day of history per run (about 1,400 candles back) and years of history for
   the backtest.
3. Two cover orders (stop + target) stay working together, and one cancels the other on fill (OCO).
4. Re-running on past candles does not send orders for old candles in live automation.
5. The automation's "maximum position" setting is at least 40 so it does not cut the size.
6. Speed: each run loops over up to ~400 session candles; check the backtest finishes on a year of 1-minute data.

## Replay gate (pass needs this)
Jx: BlackArrow, NQ (or MNQ) 1-minute chart, add the strategy with RiskUSD 1300, PointValue 2 (MNQ) or 20 (NQ; then
MaxQty 4), run the backtest over as much of 2024-01..2026-10 as BlackArrow allows, export the trade list (CSV/Excel).
We compare it with `docs/jx_runs/zport_ntsl_expected.csv` day by day: side, entry, stop, target first (98% bar), then
fill and exit candles (information).
