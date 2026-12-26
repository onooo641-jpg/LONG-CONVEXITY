# CFDNOISE (26 Dec 2026): a second, later trade on days when the bot has none open

**Where it comes from:** CFDEDGE group C, seen on 2016-23 only (t 2.0 and 2.1, below its bar). This is a new question with one fixed rule, no choices left, decided on unseen data.
**Rule (published: Zarattini, Barbon, Aziz 2024; nothing tuned).** At 10:00, 10:30 ... 15:30 New York, if the bot has no trade open (messy morning skipped, or stopped earlier that day) and has not made this second trade today: if the last price is above max(open, yesterday's 15:55 close) x (1 + average |move from the open| at that minute over the last 14 days), buy; below min(...) x (1 - ...), sell. Stop 0.125 x 20-day median range, target 8 stops, close 15:55, cost 0.0075%. At most one a day. Everything is known at the minute before the entry.

**Stage 1, unseen data:** NQ 2010-15 and NQ January 2024 - October 2026. Continue only if the extra trades (messy and after-stop together) average above 0 in both, and t >= 2.0 on both together. S&P and Dow 2010-26 are reported, not used. Also reported: entering one minute later, double cost, and 25 instead of 14 days / marks every 15 minutes (neighbours).
**Stage 2, accounts (only if stage 1 holds):** all eleven $10K accounts, corrected engine, the second trade priced at the smaller of 57% and (unseen average / 2016-23 average) of its edge and 1 point worse. Official limits: planned losses of both trades together stay inside the daily limit; the second trade is never bigger than the first of that day. FundingPips' 2% daily limit leaves no room after a stop, so only messy mornings there. News windows as for the bot. Not worse by `cfdfair.worse()` and profit +3%, new shuffles, both markets, slow and quick, full and bad edge.
**Stage 3:** ticks for 2024-26 and the MT5 build before it is used.

## Result (26 Dec 2026): FAIL at stage 1
Unseen NQ years together +0.049 stops a trade, t 0.55 (2010-15 +0.066, 2024-26 +0.027), against +0.182 on the years where it was found; one minute later or double cost: zero. No account test. The 2016-23 result was luck of looking.
