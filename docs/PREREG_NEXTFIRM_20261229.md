# NEXTFIRM (29 Dec 2026): after the first payout, buy the next $10K account at the firm that earns most from there on

Jx: "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too."
**New question.** CFDHOP went from FundingPips to a BIGGER account elsewhere, CFDSTEP to a bigger one at the same firm, SAMEFIRM to another programme of the same firm. Never tested: one $10K account at a time, the next one at another firm, also $10K. The two best later accounts (CMC Classic $99, Audacity 2-Step $79) were only found today.

**Rule.** One account at a time. Until the first payout has been asked for, everything is today's plan: same firm, settings, fees, days. After that, whenever an account fails: if the payouts that have ARRIVED minus all fees paid cover (1 + c) fees of firm L, buy L with its after-first-payout settings; otherwise buy what today's plan buys. c = 0, 2, 4.
**L, five candidates, all with the settings already in use:** CMC Classic (2.4% every morning, funded 2.4% clean), Audacity 2-Step (same, free growth), AIFO 2-Step (with $5 a lot of commission, because none is published), Finotive 1-Phase, FundingPips (plan C after its first payout; not for plan C itself).
**Known at each decision:** arrived payouts and fees paid at the moment the account fails.
**Baselines:** the eleven plans of the $10K table (`scripts/firms10k_20261229.py`), plan C in its own simulator including the $111 version. FundingPips as a first or later account runs in the general simulator without the $111 version.

**Checks before any result:** L = the same firm must give today's plan to the cent at the ten other firms; CMC Direct then Classic must come out identical when written this way; plan C without the $111 version must agree between the two simulators.
**Stage 1 (2016-23, slow, 57% edge, seeds 2301-2303):** plan C with each L and c (12 arms). PICK: most profit among those with `cfdfair.worse()` empty; KILL if below +5%. The picked L and c are then used at the ten other firms too (at the firm that is L itself: the runner-up L).
**Stage 2 (fresh seeds 2311-2314, both markets, slow and quick), each of the eleven:** PASS if `worse()` is empty and profit at least +5% in all four cells; profit not lower at the full and the bad edge. Passes are repeated identically.
**Also shown:** the limit of $154 (chance, day, first year), card and payout fees, 2013-15, and a stress in which firm L cuts every fourth payout to 10%.
Rules: never two accounts at once, so nothing can be opposite or copied; both products are in `backtest/rules_register.py` with 0 unknown; CMC keeps its open point (does it take Malaysians), Audacity its three written risks.
Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.nextfirm_20261229 check | s1 | s2 NAME..` -> `docs/jx_runs/nextfirm_*_20261229.txt`

## Result (29 Dec): KILLED at stage 1
Checks: 0 of 160 histories differ at each of ten accounts when the next firm is the same firm. Plan C without the $111 version: the two simulators agree within -2.4% to +1.3%.
Plan C today 5,044 a year. Next account at CMC Classic +1.4 / +0.7 / +0.4% (c 0 / 2 / 4) with almost twice the fees and a slightly worse first year; Audacity 2-Step -7%, AIFO at $5 a lot -26%, Finotive -27%.
FundingPips' own $111 version is already as good as the best other firm. Stage 2 was not run. Outputs: `nextfirm_check_20261229.txt`, `nextfirm_s1_20261229.txt`.
