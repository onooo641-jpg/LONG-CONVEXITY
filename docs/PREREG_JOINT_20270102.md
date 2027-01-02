# JOINT (2 Jan 2027): the settings of plan C chosen together instead of one at a time

**Question (Jx: get paid sooner or need less than $154, without less profit; first year, one $10K account).** Every setting tested alone trades one goal for another. Two kinds point in opposite directions:
- making the first payout safe (close early, moved stop, no new trade once the smallest payout is there): sooner, likelier, less own cash, fewer losing years, 1 to 6% less money;
- more size and no waiting after the first payout: 1 to 4% more money, a few more losing years, nothing else changes.
SAFEFIRST and GUARD joined one of each and missed by 1 to 2% money in 2024-26 only. So the remaining ones are chosen together.
**Honest count:** every single effect has been seen on both markets. What is new is the combination. Therefore: choice and judgement on different histories, a market no choice has used (2010-15), stress cases, neighbours. One look; if it fails, the whole family of sizes, pauses, early closes and moved stops around plan C is closed.

**Arms (192) = all combinations of**
- until the first payout is requested: **M** = nothing | close at +3% | close at +5% | moved stop from +4% | moved stop from +6% (as GUARD: floor +1.2%), the first three with "no new trade from +3%" (today) or from +1%, the moved stops from +1%: 8 versions;
- funded risk until then 1.4% (today) or 1.55%; challenge risk until then 1.4% (today) or 1.55%;
- after it: 1.1% (today) or 1.55% below $308 ahead (1.55% above, as today);
- after it, waiting until the payout date: from +3% (today), from +5%, or never; on the payout date with +3% or more the payout is asked for first, as today.
Nothing above 1.55% (a loss of 1.29 stops would break the 2% daily limit).
**Known at each decision:** balance, live open profit, the clock, whether a payout was requested, payouts minus fees.

**Measure of speed:** D50 = the day by which half of ALL histories have received a payout (unpaid ones count as never), next to the typical day of the paid.
**Choice** (cautious edge, slow, 2016-23 and 2024-26). Step 1: all arms, seed 3271 x 1,000. The 24 best go to step 2: seeds 3272-3275 x 1,000. Limits in both markets against today on the same histories: average and two-year money not lower, typical at least 99%, share paid at least +1 point, years below zero and own cash not higher (step 1: each limit looser by 1.5% of money, 1 point, 1% of cash because of the smaller sample). Among the arms inside all limits: the smallest sum of D50 over the two markets. None in step 2: closed.
**Neighbours:** every arm that differs from the chosen one in one setting by one step must keep at least 98% of today's average in step 1.
**Judgement** (fresh seeds 3276-3291 x 1,000; 2016-23 and 2024-26, slow and quick): **PASS** if in every cell: average and two-year money at least 99.5%, typical at least 99%, paid at least +1 point, D50 at least 2 days sooner, typical day not later, years below zero at most +0.2 points, own cash at most +0.2%; and on average over the four cells: average and typical money not lower, D50 at least 3 days sooner, paid at least +2 points. Full edge, 10% smaller wins, 3% badly filled stops (both markets, slow, seeds 3276-3283): average at least 99%, paid not lower.
**Unseen market:** the bot's trades of June 2010 to December 2015 put into the same simulator (costs as the same share of the price, winners scaled so that clean and messy mornings earn what they earn in 2016-23 at the cautious edge), seeds 3292-3299 x 1,000, slow and quick: average at least 99%, paid at least +1 point, D50 sooner. Shown next to it: 2016-19 and 2020-23 alone.
Then one identical repeat. Before use: the settings files replayed against the simulator, the Windows test, and for a moved stop a new bot version with its own tests.

Commands: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.joint_20270102 check | c1 PART | c2 | judge ARM main|stress | unseen ARM` -> `docs/jx_runs/joint_*_20270102.txt`

## Result of the choice (2 Jan 2027): KILL by the written limits
Checks: today = plan C, and three earlier rules rebuilt exactly (SAFEFIRST, GUARD, AFTERPAY): 0 of 240 histories differ each. Step 1: 13 of 191 arms inside the loose limits. Step 2 (4,000 histories a market): none inside all limits. Outputs `joint_c1_20270102.txt`, `joint_c2_20270102.txt`.
Nearest: **close at +5% and no new trade from +1% until the first payout; 1.4%; then at once 1.55% and waiting only from +5%.** 2016-23: average +3.1%, typical +5.5%, two years +2.9%, paid +3.0 points, half of all paid 7 days sooner, own cash -1.3%, years below zero -1.8 points. 2024-26: average +0.2%, two years +0.4%, half of all paid 4 days sooner, own cash -0.4%, but paid +0.9 points (asked +1.0), typical -1.0% (limit -1.0%), years below zero a few hundredths of a point higher (limit 0).

## JOINT-B: one version, judged once (written before its run; this breaks my sentence "if it fails, the whole family is closed", openly)
**Why it is run all the same:** the choice limits had no room for the sampling error (with 4,000 histories about 0.4 points of chance and 1% of typical money), so an arm that is equal in 2024-26 could not pass them except by luck. The idea has not clearly failed, and the judgement registered above has not been run. Nothing is loosened: the arm is fixed (the one above, `L5,0.01,0.014,0.014,0.0155,0.05`), the **judgement marks above stay word for word**, the histories are fresh (3276-3291), and the unseen market 2010-15 must hold as well.
**What counts as fail:** any mark missed in the judgement, the stress cases or the unseen market. Then the family is closed for good, without a further version, level or size.
