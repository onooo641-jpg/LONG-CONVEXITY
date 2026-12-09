# ROLLSTART: Lucid start-up cash by start month (information, 2026-12-09)

**Question (Jx):** how much cash does one Lucid account need, over how long, and how much is that per month? Is the
$1,442 a 100% figure or a 50% figure?

**Cell.** Lucid W $1,300 on 1 account, with the same model as FIRMFIT and ONEACCT (`firmfit_20261208.price` path).
This is information only; no pass or fail changes.

**Rule.**
- **Starts:** one fresh account starting on the 1st of each month from 2021-01 to 2025-10 (58 starts). Each runs
  to the end of data, 2026-10. Starts are calendar dates and are not chosen by outcome.
- **Costs:** Lucid fees and resets come from the model. CrossTrade adds $49/mo from day 1; the earlier $1,442 left
  this out.
- **Per start:**
  - hole = the deepest point below zero;
  - months until the first payout;
  - months until the account is back at or above zero for good;
  - out-of-pocket per month = the hole divided by the months taken to reach it.
- **Worse of entry timing:** each start is run on-time and 1-minute-late; the larger hole and the later dates are
  used.
- **Report:** median, 75th percentile, 90th percentile and worst across starts. 5 accounts ≈ 5× the hole (same book).

**Output.** `scripts/rollstart_20261209.py`, written to `docs/jx_runs/rollstart_20261209.txt`. Run twice and check
the two outputs are identical.

## Result (`docs/jx_runs/rollstart_20261209.txt`, re-run identical)

Across the 58 monthly starts:

| | Median | 75% | 90% | Worst |
|---|---|---|---|---|
| Hole (max below zero) | $668 | $1,104 | $1,657 | $2,018 (start 2025-03) |
| First payout (months) | 3.1 | 5.6 | 7.9 | 11.8 |
| Back above zero for good (months) | 4.3 | 8.7 | 12.7 | 18.8 |
| Out-of-pocket per month until the bottom | $177 | $197 | $228 | $271 |

- Every start was paid, and none is still below zero at 2026-10.
- **Weakening.** Net to 2026-10 falls with later starts:
  - 2021 starts: about $33K over 5.8 years;
  - 2024 starts: about $12K over 2.8 years;
  - 2025 starts: about $3–4K over 1–1.7 years.

  Starts in 2025-03 to 2025-07 needed 8–12 months to the first payout. W at Lucid has been weaker since 2025.
- The earlier $1,442 left out CrossTrade. With CrossTrade the worst case is $2,018.
