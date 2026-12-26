# PREREG CFDNIGHT (2026-12-26): is there any second, independent US100 trade, at any hour of the day?

**Why.** Every size/target/account change now trades one goal against another (CFDBEST gives the limit). Only more edge per day improves profit, days and
own cash together. Second trades tested so far were copies of the opening drive (CFDCLEAN2, CFDDAYS, CFDOPEN2, CFDNOISE, CFDEXIT2). Never tested: time-of-day
drift, reversal and continuation signals over the whole 23-hour session (e.g. the published overnight drift around the European open).

**Desk check done first.** FundingPips 1 Step Lite: official page edited 17 Dec 2026 says "no longer offered". With no edge at all, 1-Step Flex $10K pays back
about (12/24) x $1,200 x 80% = $480 per $77 fee; 1 Step Lite 25K (2/8) x $500 x 80% = $100 per $116; 2 Step Lite 25K (2/8)(2/5) x $400 = $40 per $76. Lite is out.

**Data.** NQ 1-minute bars 2010-06..2026-10 (own files), session 18:00-16:55 New York. Cost 1.5 bp of price per round trip (about 3.8 points today), all hours.

**Grid.** Entry at :06 and :36 past each half hour, 18:06..15:06 (inputs: bars closed before the entry minute; fill = open of the entry minute). Exit after 60, 120, 240 minutes,
at 09:25, or at 15:55 (never past 15:55; the 09:25 exit only for entries before 08:30). Stop 0.125, 0.25 or 0.5 x median range of the previous 20 sessions, stop filled at the stop or
the bar's open if worse; no target. Direction: always long; sign of the previous day session (09:30-16:00); sign of its last hour; sign of the move since 18:00; since 09:30 (entries
from 10:06, and 09:36 as the control = the bot's own trade); last 30 minutes; last 120 minutes; long only after a down day; long only after an up day. Each followed and faded.

**Stage 1, choose on 2010-06..2019-12 only.** Result per trade in stops (R), net. Candidate: t >= 3.0 and the median t of its neighbours (entry +-30 minutes, other exits, other stops, same
signal) >= 1.5. Keep the best one per signal x 3-hour block, at most 10. The control's family (since 09:30, entry 09:36) is shown but is not a candidate.
**Stage 2, 2020-2023, untouched:** mean R > 0 with t >= 1.65. **Stage 3, 2024-01..2026-10:** mean R > 0, and pooled 2020-26 t >= 2.5, correlation with the bot's trade < 0.3.
None left = FAIL, closed. A survivor goes to an account test at the eleven $10K accounts (shared daily loss limit) under the usual never-worse rule, on day-by-day replay.

**Decision times.** Enter, direction, stop, size: only bars closed before the entry minute. Exit: stop or clock. No day is dropped after the fact (sessions without a bar at entry are skipped, known then).

Command: `uv run python -u -m scripts.cfdnight_20261226` -> `docs/jx_runs/cfdnight_20261226.txt`

## Result (26 Dec 2026): FAIL at stage 1
0 of 9,192 settings reach t 3.0 on 2010-19 net of 1.5 bp, so nothing went to 2020-26 as a candidate. The control (the bot's own idea without target) is positive in all three periods. The stored NQ file has gaps in 2010-13 (1,834 sessions used before 2020). Closed.
