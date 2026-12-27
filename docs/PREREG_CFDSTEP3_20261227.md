# PREREG CFDSTEP3 (2026-12-27): one account that grows from its payouts, but later

**Declared third look.** CFDSTEP closed with "no third look". Reopened because Jx asked again for the improvements of one account, and because it did not fail on noise: at eight firms the careful version (M 8) earned about twice as much with the same own cash and first payout, and failed only on a typical first year 2% to 12% lower. That is a timing effect: the bigger account is bought before the first payouts have built up.
To pay for the extra look: new random histories, two more checks than before, and no further look whatever comes out.
**Rule.** Exactly the present $10K plan, one account at a time. When it fails, buy the largest of the same firm's $10K / $25K / $50K / $100K whose price p leaves at least M x p of payouts minus fees after paying it. Arms, all fixed here:
- **M16, M32:** at most 1/17 or 1/33 of what was earned goes into one purchase.
- **Y8, Y16:** as M 8 / M 16, but never before day 365 from the first purchase.
**Known at the decision:** calendar day, money received and paid.
**Engine, prices, settings:** as CFDSTEP (scripts/cfdstep_20261226.py; bigger sizes use the $100K settings and rules, 1% limits at FXIFY and Blueberry Flex, COSTLIM=1). Eleven firms.
**Stage 1** (2016-23, slow, seeds 1801-1802): `worse()` empty, average profit at least +10%, **median profit not lower, typical second year not lower**. The most profit per firm goes on.
**Stage 2** (seeds 1811-1816; both periods, slow and quick): the same checks in all four 57% cells; full and bad edge: average profit not lower. PASS = all. Shown: share of histories ending below the $10K plan, worst fall of money already earned. A pass is repeated identically.
**Stress for passes (must stay above the $10K plan on average in both periods):** payouts from the bigger accounts cut by 30% (a firm that looks harder at big payouts); at FundingPips also four profitable days before each payout of an account of $25K and more (the old Profit Concentration Policy, in case it comes back).
**Not priced:** firms pay big requests less willingly than small ones; that is a judgement, shown to Jx as such. Jx's plan is $10K: a pass is a later option that needs no decision now and changes nothing before the first growth.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdstep3_20261227 s1 A|B|C | s2 "firm:arm" | stress "firm:arm"`

## Results (27 Dec 2026)
- **Stage 1:** Y8 (M 8, not before day 365) is the best arm at eight firms with every check empty: FundingPips +105%, Finotive +373%, AIFO +298%, Blueberry Prime +228%, WSFunded +295%, CMC +404%, BrightFunded +239%, FXIFY +52%. None at FTMO, Audacity, Blueberry Flex (median or second year lower).
- **Stage 2 (Y8): PASS at seven** (FundingPips +90% to +115%, others +212% to +413%); FXIFY FAIL (median and second year lower).
- **Stress:** payouts of the bigger accounts x0.7: FundingPips +45% / +40%, the others +115% to +221%. Four profitable days per payout at FundingPips' bigger sizes: +86% / +80%.
- **Jx's 1.4% file (information, seeds 1821-1824):** +106% / +82%, not worse.
- The gain is a bigger account paid by payouts, not a better trade. Most of it needs 1 year of payouts first; the engine covers 2.8 years a history. Files for $25K and $50K after the first payout with the tested settings (1.35%, clean 0.5, 5x, no pause) don't exist yet: to be made when the rule first applies.
