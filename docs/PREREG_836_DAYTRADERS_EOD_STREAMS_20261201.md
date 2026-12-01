# PREREG #836 (2026-12-01): #829's five streams on DayTraders EOD 50K (up to 20 accounts)

**Why.**
- #823 tested only DayTraders **Static** accounts, whose rules don't pay random trades.
- DayTraders also sells an **EOD 50K** plan, modelled from its help centre (`DT_EOD50`, radar addendum 12: target $3,000,
  $2,000 drawdown, 50% evaluation consistency, 30% payout consistency over 8 days, payout cap $2,000).
- DayTraders allows bots and up to 20 accounts, and bans only trading for others. If its rules pay #829's streams, there is a
  lot of capacity beyond Lucid's cap.

**Streams.** #829's five (NQ ASIA 30m, NQ LONDON 30m, NQ NY 15m, ES NY 15m, ES LONDON 30m) at 1.25R, unchanged, anti-hedged.

**Products.**
- DayTraders EOD 50K at $99 and $199 (the price is unknown; sensitivity bracket, +$5 activation).
- Whether its drawdown counts open P&L is unclear from its pages. The judged reading is the stricter real-time one
  (`realtime_mll=True`); the EOD-only reading is reported.

**PASS (#836), at $199 and real-time** (the conservative corner), 2021-01..2026-10 — all of:
1. net ≥ $8,000/yr;
2. HOLDOUT > 0;
3. cash ≤ $10,000;
4. VALIDATE coin-flip portfolio median > 0.

If only the $99 or EOD-only corners pass, the result is "conditional" and Jx checks the price, or support confirms the
drawdown rule.

```
uv run python -m scripts.dt_eod_836_20261201 | tee docs/jx_runs/dt_eod_836_20261201.txt
```
