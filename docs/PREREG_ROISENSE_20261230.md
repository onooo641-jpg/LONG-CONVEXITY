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
