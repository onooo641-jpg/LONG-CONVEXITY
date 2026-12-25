# CFDSPLIT (25 Dec 2026): several FundingPips $10K accounts instead of one bigger one, for the same or less money

Jx: at least 10% more profit, no more capital, no slower payout.

**Why it may work.** FundingPips' funded leverage goes by lots per account (1:50 for the first 0.05 lots down to 1:5 above 0.50; official page, edited 15 Dec 2026). The same total size split over $10K accounts sits in the high tiers. The $10K is also sold with the 2% limit for $77.
**Allowed (official pages, saved):** $400K in total over all accounts; "Trading the same directional strategy across your own personal accounts is not considered opposite account trading"; the firm's own Copy Trader is described as "Run one strategy across multiple accounts" (4 accounts in its beta).
**Not the old "copies" idea:** that added accounts and fees at one firm. Here the money put into the firm and the account total are not higher.

- **Pairs (fee):** one $25K ($255) against three $10K ($231); one $50K ($353) against four $10K ($308); one $100K ($666) against eight $10K ($616).
- **Today's arm:** the present files. $25K 0.9%/5x until payout 1, then 0.8% with tiers, pause 3%; $50K 0.9%/5x, pause 3%; $100K 0.9%/5x, no pause.
- **$10K arms, all accounts bought on the same day with the same trades** (so N times one account, no benefit from different start days assumed): **A** = files 1-3 (0.8% after payout 1; no trade ever plans a 1% loss); **B** = A plus file 4 (1.4% once that account is $308 ahead; needs FundingPips' answer on strikes). Pause 5% (present file) or 3%.
- **Stage 1 (2016-23, seeds 71, 72):** choose the pause (one for A and B): the higher profit of A among pauses whose median days to the first payout are not above the $25K's and $50K's; if none, the faster one.
- **Stage 2 (fresh seeds 73-78), A and B judged separately per pair, PASS if in BOTH markets:** profit at least +10%; median days to the first payout not longer; typical and bad-case (95%) own cash not higher; first-year typical not lower; red after year 1 at most 1 point higher; full edge higher; half edge not lower; 1%-bad-stops stress not lower (average of both markets).
- **Data and costs:** as CFDFRISK (57% share, 1 point worse fills, tick stop slips, lots rounded down to 0.01, $15 per payout under $500 on every account).
- Inputs known in time: account count and sizes at purchase; money already moved for the file changes.
- Same trade everywhere, so all accounts win and lose together, exactly like one big account. Not tested: running up to eight MT5 windows on one PC.

## Result
- Pause 3% was chosen by the fallback (neither pause was as fast as the $25K/$50K on 2016-23).
- **$100K -> eight $10K, B: PASS.** $20,824 -> $29,691 (+43%, 2016-23), $19,023 -> $30,132 (+58%, 2024-26); days 64 -> 60 and 67 -> 65; own cash $1,332 -> $1,232, bad case $5,328 -> $4,312 and $4,662 -> $3,834; holds at full and half edge and in the bad-stops stress. Repeated identically. Arm A loses 5-12%, so the whole gain comes from file 4, and the pass depends on the strike question.
- $25K -> three $10K: A +23% / +16%, B +99% / +93%, FAIL on days only (+1 / +5). $50K -> four $10K: A FAIL; B +40% / +47%, FAIL on days (+2 / +5) and red share 2024-26 (+1.6 points).
- One of six cells passed; the size of the gain makes chance unlikely, but it is the same 1.4% effect as CFDFRISK, not a new edge. In CFDFRISK the $10K pause was 5%; here 3%.
- The files in `presets/` for the $10K keep the 5% pause. CFDFRISK measured them on other shuffles: $3,851 / $4,025 a year per account (x8 = about $30,800 / $32,200), days 61 / 67. So the pause is not what decides this result, and the files are not changed.
