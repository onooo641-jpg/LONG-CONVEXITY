# CFDSTATE: challenge size by balance and by the cleanness of the morning (25 Dec 2026)

**Question (Jx):** less own cash on the $10K accounts, without less profit or a longer wait for the first payout. Own cash is mainly fees for challenges that fail before the first payout. So far every challenge trade has one fixed risk. New: the risk depends on the balance band and on whether the opening move is clean (cleanness >= 0.5).
**Search gate:** same firms, access, payer and data; free; day by day replay; not tried (CFDLEVER: funded size by state; CFDCLEAN2: messy size only, one number).
**Rule:** four balance bands: below -1/3 of the loss limit, up to 0, up to half the target, above. Two risks per band (clean, messy), 0 = no trade. **Never more risk in a lower band than in a higher one** (no size after losses). No risk above the firm's per-trade limits (FundingPips 1.7% because of the size cap, WSFunded 2.5%, Blueberry Flex 0.75%, others at most 2.4% and at most half the daily limit x 1.2).
Known at the decision: closed balance, the six opening minutes.
**Finding the numbers:** exact expected fees and trading days until the pass (Markov chain on the balance, 2016-23 trades at 57% edge), minimised over the eight numbers for several prices of a day; 2016-23 only.
**Stage 1** (2016-23, slow, seeds 921-924, full account simulators, the plan as adopted): per account the arms with days (typical), slow case, profit, year 1, red, typical and 95% own cash not worse than today; of those the lowest mean own cash. Goes on only if mean own cash is at least 5% lower.
**Stage 2** (seeds 925-936, both markets, slow and quick; 57%, and full / bad stops for profit -1%): PASS = nothing worse as above (typical and 95% own cash, zero tolerance; days not higher; profit not lower), and mean own cash lower in every cell. No follow-up on a failure.

**Fit (2016-23 only, `cfdstate_fit`), noted before stage 1:** little room at FundingPips (its 2% daily limit already binds), clear room at AIFO, CMC, Audacity, FTMO (fewer fees and fewer mornings), some at the two-phase firms (mostly: no messy mornings in phase 2). The fit is repeated with ten day prices (0.01 to 0.08) to give stage 1 enough arms. WSFunded is held at 2.4% as today. BrightFunded's terms ask for "normal, steady position sizes": arms there are marked **risk**.

**Stage 1:** picks at FTMO, AIFO, CMC, Audacity; no arm at the other seven. **Stage 2:** FTMO, AIFO and CMC **PASS** every cell (profit +8 to +16%, mean own cash -13 to -25%, 2 to 15 days faster); Audacity **FAIL** (slower in 2024-26).

## Amendment 1 (written before running): the seven accounts without an arm
At WSFunded, BrightFunded and FundingPips some arms lowered the own cash but took 1 to 7 days longer. Second dial that can win days back: the funded risk until the first payout. **Grid:** the ten fitted tables plus no table x first funded risk 0.85 / 1 / 1.2 / 1.4 of today's (FundingPips 1.0 / 1.1 / 1.18, i.e. 1.4 / 1.54 / 1.65%, pause 3% or 2.5%). Limits: a 20% worse stop must stay inside the daily limit; Finotive under 1.65% (2% strike); Blueberry Flex 0.75%; WSFunded 2.4%. Stage 1 as above (seeds 941-944, 2016-23, slow; at least 5% lower mean own cash), then stage 2 as above (seeds 945-956). No further follow-up.

**Amendment 1, stage 1:** one pick, BrightFunded (mean own cash -20%, funded risk before the first payout x0.6375 of the base; its "steady position sizes" clause = risk). FundingPips, WSFunded, both Blueberry, Finotive, FXIFY: no arm; closed.
**Placebo (written before running), for every account that passes stage 2:** 20 random shuffles of the clean labels over the days, the funded rule and today's plan keep the real labels, only the challenge table reads the shuffled ones; seeds 841-842, slow. The real label must have a lower mean own cash than at least 19 of 20 in both markets.

**Amendment 1, stage 2:** BrightFunded **FAIL** (slower and less profit in 2016-23 at the quick end). **Placebo:** real labels beat 20/20 and 20/20 (FTMO), 20/20 and 20/20 (AIFO), 19/20 and 20/20 (CMC): PASS. Adopted: FTMO $10K (bot v1.35 `InpChalClean`, `InpChalMessy`); AIFO and CMC in the figures and noted for when they open.
**Bot check in MetaTrader (written before the run):** test table with a different number in every band; the balance, band, cleanness, size and skipped mornings must equal a separate Python account on every day.

**Bot check in MetaTrader (run 51783933937):** 0 compile errors; 775 mornings, 625 trades, 18 new accounts, all eight bands used, 0 mistakes in band, size and skipped mornings. In 10 cases the balance differed by 3 to 5 cents because the journal rounds. (Run 51782792339 listed those 10 as mistakes; the check now lists them apart.)
