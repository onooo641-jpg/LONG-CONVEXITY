# SAFEFIRST (2 Jan 2027): take the first payout early and safely, then trade at the larger size at once

**Question (Jx: get paid sooner or need less than $154, without less profit; plan C, first year).** Two ideas failed for opposite reasons:
- Closing the funded trade at +2 or +3% until the first payout (LOCKC and earlier): 82 to 94% instead of 73 to 89% of the accounts get paid, a few days sooner, fewer losing years, less own cash, but 3 to 6% less money in the first year.
- 1.55 or 1.65% a trade right after the first payout instead of 1.1% (AFTERPAY): 3 to 8% more money, but 1.2 to 1.8 points more losing years and up to 1.1% more own cash.
**New:** never tested together. The safety won by the first may pay for the money of the second.
**Honest count:** the seventh test that closes at a level and the fourth that changes the size after the first payout; both halves were seen on both markets. Only the histories are fresh. So few arms, strict marks, both markets, stress cases, one identical repeat.

**Rule (2% account of plan C).**
- Funded account until the first payout has been requested: risk r1; the trade is closed when closed balance + open profit (after costs) reaches +L; no new trade from min(L, 3%) on; the payout is asked for on the first possible day.
- After that: r2 a trade instead of 1.1% (from $308 ahead 1.55%, as today), pause at +3% as today.
- Everything else as today: challenge 1.4%, clean mornings until the first payout, two tries, $154, news waits, 3% of the hits elsewhere pay nothing.
**Known at each decision:** closed balance, live open profit, the clock, whether a payout was requested. Nothing later.
**Arms (8):** L 2 or 3% x r1 1.1 or 1.4% x r2 1.4 or 1.55%. 1.65% stays out (a loss of 1.21 stops would break the daily limit).
Shown next to them, not eligible: each half alone.

**Stage 1** (2016-23, slow, cautious edge, seeds 3243-3246 x 1,000): against today on the same histories: average first year and two-year money not lower, typical at least 99%, share paid at least +4 points, typical day at least 1 day sooner, years below zero at least 2 points fewer, own cash lower. The highest average goes on. None: closed.
**Stage 2** (fresh seeds 3247-3254 x 1,000; 2016-23 and 2024-26, slow and quick): **PASS** if in every cell: average first year and two-year money not lower, typical at least 99%, share paid at least +2 points, typical day not later, years below zero and own cash not higher; and over the four cells on average: typical not lower, typical day at least 1 day sooner. Full edge, 10% smaller wins and 3% badly filled stops (1.3 stops), both markets: average at least 98%, share paid not lower. Then one identical repeat.
The first payout itself becomes smaller (about 2 to 3% of the account x 80%); it is measured and told to Jx.
**If it passes:** same rule at the ten other accounts whose second try is plan C (a separate registration), replay through the settings files, Windows test. No change of the bot itself: its function that closes at a level also runs on the funded account.

Commands: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.safefirst_20270102 check | s1 | s2 L R1 R2 [main|stress]` -> `docs/jx_runs/safefirst_*_20270102.txt`
