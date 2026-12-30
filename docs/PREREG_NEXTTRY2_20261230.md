# NEXTTRY2 (30 Dec 2026): every pair of firms for the try after a failed one

**Why a second registration.** NEXTTRY allowed only FundingPips as the next firm. It passed at Blueberry Flex, WSFunded, BrightFunded and FTMO and was killed at stage 1 at the other six (mostly because FundingPips' challenge is slower than theirs). Those verdicts stand. Jx wants every firm to get the same effort, and the whole table of pairs costs one minute, so nothing is picked by hand: **all 11 x 10 ordered pairs are run.**

**Rule.** One $10K account at a time. The first account is today's plan at firm X. If it fails before any payout has been asked for, the next account is today's plan at firm Y, for good. After a payout at X nothing changes. (Arm B of NEXTTRY; no arm A here.)
**Known at the decision:** the account failed, no payout has been asked for.
**Hand-over:** Y's simulator receives all earlier events, so every rule that looks at the money so far (bigger trades or a stronger account once enough is ahead) counts the lost fees too. No reset discount on the first account at Y.
**Plan C (X = FundingPips)** is judged inside its $154: the tries go on at Y until the own money is used up, against plan C as it is.

**Data, costs, measures, limits:** exactly as in `docs/PREREG_NEXTTRY_20261230.md`.
**Checks before any result:** X handed over to X = today's plan at X, 0 differences at all eleven (reset discounts off on both sides); with the earlier events left out the check must show differences somewhere.

**Stage 1 (2016-23, slow, seeds 2771-2774, 1,000 histories), kill only,** same three limits. For each X at most one Y goes on: of the survivors the one with the highest first-year average. At the four accounts that already passed with FundingPips, Y goes on only if its first-year average is at least 5% above the FundingPips version in the same histories and its own cash and average day are not worse than that version's.
**Stage 2 (seeds 2781-2784, 2,000 histories a cell, both markets, slow and quick, full and bad edge):** the PASS rule of NEXTTRY, unchanged; at those four accounts also not worse than the FundingPips version (first-year average +5%, own cash average and average day not higher) in all four cells.
Passes are repeated identically. No third registration on this question.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.nexttry2_20261230 check | s1 | s2 X>Y ...` -> `docs/jx_runs/nexttry2_*_20261230.txt`

## Results (30 Dec 2026)
- **Checks (`nexttry2_check_20261230.txt`):** X handed over to X = today's plan, 0 of 120 differ at all eleven; with the earlier events left out up to 28 of 120 differ, so the check can fail.
- **Stage 1 (`nexttry2_s1_20261230.txt`):** plan C inside $154: after the first $77 plus card fee, $75.6 is left, and no other firm's account can be paid with that (the cheapest are $79, $81 with the card fee; FXIFY's $5 fits, its $79 at the pass doesn't). So the ten lines are identical: they show one try only ($1,987 on average, 49% paid within a year, against $2,875 and 74% as today). This is no test of the other firms as a second try. That question is answered by the one-try table (`pertry_20261230.txt`): FundingPips' own second try has the best chance (48% against 19 to 40%), the best first-year money x chance, and costs $68 after a failed challenge. Of all other pairs only Blueberry Prime -> Audacity goes on.
- **Stage 2 (`nexttry2_s2_20261230.txt`, repeat identical):** Blueberry Prime -> Audacity **FAILS**: first year +37% or more and own cash 12% lower in the worst cell, but the first payout comes later in the quick 2016-23 cell (average day 7 later) and fewer are paid by day 60 and 90.
