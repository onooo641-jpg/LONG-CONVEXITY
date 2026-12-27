# PREREG CFDGIFTS (2026-12-27): FundingPips' Christmas gifts for the first purchase

**Question (Jx: "No way none of these helps").** I had ruled out LABS 003 by analogy with LABS 001. That was too quick: its loss limit is static, not trailing, and requests are possible any day.
**Facts.** Third party, read 27 Dec: bestprops.com/fundingpips-labs (reviewed 22 Dec, from the official EXP 003 rulebook) and forexpropreviews.com. LABS 003 "1 Step Infinity": $25K, $99 list, $78 on the Christmas page, one step 6%, 1% daily loss (day's start), 3% static loss, 80%, requests from 1% any day, no consistency, no minimum days, indices 1:20 in both phases, 5-minute news rule funded, at most 3 purchases, no reset mentioned, limited run. **Its rulebook says nothing on EAs ("risk")**; the older LABS 001 run banned them.
XMAS22: 22% off all ($77 -> $60.06). 90% on the first reward of the first eligible paid account; excluded are only the $100K Standard / Flex accounts, so the $10K 1-Step Flex qualifies. End date not published.
**Desk kills (stage 0):** Free Pro: needs a $50K / $100K Pro purchase, over the $154 budget; Pro $10K was -38% (CFDFLEX2). LABS 005: $319 to $409, over the budget; Raffle: not a rule one can plan on. Zero (35% off): 15% consistency, 7 days of +0.25% in each 30 and a hard breach for holding within 10 minutes of news, against a rule that wins about one day in four in few big days and holds through 10:00 news: checked in the script by counting how often a rolling 30 days meets both.
**Rule tested:** purchases in this order, one account at a time: I = LABS 003, F = the plan's Flex (1.4% / 1.4%, clean mornings funded, bi-weekly). Orders I F.., I I F.., I I I F.., F I F... Known at each purchase: which number it is. Budget as CFD154B: stop when fees would pass $160 before a payout (two tries at $77 or $78).
**Settings of I:** challenge risk .4/.5/.6/.7/.8%, funded .4/.5/.6/.7/.8%, smallest request 1/2/3%, funded clean mornings only or all; trades above 0.83% would break the 1% daily limit with the usual margin. Requests as soon as the balance after a closed trade allows; no trading while a request is processed, money 5 / 2 working days later, $15 transfer below $500 (as the plan).
**Stage 1** (2016-23, slow, seed 1801, 200 histories, 57% edge): 60 random settings (seed 1) in order I I F. Killed if none reaches the plan's year-1 average and payout chance.
**Stage 1b** (seeds 1802-1804): best 6 settings x the four orders. Goes on: payout chance not lower, typical first payout not more than 1 day later, year-1 average at least +5%. Highest year-1 average.
**Stage 2** (seeds 1811-1816, both periods, slow and quick): the same three checks in all four 57% cells; full and bad edge year-1 average not lower. Then information at $99.
**Gift arm G** (arithmetic on the plan's own histories): first fee $60.06 and the first payout x 90/80 if it comes from the first account. Reported, no pass needed: same account, same trading, only cheaper.
Command: `COSTLIM=1 uv run python -u -m scripts.cfdgifts_20261227 s1 | s1b | s2 | gift | zero`

## Result: LABS 003 KILLED at stage 1; the first-purchase gifts help
Best of 60 settings (2016-23): payout chance 42.0% against 67.5%, year-1 average $1,565 against $2,753; day 25 against 46. Nobody reached the plan on chance or year 1.
Gift arm (800 histories, repeated identically): typical first payout $444 -> $483 (2016-23), $451 -> $503 (2024-26); year-1 average +$41 / +$43; chance and day unchanged.
Zero: 0 rolling 30-day windows meet 7 days of +0.25% together with the 15% rule (at 0.7% and 0.9% risk).
