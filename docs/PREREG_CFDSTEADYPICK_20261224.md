# CFDSTEADYPICK (24 Dec 2026): can more of the edge survive?

Question (Jx): can we improve the 53%? The drop comes from picking one best setting. Same data, 210 settings and 3,432 splits (7 years to pick, 7 to measure) as CFDPROOF. Kill-only screen on trades; no dollar claim.

- **Ways to pick, using the first half only:** TOP1 = highest t (CFDPROOF). TOP5 / TOP10 / TOP20 = the average of the 5 / 10 / 20 highest t (one setting per account, spread over accounts). SMOOTH = the setting whose own and neighbouring settings (one step in entry, stop, target) have the highest average t.
  ALL0935 = every 09:35 setting, no picking. BOT = the present setting, always.
- Run twice: all 210, and only stops of at least 0.10 (105 settings), because tighter stops need more leverage than most firms allow.
- **Measured on the other half:** average result ÷ risk, share that survives, share of splits at or below 0.
- **Rule, fixed now:** a way is worth pricing on accounts only if, with stops of at least 0.10, its other-half average is at least 10% above BOT's **and** at or below 0 in no more splits than BOT. A higher surviving share alone is not an improvement: it can come from a lower start.
- Known in time: picks use the first half only. BOT was chosen with knowledge of 2016-23, so its own figure is flattered.

## Result (24 Dec): no way qualifies, nothing changes
- Stops of at least 0.10 (140 settings; the "105" above was a counting slip, the rule is unchanged): other half TOP1 +0.123 (61%), TOP5 +0.109, TOP10 +0.100, TOP20 +0.093, SMOOTH +0.149 (77% survives, <= 0 in 2.8%), ALL0935 +0.114, BOT +0.175. None is 10% above BOT -> **FAIL**.
- All 210: SMOOTH +0.145 (77%), TOP1 +0.123 (53%).
- Added after the first run, description only: SMOOTH on all 14 years picks 09:35 / 0.125 / 10x; the bot's setting ranks 4th there, so it is not a lonely lucky spike.
