# LATEJOIN: should the bot still take the trade when the PC wakes up late? (31 Dec 2026)

**Why.** 1 missed evening in 10 costs 10 to 11% of the first year's money (`docs/jx_runs/missed_20261231.txt`). Today the bot skips the evening if it
sees the signal more than 3 minutes late (`InpLateMinutes = 3`). Jx is sometimes out or somebody else uses the PC, so a start at 10:45 or 11:10pm is a
real case. Not tested before: CFDKEEP2 looked at entries 1 to 3 minutes late by hand (noisy, on another firm's accounts), CFDMORE at a second trade.

**This is a rescue for evenings that would be lost, not a new strategy.** On-time evenings stay exactly as they are.

## Data and engine
The simulators' own days (`scripts.split_20261230`: 1-minute NQ futures, the bot's signal, stop S = 0.125 x median range, 8 stops target, flat after the
15:55 bar, measured spread and stop slippage). Results in stops, after costs. Periods 2010-15 (context, must not be negative), 2016-23, 2024-26.
Groups: clean mornings (challenge until the first payout) and all mornings (after it).

## Rules, everything known at the join
Join D minutes after 9:36, D = 4, 5, 10, 15, 20, 30, 45, 60, 90, 120, 180. Known then: the 9:30 and 9:35 bars (side, clean), the open of the 9:36 bar,
highs and lows of the finished minutes since.
- **J1:** if the on-time trade would still be open (neither its stop nor its target touched): enter now at the market, same side, same stop and target
  distances measured from the new price.
- **J2:** same condition: enter now with the on-time trade's stop and target prices, size by the new distance; skipped if that distance is under half a stop.
- **J3 (context only):** as J1 without the condition.
An evening without a join counts as 0.

## Pass criteria
For J1 (J2 is only used if it beats J1 in both periods and both groups at every D in the window):
the window is the longest D for which **every** D up to it keeps at least 40% of the on-time average per evening in 2016-23 and in 2024-26, for clean and for
all mornings. **PASS if the window is at least 10 minutes and 2010-15 isn't negative at any D inside it.** The window used by the bot is capped at 60 minutes.
Otherwise the bot keeps skipping. No account simulation is needed: a joined evening replaces a skipped one with the same money at risk.

## After a pass
Bot: new input for the join window, the check "stop not touched since 9:36" from the 1-minute bars, everything else (spread, news minutes, size, daily limit)
unchanged. START must then work at any time until the end of the window. Tick harness and Windows tests before it goes into the ZIP.
