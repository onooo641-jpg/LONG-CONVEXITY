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

## Result (`docs/jx_runs/rollstart2026_20261210.txt`, re-run identical)

- **2026-01 to 2026-06 starts:**
  - W: hole $126–732, first payout after 1.0–4.8 months, net $2.5K–5.9K by 2026-10-29;
  - Z: hole $108–1,008, first payout after 0.6–4.3 months, net **$8.2K–10.0K**.
- **2026-07 start:** W has no payout yet (−$595); Z +$280.
- **Mean net to 2026-10-29:** W **$3,208**, Z **$7,660**.
- **Reading:** 2026 has been good for both, and Z made about 2.4× W with a similar hole. This is the same pattern as
  2025 starts. Information only.

## Addendum A (2026-12-10): extend to 2026-12-01
- **Why.** Jx asked why the check stops at 29 Oct. The processed NQ 1-minute data already runs to 2026-12-01 23:59
  UTC. The 29 Oct cut is only the fixed end of the 2024–26 test window (`M.HI`), and it stays unchanged for every
  verdict.
- **Rule.**
  - Same script logic, with the window end moved to 2026-12-02 (exclusive), for this information check only.
  - Starts: the 1st of each month from 2026-01 to 2026-10 (10 starts).
  - Same costs, the same worse-of on-time and 1-minute-late, and the same metrics.
  - The script also prints the last day each account's series reaches, to show the data was used to the end.
- **Output.** `scripts/rollstart2026b_20261210.py`, written to `docs/jx_runs/rollstart2026b_20261210.txt`. Run
  twice and check the two outputs are identical.

### Addendum A result (`docs/jx_runs/rollstart2026b_20261210.txt`, re-run identical)
- The data was used to the end: the last trade exit is 2026-12-01 for both strategies.
- **Jan–Jun 2026 starts, net to 2026-12-01:**
  - W: $3.4K–6.8K;
  - Z: **$10.0K–11.8K**.
- **Jul–Oct 2026 starts, 2–5 months in:**
  - W: $0.3K–0.7K;
  - Z: $1.1K–2.0K.
  - Every start has been paid by now (the Jul start of W first paid at 4.6 months).
- **Mean over the 10 starts:** W **$3,054**, Z **$6,967**. November added about $0.9K–1.7K for every
  still-running account.

## Addendum B (2026-12-10): month-by-month cash for one account
- **Why.** Jx read the start table as monthly profit and asked where November is.
- **Rule.**
  - One Lucid account, W or Z at $1,300, started 2026-01-01 and run to 2026-12-01, with the same model as
    addendum A.
  - Net cash per calendar month, Jan–Nov 2026: payouts minus fees, resets and $49/mo CrossTrade.
  - Shown for both on-time and 1-minute-late entry.
  - Also: an account started 2026-11-01, with its November result.
- **Output.** `scripts/monthly2026_20261210.py`, written to `docs/jx_runs/monthly2026_20261210.txt`. Run twice and
  check the two outputs are identical.

### Addendum B result (`docs/jx_runs/monthly2026_20261210.txt`, re-run identical)
- **One account opened 2026-01-01, Z, on-time entry.** Net cash by month, Jan–Nov:

  | Month | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Z on-time | −$290 | +$1,670 | −$290 | −$370 | −$130 | +$3,050 | +$5,351 | +$1,517 | −$210 | −$290 | +$1,751 |

  - Total: $11,761. With late entry the total is $16,171.
  - W totals: $8,238 on-time, $5,458 late.
- **Pattern.** 5 of 11 months had payouts, and 6 were small losses of fees, resets and CrossTrade at $49–370. Most of
  the year's money came in Jun–Aug.
- **Account opened 2026-11-01.** In November, Z made +$1,670 and W −$130.

## Addendum C (2026-12-10): the same monthly chart for 2024 and 2025
- **Why.** Jx asked for the monthly chart for 2024, 2025 and 2026.
- **Rule.**
  - One Lucid account, W or Z at $1,300, on-time entry (the same choice as the addendum B chart), with the same model.
  - Accounts are opened 2024-01-01, 2025-01-01 and 2026-01-01. Each is followed through its own calendar year; 2026
    runs to 2026-11.
  - Per month: net cash (payouts minus fees, resets and $49 CrossTrade) and the running total.
  - "From your pocket" is new money needed that month: the amount by which the running total falls below its previous
    low, counted only while the running total is below 0.
  - Late-entry totals are printed too.
- **Output.** `scripts/monthly3y_20261210.py`, written to `docs/jx_runs/monthly3y_20261210.txt`. Run twice and check
  the two outputs are identical.

### Addendum C result (`docs/jx_runs/monthly3y_20261210.txt`, re-run identical)
One account opened on 1 Jan and followed through that calendar year, on-time entry.

| Year | Z made | Z from pocket | W made | W from pocket | Late entry: Z / W |
|---|---|---|---|---|---|
| 2024 | −$51 | $1,352 | $5,104 | $837 | $1,088 / $4,538 |
| 2025 | $3,744 | $258 | $1,328 | $0 | $2,924 / $483 |
| 2026 (to Nov) | $11,761 | $290 | $8,238 | $290 | $16,171 / $5,458 |

- In 2024, Z ran in the red until December: 10 of its 12 months lost money. W did better in 2024; Z did better in
  2025 and 2026.
- Each chart stops at year end. The 2024–26 per-year averages and the ROLLSTART start figures follow accounts that
  keep running across year ends, so they are not the sum of these three charts.
