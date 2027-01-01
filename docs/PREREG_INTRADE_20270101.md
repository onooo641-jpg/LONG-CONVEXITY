# INTRADE (1 Jan 2027): what the bot does while the trade is open, for the first year

**Question (Jx):** more money, sooner, with less own cash, in the first year of plan C and of the ten other $10K accounts, nothing worse.
**What was not tested** (grep of all registrations): a stop whose distance changes with time (only "out after x minutes", break-even and trailing by profit were tried); a stop at the morning's own levels (only fixed shares of the 20-day range, and the whole first candle in CFDPAPER); closing because the OTHER indices turned (they were only used at the entry). Reason for the idea: trade 4 of the trial was stopped by 0.15 points 23 minutes after the entry.
**Cost of being wrong:** none, bars already here.

**Arms.** Entry 09:36, side, clean score, all risks in % and the target price (1.0 x M) as today; M = median of the 20 earlier ranges; today's stop 0.125 M.
- **T, stop changes with time:** start -> later distance from the entry, at minute: T1 .125 -> .09 after 10; T2 .125 -> .09 after 30; T3 .125 -> .06 after 30; T4 .125 -> .06 after 60; T5 .16 -> .125 after 10; T6 .16 -> .09 after 10. Size from the first stop. Price already beyond the new stop: out at that minute's open.
- **C, stop at the morning's own level,** 0.01 M beyond it, held between .08 M and .20 M: C1 the far end of the first six minutes; C2 the 09:30 open; C3 the middle of the first six minutes' range. Size from that stop.
- **X, other indices:** close at the next minute's open if at the check every available one of S&P, Dow and Russell is on the wrong side of its own 09:30 open: X1 check at 10:00 only; X2 every half hour 10:00 to 12:00; X3 every half hour 10:00 to 15:30. **Xn (control, cannot go on):** X3 with the Nasdaq's own open.
- **Where:** everywhere, only in challenges until the first payout has been asked for, or everywhere else. 39 arms.
Known at each decision: closed 1-minute bars up to the minute before, the 20 earlier ranges, the phase.

**Trades and engine.** As FINESTOP: NQ 1-minute bars, stop before target inside a bar, measured slip, 1 point worse plus 0.0075%, winners times the one factor per period that gives today's trade the 57% edge. $154 at plan C, two tries elsewhere. COSTLIM=1. No arm raises risk.
**Stage 1, kill only.** 2016-23, slow payouts. Plan C 2,000 histories (seeds 3053-3056, 500 each), the others 800 (seeds 3053-3054, 400 each). An arm goes on if the first-year average is at least 3% higher, share paid within a year not lower, middle day of the first payout not later, own cash not higher, and at least one other arm of its family at the same place is not below today's money. At most the best two per account go on.
**Stage 2.** Seeds 3061-3068 (others 3061-3064), 500 each, 2016-23 and 2024-26, slow and quick. PASS if in all four cells money, share paid and day are not worse and own cash at most 1% higher, the four cells gain on average at least 3% of money, and with full edge and with winners 10% smaller the money is not lower.
**Before use:** replay on random draws, bot version, settings, rule check. No PASS is told to Jx before that.
**If nothing passes:** closed; no other times, distances or levels.
