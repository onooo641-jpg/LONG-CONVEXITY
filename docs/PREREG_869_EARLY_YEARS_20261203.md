# PREREG #869 (2026-12-03): the friend's strategy and today's two changes on 2010–2015, never used before

**Why.** Every prop figure so far starts 2016-01-01 (`own_portfolio_822._filled`), and the friend's own development
started in 2016. NQ minute data exists from 2010-06-07. **June 2010 – December 2015 (5.5 years) has never been used
to choose anything**: a genuinely unseen test, available now (Jx: "is there any way to get more data").

**Configurations** (NQ, one account each):
- **A:** original ($900, 1R);
- **B:** $1,300, 1R (#863);
- **C:** $1,300, 0.75R (#863 + #866).

**Firms:** Lucid (scaling plan, DLL on open loss, 40% evaluation consistency) and Topstep 50K Consistency.
Window EARLY = 2010-06-07 .. 2016-01-01. Also reported: coin-flip median (200 runs, seed 1) and worst dip.

**Questions and pass rules (pre-registered):**
1. Does the original make money on prop accounts in 2010–15? Reported, no threshold.
2. **The two changes hold** if, at both firms, EARLY $/yr is C ≥ B ≥ A and C > 0.
3. **Edge, not shape**, if C's real net > its coin-flip median at both firms.

**Data caveat:** the Asian session is thinly populated before ~2013. This strategy trades 09:30–15:30 ET, so it is
not affected.

**Command:** `uv run python -m scripts.early_869_20261203 | tee docs/jx_runs/early_869_20261203.txt`; re-run once,
identical.

## Addendum A (mechanical fix, before any prop figure was produced)
`portfolio_20261120.DAYS` (the daily calendar behind `M.series`) is fixed to 2016–2026, so the EARLY window came back
empty. The calendar is set to 2010-06-07..2016-01-01 for this script. No rule changes.

## Result (`docs/jx_runs/early_869_20261203.txt`): the strategy has no edge in 2010–2015, and the changes do not hold there
| 2010-06..2015-12, one account | Lucid $/yr | Topstep $/yr | real vs coin flip (Lucid / Topstep) |
|---|---|---|---|
| A original $900 1R | −$17 | −$386 | −$96 vs −$1,923 / −$2,199 vs −$3,229 |
| B $1,300 1R | +$235 | −$368 | +$1,308 vs −$658 / −$2,096 vs −$3,243 |
| C $1,300 0.75R | −$245 | −$715 | −$1,362 vs −$1,209 / −$4,028 vs −$3,581 |

- **Own money:** −$12.7K/yr at $900; win rate 52.1% (breakeven ≈ 53%).
- **Verdict:** the changes do not hold on 2010–15 (C < B < A fails), and C does not beat its coin flip.
- **Reading:** the edge belongs to the post-2021 market (consistent with the friend's own note that the current window
  is at the 99th percentile). The #863/#866 changes amplify an edge when it is present; they do not create one.
- The plan depends on the regime lasting. At prop firms the downside is capped at fees, but the forward log is the
  guard: if it turns, stop.
