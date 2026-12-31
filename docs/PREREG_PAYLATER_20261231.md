# PAYLATER: a $5 challenge kept as a pass, bought only when it is needed (31 Dec 2026)

**Question (Jx: more profit, faster payout, less own cash in the first year, outside the box).** FXIFY's Pay Later challenge costs $5 at every size; the funded account is paid only after the pass, and its own page says "If the Funded Stage is not bought, no need to worry: It is indefinite time, once you want, you can purchase the Funded stage" (saved page `prop7_render_rsc4`). So a passed challenge can wait until plan C's account fails, and the next account is then funded at once: no challenge fee can be lost.
**New?** FXIFY's bigger sizes were in none of today's searches (the comparison site doesn't list Pay Later sizes); GROWNEXT left it out because its own growth plan failed on 27 Dec. LASTTRY started the $5 tries only after two failed tries. A pass kept in hand was never tested.

**Rules used (official pages, `backtest/rules_register.py`):** target 5%, trailing 8% on closed balance (stops at the start), 4% a day; funded: 1% a day on US100, first and every payout after 7 days of at least 0.5% each, 90%, 2% stays in the account, news within 2 minutes doesn't count; price after the pass $184 / $345 / $569 for $25K / $50K / $100K, $79 for $10K; one account of each size at a time. Sizes of the bot as adopted: challenge 1.5%, funded 0.5%, 0.75% once a payout was ever received; clean mornings only.

## Part A: the next account after a payout
Plan C unchanged until an account fails after a payout. At that and every later failure on day d with money x (received minus everything spent, card cost included):
1. a pass is in hand, d <= DB and x covers the price and leaves R: buy the largest such account; it trades from the third working day on;
2. mode "side": a challenge is running and x covers the price plus R: wait for its pass; mode "after": start the challenge now if x covers price + $15 + R and d <= DB, and buy at the pass;
3. else plan C's $10K account.
Mode "side": the $5 challenges (one per size in the set) start when the first payout has arrived, next to the account that is alive, and again after each FXIFY account of that size has failed; every failed one is followed by the next. Only money received pays them, so nothing changes before the first payout.
**Known at each decision:** the failure, the pass, money received and spent, list prices. The side challenge takes the same trades, so it is never opposite.
**Grid:** sizes 25K / 50K / 100K / 50K or 25K / 100K, 50K or 25K; mode side / after; R = 0 / 77 / 154; DB = 270 / none = 60 options.

## Part B: a pass instead of the second try
At the prices Jx will really pay ($60.06 for the first try with a code, $67.76 for the reset, 2.5% card cost), up to two $5 challenges for the $10K size run next to the first FundingPips try. At its failure without a payout: with a pass in hand buy the funded $10K FXIFY account ($79) instead of the reset; else the reset as today. Most own cash $152.8. After a payout: plan C.

## Stages
- **Checks:** no option = plan C (0 different); challenge and funded part run separately = one run of FXIFY's plan (0 different).
- **Stage 1, kill only:** seeds 3035-3036, 400 histories each, 2016-23 and 2024-26, slow. Part A goes on if one option has average at least +10%, typical not lower and at most 2 points more losing years in both markets. Part B goes on if the share paid within a year is at least 2 points higher in both markets with the average at most 1% lower.
- **Stage 2, choice:** seeds 3037-3040, 200 histories each, both markets, normal and winners 10% smaller; all bars of NEXTBIG amendment 4 (average and typical first year not lower, losing years at most +0.5 points, years with at least $500 at most 2 points fewer, two years not lower); highest average on 2016-23.
- **Judgement:** fresh seeds 3041-3048, 500 each, eight cases (both markets x slow, quick, winners 10% smaller, 1 point worse): the bars of NEXTBIG stage 2 plus amendment 4, and FXIFY's payouts x 0.7 with the average not below plan C. It must also beat the "$25K step" already offered (same histories): higher typical first year in both main slow cases.
- **PASS** only then. A pass is repeated and tried at the ten other accounts.

Command: `SOCKET=.. python3 -I scripts/simrun.py scripts.paylater_20261231 check | s1 | s2 | judge ...` -> `docs/jx_runs/paylater_*_20261231.txt`
