# REENTRY (2 Jan 2027): enter the same trade again after a stop, when the price comes back

**Question (Jx: get paid sooner or need less, without less profit).** More good trades per week is the one thing that shortens the challenge. 77% of the clean-morning trades are stopped. When the price then comes back through the entry, is the same trade worth taking once more?
**New?** Grep of all registrations: entering again after a stop was never tested for this trade. Close ones: CFDNOISE (a later trade with another signal, also on stopped days: luck), FINESTOP (wider stop: worse), CFDNIGHT (a second trade at a fixed time), "one more trade after a win" (no).
**Rule, one version, nothing to choose.** Clean morning, today's trade (entry 09:36, stop S = 0.125 x M, target 8 S). If it is stopped, and a later 1-minute bar closes beyond the first entry price on the trade's side, no later than the 14:00 bar: enter again at the next open, same side, same S, target 8 S from the new entry, out at 15:55. Once a day.
**Known at the decision:** the stop has been hit; the close of the finished bar. Nothing later.
**Costs:** as today's trade in the full-edge table: entry 1 point worse, 0.0075% spread, measured stop slip, stop before target inside a bar.

**Stage 0 (kill only), per trade, NQ 2010-2023:** the second trade averages at least +0.20 stops after costs with t >= 2.0 on all of it, and is above zero in 2010-15 and in 2016-23. (Today's trade on clean mornings earns +0.28 in 2016-23. A second trade worth less than that cannot help: the 2% daily limit forces the first trade to be made smaller to make room for it.) 2024-26 is printed only if that holds, and must then be above zero too.
**Stage 1, accounts (only after stage 0):** registered before running, on plan C with the daily limit counted over both trades.
A failure is closed: no other hour, distance, side or stop for the second entry.

Command: `uv run python -W ignore -m scripts.reentry_20270102` -> `docs/jx_runs/reentry_20270102.txt`

## Result (2 Jan 2027): KILL at stage 0, closed
NQ 2010-2023 (`docs/jx_runs/reentry_20270102.txt`): 78% of the clean-morning trades are stopped and in 71% of these the price comes back through the entry before 14:00. The second trade then earns -0.067 stops on average (t -0.8, 819 trades; 2010-15 +0.067, 2016-23 -0.123), against +0.141 for the first one (2016-23 +0.233). 2024-26 was not looked at.
