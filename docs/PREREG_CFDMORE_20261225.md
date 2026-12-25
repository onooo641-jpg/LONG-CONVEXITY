# CFDMORE (25 Dec 2026): more profit on one FundingPips $10K, same own cash, payout not later

**Asked by Jx:** more profit on the $10K account without more capital, and a payout that is not later (sooner if possible).
**Search gate:** same firm, access, payer and data as CFDRULES2; free; replay is day by day (`scripts/fp10k_20261225.py`, all official rules, news wait). Out at the desk: On Demand 100% (7 days of 0.5% per payout, 35% consistency, 1% strikes), Weekly 60%.

**Baseline** = adopted plan: challenge 1.7% (15.8x), funded 0.9% (5x) until the first payout, 0.8%, 1.4% once 4 fees ahead, 3% version for re-buys once 8 fees ahead, pause 3%, requests from 1%, news wait. Date open, slow end.

**Arms (each knowable at the decision: closed balance after the day, cash already received):**
- pause after the first payout (files 3, 4): 3, 5, 8, 12%; pause on the 3% version: 3, 5, 8, 12%; later requests from 1, 3, 5% (never above the pause);
- 1.4% file once 1, 2 or 4 fees ahead; its risk 1.4 or 1.7%; 3% version for re-buys once 4, 6 or 8 fees ahead; its funded risk 2.2 or 2.5%, challenge 2.0 or 2.4%;
- NEW, drop a losing account: when the closed balance is at or below -6 / -8 / -10% (challenge, funded, or both), stop using it and buy a new one the same evening; only with at least 2, 4 or 8 fees ahead, or (challenge only) always;
- challenge risk 1.7, 1.8, 1.9%.

**Stage 1:** 2016-23, 57% edge. A: each change alone, seeds 401-403. B: 200 random combinations of the values that did not lower profit alone (numpy seed 1), seeds 401-403; the best 12 passing the checks again on seeds 404-409 with bad stops. Choose the highest profit among those that pass. Kill if the gain is below +10%.
**Stage 2:** the chosen arm only, both markets, fresh seeds 411-422, slow and quick, date open and lost, edge 57 / full / half / 1% bad stops.
**PASS:** at 57%, both markets: profit at least +10%; first-year typical not lower; first money day not higher; own cash typical and 95% not higher; red after year 1 at most +1 point; and profit not lower at full, half and bad stops. If it misses only by a gain of 5-10% it is reported as a small option.
**Not hidden:** more accounts bought a year = more "churning" in the firm's eyes: fees a year are reported.

**Stage 1 result (`cfdmore_a`, `cfdmore_b`):** dropping a losing account loses money except a challenge at -10% (+2%); challenge risk above 1.7% costs own cash. Best combinations +11% to +18% on new shuffles, but all 12 raise own cash slightly (typical 159 -> 166-212, 95% 639 -> 656-693): FAIL as written.

**Amendment 1 (after seeing stage 1, before running):** the own-cash failures come from settings that act before the account is well ahead (later requests from 3%, 1.4% file sooner). So change only what acts once 8 fees ($616) are banked, i.e. the 3% version and the drop rule at 8 fees: pause 3 / 8 / 12%, requests from 1 / 3 / 5% (new field m3, 3% version only), funded risk 2.2 / 2.5 / 2.7%, challenge 2.0 / 2.4 / 2.6%, drop a challenge at -10% no / yes. 162 arms, 2016-23, seeds 431-433; best 12 passing again on 434-439 with bad stops; highest profit among those that pass. Stage 2 and PASS unchanged (seeds 411-422, still unused).

**Amendment 1 result (`cfdmore_c`):** all 12 finalists pass on new shuffles, +15% to +18%, own cash and days unchanged. Chosen by the rule: pause 12%, funded 2.5%, challenge 2.6%, requests from 5%, drop a challenge at -10%, all on the 3% version only.
**Written before stage 2:** the drop rule and the 5% request add under 1% and need hand work and an extra purchase. The simpler twin (pause 12%, funded 2.5%, challenge 2.6%, requests from 1%, no dropping) is confirmed alongside. If both pass, the twin is used.

**Stage 2 result (seeds 411-422, `cfdmore_stage2_*`, twin repeated identically):** both versions PASS at slow and quick official times when the payout date stays open, and quick with lost dates. **Slow with lost dates misses**: twin +11.9% / +8.0% (bar +10%), first-year typical 2024-26 3,227 -> 3,176. So: a pass only where the date stays open.
Twin, slow, open: 3,676 -> 4,171 / 4,204 -> 4,809 (+13.5 / +14.4%); days 60 / 57, own cash 154 (616 / 462) unchanged; year 1 2,474 -> 2,597 / 3,117 -> 3,185; fees/yr 1,056 -> 1,289 / 954 -> 1,152.
**Odd value checked (`cfdmore_wait`):** quick 2024-26 shows +23%. The gain is +10% to +24% for every opening time of 0-7 working days (average +12.9 / +15.1%); 2 days happens to catch good dates. Not a bug; not used as a headline.
**Superseded by Amendment 2:** the twin was to go into the `fundingpips3pct10k` files. Condition: the missed-date rule will be known from the first payouts, well before these files are needed; if dates are lost, the gain is 8-12%.

**Safety check failed after stage 2 (test `test_three_percent_files`, written for CFDONE): 1.2 x the risk must stay under the 3% daily limit.** 2.5% and 2.6% do not (3.0 / 3.12%); not adopted as such, and the check is not loosened. **Amendment 2 (before running):** one restricted version, funded 2.4% and challenge 2.4% (1.2 x = 2.88%), pause 12%, everything else as the twin. Same stage 2 on new seeds 441-452, slow and quick, open and lost, same PASS. Plus a slip stress for today (2.0 / 2.2), 2.4 / 2.4 and 2.6 / 2.5: 0, 2, 5, 10, 20% of losing trades fill 20% worse than the stop (random, numpy seed 5), seeds 441-444.

**Amendment 2 result (`cfdmore_stage2_24*`, `cfdmore_slip`, repeated identically):** PASS slow and quick with the date open, quick with lost dates; slow with lost dates misses only on size (+9.8 / +8.4%). Slow, open: 3,640 -> 4,167 / 4,169 -> 4,755 (+14.5 / +14.1%), days 63 / 58, own cash 154 (616 / 462) unchanged, year 1 2,548 -> 2,604 / 2,980 -> 3,161. Slip stress: with up to 10% of losing trades filled 20% worse it still beats today's sizes; at 20% it earns 2% less. Measured on ticks: 99% of stops filled within 6.2 points; 20% of today's median stop (44 points) is 8.8, so about 1 stop in 100 or fewer; not verified on FundingPips' server. **Used: 2.4% / 2.4%, pause 12%.**
