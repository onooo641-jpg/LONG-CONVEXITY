# PREREG PAYDELAY (2026-12-11): what it costs Z if Jx requests Lucid payouts late

**Question.** Lucid payouts are requested by hand. Every Lucid figure so far assumes the request goes in at the first
close where the account is eligible. What does it cost per year if Jx requests 1, 3, 7 or 14 days later? This decides
whether a "payout allowed now" phone alert is worth building into the bot.

**Model.** ZLEVERS cell R1300 (one LucidFlex 50K, Z $1,300, lock-first, DLL on open loss, C40), worse of on-time and
1-minute-late entries, $/yr after FX and CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
New mechanical option in `backtest/recycle.py`: `XFARules.payout_delay_days` (default 0 = unchanged). A payout is taken
only once the account has stayed eligible for that many calendar days. Eligibility is checked at each trade close, as now.
If eligibility lapses (a loss), the clock restarts. Applied to the funded (FUNDED) and live (LIVE) rule objects. The
evaluation is unaffected.

**Decisions and when inputs are known.** Same as ZLEVERS. The delayed request uses only the balance at the close where
it is made. Nothing is chosen by a later outcome. Delay 0 must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794,
cash $2,402); otherwise the run is void.

**Decision rule.** Build the payout alert if the HOLDOUT cost of a 3-day delay is ≥ $300/yr or of a 7-day delay is
≥ $500/yr. In every case, report the delay at which the cost first reaches 10% of the delay-0 figure. Re-run once;
the output must be identical.
