# GROWNEXT (30 Dec 2026): one account; after one year it grows from its payouts, but at which firm and when?

**Jx:** "Find ways to improve profit shorten payout time and reduce capital needed for plan c without doing the opposite and for all other 10k accounts too." Growing changes nothing before day 365 (same first payout, same own cash) and uses payouts only.

**New?** CFDSTEP3 (27 Dec) fixed the rule: never before day 365, and only the largest account whose price p leaves 8 x p of payouts minus fees after buying it. It was tested at the **same** firm and passed at seven, FundingPips +90 to +115%. CFDHOP (26 Dec) grew at **another** firm without waiting a year, with four firms, before CMC Classic and Audacity 2-Step were found. Its one failure was the first year. Never tested: the one-year rule at another firm; the programmes adopted on 29 Dec (Audacity 2-Step, CMC Classic, FTMO Standard, Blueberry Flex then Prime); and leaving the small account right after a payout, when nothing is left in it, instead of trading it until it fails.

**Rule.** Until day 365 everything is today's plan. From then on:
- **F:** when the account fails, or **S:** also at the moment a payout has been asked for, look at payouts ARRIVED minus all fees paid. If at least 9 x the price of L's $25K, $50K or $100K is there, buy the largest such account and trade only that one (with S the old account is left alone). Never two accounts traded at the same time.
- At L the same rule goes on (F: at a failure; S: also after a payout if a bigger size has become possible). If nothing from $25K up is possible after a failure: L's $10K, if its price is there; otherwise stop. No own money is ever added.
- M = 8 and day 365 are taken over from CFDSTEP3, not searched.

**L, official list prices for $25K / 50K / 100K** (saved pages; percentages, limits and settings as for today's later $10K account of that firm, no paid extras, no free growth, no reset, all payouts after their arrival):
CMC Classic 199 / 299 / 499; Audacity 2-Step 195 / 329 / 549; AIFO 169 / 259 / 449 (with $5 a lot commission, none is published); Finotive 1-Phase 250 / 450 / 650; Blueberry Prime 206 / 406 / 812; WSFunded Ultra 189 / 299 / 529; BrightFunded EUR 187 / 277 / 477; FTMO Standard EUR 250 / 345 / 540 (euro at 1.10). 8 firms x F / S = 16 arms.
**Baseline for plan C:** the agreed growth at FundingPips (255 / 353 / 666, `grow()` of `scripts/project_20261229.py`); also shown: $10K only. **Costs** as in the projection: 2.5% card fee on every purchase, $10 + 2% off every payout. $154 limit before the first payout.
**Known at each decision:** calendar day, arrived payouts, fees paid, that an account failed or a payout was asked for.

**Checks before any result:** (1) never leaving = today's plan at all eleven accounts, 0 differences; (2) the hand-over against the simulator's own way to change firm (AIFO, then Audacity $10K after the first payout): 0 differences; (3) nothing changes before day 365; (4) one history followed by hand.

**Stage 1, plan C** (3-year histories of random 4-week blocks, 2016-23, slow, 57%, seeds 2641-2644, 1,000 histories). An arm is out if the average or the middle total after two or three years is lower than the baseline's or $10K only, or more histories end below zero. **Pick:** highest average after three years; KILL if it is less than +20% above the baseline.
**Stage 2, plan C** (seeds 2651-2654, both markets, slow and quick): the same limits in all four cells and +20% after three years; full and bad edge (slow): average after three years not lower. **Stress, must stay above the baseline in both markets:** all payouts from L x 0.7; every fourth payout from L cut to 10%.
**The other ten accounts** (same seeds and limits; baseline = today's table plan, $10K only; two fees of own money): arms = the same firm's bigger sizes (Blueberry Flex: Prime; not FXIFY, failed on 27 Dec) and the L picked for plan C, both with the picked timing. PASS per arm if in all four cells the average and the middle total after two and three years are not lower, not more histories below zero, average after three years at least +20%, full and bad edge not lower, and the 0.7 stress above the baseline.
Passes are repeated identically. **Not priced:** firms look harder at big payouts than at small ones; said to Jx in plain words. Nothing here needs a decision before 365 days after the first purchase; the files for L's sizes are made then.

Command: `COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.grownext_20261230 check | s1 | s2 ARM | rest ARM` -> `docs/jx_runs/grownext_*_20261230.txt`
