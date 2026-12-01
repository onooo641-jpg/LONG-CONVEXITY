# PREREG #838 (2026-12-01): one trade a day per account, taking the first signal from two streams

**Why.**
- #830 (two streams per account, stop after the first loss) failed: the extra trades came after losses on the same day.
- #826 says the payout grows with trades per account, up to about one a day.
- **Rule:** each account trades at most **one** trade per trading day: the first of its two streams to signal. If that stream
  has no setup, the other stream's setup is taken.
- No day ever holds two trades, so the recycle model is exact (no merge needed).

**Design (fixed).**
- Accounts and stream pairs exactly as #830: A1 NQ ASIA + NQ LONDON; A2 NQ ASIA + ES NY; A3 NQ LONDON + NQ NY;
  A4 NQ NY + ES LONDON; A5 ES NY + ES LONDON.
- Anti-hedge across all streams first, as #829.
- Per account and trading date, the earliest entry is kept (decision-time: once a trade is placed, the account takes no other
  that day).
- LucidFlex 50K DLL ON, 40% rule. Touch fills, as registered for #829; through fills reported.

**PASS (#838) vs P5 (2021–26 $14,951/yr; holdout $14,875)** — all of:
1. net/yr ≥ 1.15 × P5;
2. HOLDOUT > P5's;
3. cash ≤ $10,000;
4. through-fill net/yr > P5's through-fill $13,001.

```
uv run python -m scripts.one_a_day_838_20261201 | tee docs/jx_runs/one_a_day_838_20261201.txt
```

## Result (2026-12-01; `docs/jx_runs/one_a_day_838_20261201.txt`): FAIL; P5 stays
| Fill | 2021–26 $/yr | Holdout $/yr | Cash on hand |
|---|---|---|---|
| touch | $15,276 | $15,573 | $4,406 |
| through | $14,228 | $15,320 | $4,406 |

(P5 for comparison: touch $14,951 / $14,875 / $2,885; through $13,001.)

- **Checks:** fails "≥ 1.15 × P5" ($15,276 against the $17,194 needed). It passes the other three.
- **Reading:** taking one trade a day from two streams is a little better than one stream per account (about +$1K/yr touch,
  +$1.2K through), but needs more cash. Not enough to switch. P5 stays the plan.
