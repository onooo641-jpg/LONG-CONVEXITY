# ROISENSE (30 Dec 2026): does plan C's return make sense? (calculation, no pass or fail, no settings change)

**Jx:** "Does it make sense that the prop firm strategy make this much roi tho"

**Question:** how much of plan C's first-year money comes from the deal ($77 for a $10K account whose losses the firm carries) and how much from the trades?

**Data:** the present simulator (COSTLIM=1, slow payouts, all fees, two tries, $154 at most), one-year histories, seeds 2941-2948, 4,000 per market (2016-23, 2024-26).

**Trades, four versions (same mornings, stops, exit times; only winners are shrunk, as in CFDZERO):**
1. As planned: 57% of the measured edge.
2. The clean-morning filter adds nothing: clean mornings earn only the average of all mornings at 57%.
3. No edge: the average clean-morning trade earns exactly $0 after costs.
4. Random: the average clean-morning trade loses exactly its trading costs (spread and one point worse), as random trades do in a fair market.
Messy mornings (traded only in later challenges) are left as they are in 2-4, unless they are above the target.

**Next to it:** the same clean-morning trades for one year on $10,000 of one's own, 1.1% risk ($110 a trade, no compounding, the plan's leverage limit), versions 1 and 4.

**Shown:** average and typical first-year money, share paid within a year, share below zero, return on $154; for own money also the worst year in 20 and the deepest dip. Nothing is chosen from it.

**Known at each decision:** as in the live plan.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.roisense_20261230`

## Result (repeated identically, `docs/jx_runs/roisense_20261230.txt`)
2016-23 / 2024-26, first year:

| Clean-morning trade after costs | Plan C, average | Typical | Paid within a year | Below zero | Own $10,000, average | Worst year in 20 |
|---|---|---|---|---|---|---|
| 1. As planned, +0.213 / +0.367 stops | 2,780 / 3,822 | 2,615 / 3,963 | 72.6 / 88.4% | 29 / 12% | 3,009 / 4,937 | -2,795 / +64 |
| 2. Filter adds nothing, +0.029 / +0.070 | 1,407 / 1,399 | 625 / 1,121 | 60.3 / 72.5% | 43 / 30% | 391 / 966 | -4,574 / -2,871 |
| 3. No edge, 0 | 1,219 / 945 | 414 / 493 | 58.1 / 65.8% | 46 / 39% | -26 / 27 | -4,848 / -3,612 |
| 4. Random, loses its costs, -0.080 / -0.076 | 749 / 526 | -148 / -81 | 50.0 / 55.8% | 55 / 52% | -1,161 / -990 | -5,631 / -4,392 |

**The dollars are those of a $10,000 account, only the stake is $154:** 1,805 / 2,482% on $154 against 30 / 49% on $10,000 of one's own. The deal alone (random trades) brings 27 / 14% of the money; the rest needs the trades.
**Added afterwards (description, not registered): is the clean-morning filter luck?** Full measured trades after costs, 2016 to October 2026: clean +0.309 stops (1,380 trades, 22.8% win), messy -0.129 (1,400, 16.6%). Labels shuffled within each year 20,000 times: never as good (p 0.00005; as the best of 14 ideas 0.07%, of 210 1.0%). Better in 9 of 11 years; t 3.18 in 2016-23 and 2.88 in 2024-26. The older caveats stay: nothing in 2017 and 2023, and it fails on the Dow and the Russell in 2024-26. Command: `... -m scripts.roisense_clean_20261230`

## Part 3 (30 Dec, written before it is run; description only, nothing is chosen from it)
**Jx:** "Does it make sense at the fundamental level"
**Question:** does the market itself keep moving in the direction of a clean open, without our stop, target or account rules?
**Data:** 1-minute futures bars, NQ, ES, YM, RTY, 2010 to October 2026 (as far back as each goes).
**Rule:** direction = sign of (close of the 09:35 bar minus open of the 09:30 bar), New York; clean = that move is at least half of the high-low range of those six minutes (the bot's rule). Measured: the move from the 09:36 open to the 15:55 close in that direction, in hundredths of a percent, before costs, for clean and messy mornings, in 2010-15, 2016-23 and 2024-26. Known at 09:36: direction and clean. Also: the bot's trade with the direction turned around (same stop and target) on clean mornings, from the stored opposite trades.
**Reading, fixed now:** the idea has its own root in the market if clean mornings continue on average in NQ in both later periods, by more than messy ones, and the turned-around trade loses.
Command: `uv run python -W ignore -m scripts.roisense_root_20261230`
