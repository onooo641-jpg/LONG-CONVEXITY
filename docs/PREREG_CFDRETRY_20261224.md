# CFDRETRY (24 Dec 2026): the plan stops with money in hand

Found while testing CFDFIVE: after the first payout the next FundingPips account must cost at most a third of the cash. If every account has failed and cash is $111-332, nothing is ever bought again (21-28% of histories from $250-750, median about $210 left).
**Fix tested:** when the step allows nothing AND nothing at all is open (**NONE**) or no FundingPips account is open (**FP**), buy the 10K if the cash covers it (**10**), or the 10K if it covers it, else the 5K at $66 (**10/5**). Four rules. The first account stays the 10K (reference), except starts of $150 and $200, which use the 5K-first rule passed in CFDFIVE; there the reference has it too.
Everything else as CFDFIVE. Known at each purchase: own cash, open accounts.
**Starts:** $150, 200, 250, 350, 500, 750, 1,000, 1,500, 3,000. **Figures** as CFDFIVE.
**One rule for all starts:** chosen on 2016-23 seeds 1-2: highest mean $10,000 share over the starts $200-750.
**Pass** per start, pooled per market (2016-23 fresh seeds 5-8; 2024-26 seeds 1-2 and 5-8): $10,000 share, median after one and two years and mean two-year profit not lower, and big loss not more than 1 point higher, in both markets. The fix spends money that the present plan leaves lying, so big loss is the figure at risk.
**Adopted** for the starts that pass. Then: 5K at $75, +3 points, one repeat.
**Q2 again (less capital):** with the fix, does a smaller start match the present plan's next higher start (as CFDFIVE Q2, pooled as above)?
