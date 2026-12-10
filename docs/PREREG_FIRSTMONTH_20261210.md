# FIRSTMONTH: does an account's first month predict the rest? (information, 2026-12-10)

**Question (Jx):** "Can I predict based on the first month?" Should Jx keep going or stop after a bad or a good first month?

**Data and cells.** The ROLLSTART2 Lucid model, unchanged: Lucid Z $1,300 and Lucid W $1,300, one account, 58 fresh
starts on the 1st of each month 2021-01..2025-10, run to 2026-10. Fees, resets and CrossTrade $49/mo are included.
On-time fills are primary; 1-minute-late fills are reported as a check.

**Rule (decision timing).**
- **Month-1 result:** the account's cash at day 30 (fees, resets and any payout). It is known at the end of month 1.
- **What comes after:** cash change from day 30 to day 395 (the next 12 months) and from day 30 to 2026-10 (to the end).
  Both start after the decision point, so they use no information that would not have been known at the time.
- Statistics:
  - Spearman rank correlation of the month-1 result with each later value.
  - A three-way split of the later 12 months: month 1 with a payout; month 1 with no payout and no reset; month 1 with
    at least one reset. For each group the report gives n, mean, median and the share above zero.
  - A "stop rule": stop if month 1 is worse than −$200. Compare the average later 12 months of starts that would have
    stopped with those that would have continued.
- **Verdict (pre-set):**
  - Month 1 counts as **useful** only if three things hold:
    - |Spearman| ≥ 0.30 for the next 12 months, with on-time and late fills agreeing in sign.
    - The stopped group's later mean is below $0 while the continued group's later mean is above $0.
    - The stopped group has at least 10 starts.
  - Otherwise the answer is "month 1 does not tell you enough; follow the cash plan".
  - Caveat: consecutive starts overlap in time, so the 58 starts are not independent. No p-value is claimed.

**Output.** `scripts/firstmonth_20261210.py`, written to `docs/jx_runs/firstmonth_20261210.txt`. Run twice and check
the two outputs are identical.

## Result (`docs/jx_runs/firstmonth_20261210.txt`, re-run identical)

**Verdict: not useful. Month 1 does not tell you enough; follow the cash plan.**

| | Z | W |
|---|---|---|
| Month-1 cash: median / worst / best | −$289 / −$529 / +$1,671 | −$209 / −$529 / +$1,253 |
| Spearman, month 1 vs next 12 months: on-time / late | −0.08 / +0.01 | −0.28 / −0.08 |
| Stop if month 1 < −$200: later mean, stopped / continued | $4,946 (n=44) / $3,882 (n=14) | $6,940 (n=35) / $5,319 (n=23) |

- Both strategies fail the ≥ 0.30 correlation test.
- Stopping after a bad first month would have cut the starts that did better afterwards.
- Z starts with a payout in month 1 (n=7) were all positive over the next 12 months. That is too few to rely on, and it
  was not a pre-set criterion.
