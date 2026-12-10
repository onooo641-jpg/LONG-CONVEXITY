# ROLLSTART2026: Lucid W vs Z on 2026 starts (information, 2026-12-10)

**Question (Jx):** "What about 2026?" How do W and Z compare for accounts started in 2026?

**Rule.**
- Same model and code as ROLLSTART2 (`rollstart2_20261209`, ff mode), with only the Lucid W $1,300 and Lucid Z $1,300
  cells, 1 account.
- Starts: the 1st of each month from 2026-01 to 2026-07 (7 starts). Each runs to the end of data, 2026-10-29. Later
  starts are too short to mean anything.
- CrossTrade $49/mo is included. Each start takes the worse of on-time and 1-minute-late.
- Per start: hole, months to the first payout, and net to 2026-10-29.
- This is information only. The horizons are short (3–10 months), so a start with no payout yet is reported as such,
  not as a failure.

**Output.** `scripts/rollstart2026_20261210.py`, written to `docs/jx_runs/rollstart2026_20261210.txt`. Run twice
and check the two outputs are identical.
