# CFDTRIM (26 Dec 2026): slightly smaller trades at the $10K accounts

**Why:** the sizes were tuned while the simulator ignored a trade's own cost in the loss limits. Example Audacity: four losses of 1.5% were exactly its 6% limit; with about 5% cost on top the fourth now closes the account. A little less size can buy one more try. Never tested on the corrected engine; larger sizes are not looked at.
**Grid (all eleven, corrected engine, 57% edge):** challenge sizes x 1 / 0.94 / 0.88, funded sizes x 1 / 0.94 / 0.88 (0.94 = the cost share taken off, 0.88 = room for a bad fill): 8 arms per account. Known in advance: fixed numbers.
**Two cases:** normal, and bad stops (one losing trade in five fills 20% of a stop worse).
**Stage 1 (2016-23, slow, seeds 341-342):** `cfdfair.worse()` empty and profit not lower in the normal case; score = average of the two profit gains; at least +2%. Best arm per account goes on. None = that account stays.
**Stage 2 (seeds 343-346, both markets, slow and quick):** PASS if in all four cells `worse()` is empty and profit is not lower, with the full and bad edge profit not lower (-1% allowed), and either normal profit +3% on average or bad-stops profit +5% on average. Passes are repeated.

## Result (26 Dec 2026): FAIL at stage 1, all eleven
No arm is "not worse" with a gain of 2%. Closest: Audacity funded x0.94 (+0.9%, bad stops +17.6%, first payout 5 days later, more losing first years). Sizes stay. Output: `docs/jx_runs/cfdtrim_stage1_20261226.txt`.
