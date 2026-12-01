# PREREG 2026-12-01: does the live prop engine, run minute by minute, place the backtest's trades?

**Why.** #529 failed today once its real program was replayed day by day: the backtest used information a live program does not
have (`docs/PREREG_529_EXECUTOR_20261201.md`). The prop figures (Topstep 50K Consistency $39,949) come from
`ideas_orders_NQ.parquet`, the strategy run in batch over whole days. Live, `bridge/live.py` runs the same strategy every minute
on the bars so far, with `LIVE_CONFIG` (`min_session_bars=0`). Single-day tests show they agree on one known day. Nothing has
compared them across many days.

**Method.**
- **Days:** 150 trading days drawn at random from 2016-01-04..2026-10-27 (seed 1), from the days in `nq_1m.parquet`.
- **Per day:** `LiveEngine` with `DryRunBroker` on that day's 1-minute bars, ticked every minute from 09:30 to 15:30 ET (the
  entry deadline). Its `placed` journal rows are recorded.
- **Compared with** the `ideas_orders_NQ.parquet` rows of that trading date, on valid_from, direction, entry, stop and target.

**Classes:**
- **identical:** the same orders, prices equal to within 1e-6;
- **price-only:** the same minute and side, different price;
- **logic:** an order in one and not the other.

**Pass:** at least 98% of days identical **and** no "logic" day left unexplained. A day where the engine refuses on purpose
(e.g. a stale-feed gap in the historical bars) counts as explained if the journal says why. Any unexplained "logic" day is a bug
to find and fix (mechanical), then re-run on the same days.

```
uv run python -m scripts.prop_replay_20261201 | tee docs/jx_runs/prop_replay_20261201.txt
```
