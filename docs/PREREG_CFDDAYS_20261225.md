# CFDDAYS: cut waiting days out of the payout chain (25 Dec 2026)

**Question (Jx):** a shorter payout time and more profit on one $10K account, without less profit or more own cash. Baseline = the plan in use (CFDCLEAN2: clean mornings, smallest trade on a messy first morning).

## Part A: two waiting days that are not needed
- **A1, ask on a messy payout day.** In the simulator a request only follows a trade. When the payout date falls on a messy morning (no trade), the plan therefore waits for the next clean one. FundingPips' page: "The Rewards page shows the next request date and the profit available"; nothing asks for a trade that day. New: on a due day without a trade the request is made that day if at least 1% ($100) is there.
- **A2, start the clock on the day the account opens.** Article 34501697434385: "every 14 calendar days after the first executed trade on Master". Article 36294148497: once onboarding is complete the trader clicks Set Reward Cycle and can trade. New: one 0.01-lot trade on that day (working day 4 at the slow end, 2 at the quick end), closed after a few minutes, cost $1; the due day is that day + 14. The bot's normal trades still start the next morning.
- A1 + A2 together.
Known at the decision: calendar day, closed balance, cleanness at 09:36. No outcome is used.
**Test:** FundingPips $10K, seeds 851-862, both markets, 57 / full / bad, slow and quick. PASS: typical days lower in both markets at slow and quick; slow case (1 in 10) not higher; profit a year, first year (-1% tolerance), typical and bad-case own cash (+2%), red (+1 point) not worse; full and bad profit not below -1%. A1 is also right for the other firms (their filter has the same gap): the same test at $10K, seeds 851-854, A1 only (A2 where the firm's clock is the first trade: their pages are not all clear, so A2 is not used there).

## Part B: the opening trade in other sessions (raw screen, NQ 1-minute bars)
Direction = sign of the first six minutes after 20:00 (Tokyo stocks), 02:00 (Frankfurt futures), 03:00 (London), 08:30 (US data) New York; entry next open; stop 0.125 x the median range of that session (start to its end) over 20 days; target 8 stops; flat 01:55, 09:25, 09:25, 09:25; clean at least 0.5 and all. Cost 2 points. **Pass on 2016-23: average at least +0.25 stops, t at least 2.0, both halves and 2010-15 positive.** 8 cells. A passing cell goes to an account test under a new amendment. 2024-26 not printed.
