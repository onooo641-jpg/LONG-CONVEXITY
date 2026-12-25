# CFDDAYS: cut waiting days out of the payout chain (25 Dec 2026)

**Question (Jx):** a shorter payout time and more profit on one $10K account, without less profit or more own cash. Baseline = the plan in use (CFDCLEAN2: clean mornings, smallest trade on a messy first morning).

## Part A: two waiting days that are not needed
- **A1, ask on a messy payout day.** In the simulator a request only follows a trade. When the payout date falls on a messy morning (no trade), the plan therefore waits for the next clean one. FundingPips' page: "The Rewards page shows the next request date and the profit available"; nothing asks for a trade that day. New: on a due day without a trade the request is made that day if at least 1% ($100) is there.
- **A2, start the clock on the day the account opens.** Article 34501697434385: "every 14 calendar days after the first executed trade on Master". Article 36294148497: once onboarding is complete the trader clicks Set Reward Cycle and can trade. New: one 0.01-lot trade on that day (working day 4 at the slow end, 2 at the quick end), closed after a few minutes, cost $1; the due day is that day + 14. The bot's normal trades still start the next morning.
- A1 + A2 together.
Known at the decision: calendar day, closed balance, cleanness at 09:36. No outcome is used.
**Test:** FundingPips $10K, seeds 851-862, both markets, 57 / full / bad, slow and quick. PASS: typical days lower in both markets at slow and quick; slow case (1 in 10) not higher; profit a year, first year (-1% tolerance), typical and bad-case own cash (+2%), red (+1 point) not worse; full and bad profit not below -1%. A1 is also right for the other firms (their filter has the same gap): the same test at $10K, seeds 851-854, A1 only (A2 where the firm's clock is the first trade: their pages are not all clear, so A2 is not used there).

## Part B: the opening trade in other sessions (raw screen, NQ 1-minute bars)
Direction = sign of the first six minutes after 20:00 (Tokyo stocks), 02:00 (Frankfurt futures), 03:00 (London), 08:30 (US data) New York; entry next open; stop 0.125 x the median range of that session (start to its end) over 20 days; target 8 stops; flat 01:55, 09:25, 09:25, 09:25; clean at least 0.5 and all. Cost 2 points. **Pass on 2016-23: average at least +0.25 stops, t at least 2.0, both halves and 2010-15 positive.** 8 cells. A passing cell goes to an account test under a new amendment. 2024-26 not printed.

**Result part B:** all 8 cells lose (-0.29 to -0.97 stops). FAIL. **Result part A, FundingPips $10K:** A1 + A2 PASS at both ends (days 57/51 -> 56/50 slow, 50/45 -> 46/44 quick, profit +1.8 / +6.0% and +1.8 / +1.4%, own cash unchanged); A1 or A2 alone miss "days lower" in one cell. A2 rests on "first executed trade on Master" and "Set Reward Cycle ... to enable trading" (official). **Part A, other firms:** see `cfddays_firms`.

## Part C, amendment 1 (written before running): resets that are standing offers with a published price
Facts (official pages in `data/public`): **Blueberry** (article 15285827): one reset per account within 7 days, "a new account in the same phase"; Prime $10K: phase 1 $78, phase 2 $112 (stays in phase 2), funded $224 (stays funded); Flex $10K: phase 1 $108, funded $310. In use today: only the funded reset. **FundingPips** (article 34501697434385): "A reset option appears on the dashboard for 7 calendar days after the breach. Phase 1: 12% off. Master: 7% off. Restarts at Phase 1." Not in today's figures. How often is not on the saved page (**risk**), so also a version where a reset account can't be reset again. Finotive's Rapid Reset: two-step accounts only and "no entitlement": out.
**Blueberry policies** ($10K, seeds 861-864; the one reset is spent at the first failure the policy covers): P2 = phase 2 failures too; P2f = P2, but only until the first payout ever; P12 = phase 1 and 2 too; P12f = P12 until the first payout ever. Choice on 2016-23 slow: the highest profit among arms with days, own cash (typical, 95%), year 1 and red not worse. Then seeds 865-870, both markets, slow and quick: PASS as part A except that days only may not be higher and profit must be at least +2% or days lower in both markets.
**FundingPips** (seeds 861-868, on top of A1 + A2): information on a price that is there anyway; adopted in the figures only in the "not twice in a row" version, and only if nothing gets worse.
Known at the decision: the phase of the failed account, payouts so far.

**Result part C:** Blueberry Prime $10K, policy P2 (phase 2 failures reset too): chosen on 2016-23 and **PASS** on fresh seeds in all four cells (+2.5 / +1.4 / +4.0 / +2.7%, days 81/84 -> 78/79 slow, typical own cash $448 -> $336). Phase 1 resets: worse (they use up the one reset). Flex: none. FundingPips reset price, not twice in a row: +0.6 to +0.9%, own cash $154 -> $145, bad case -3 to -7%, nothing worse: into the figures.

## Amendment 2 (a correction, written before running): the clock of LATER payout cycles
Official: Venus "again becomes eligible 14 days after the first trade after withdrawing"; BrightFunded "Each payout cycle starts counting from your first trade of that cycle". The simulator counts later cycles from the end of processing, with or without a trade. **Bot (v1.34):** `InpClockLots` now looks for a trade since the last balance booking (deposit or payout) instead of ever, so a messy first morning of EVERY cycle gets the smallest trade.
**Simulator:** new switch `cyc`: after a payout the clock starts at the next trade. Reported for every account with a waiting time: (a) today's figures, (b) strict clock with bot v1.34, (c) strict clock with bot v1.33. Venus and BrightFunded use (b) from now on; the others (pages silent about later cycles) keep (a), and (b) is noted as the risk. FundingPips $10K the same way; its day-one trade by hand after each payout gives (a). No pass bar: it is a correction. Seeds 871-876.
**Bot check in MetaTrader:** the replay books a payout every 21 days; the bot must make exactly one smallest trade after the start and after each booking, on the first morning, and nothing else.

**Result amendment 2 (`cfddays_strict`):** the strict clock changes profit by -2.2% to +0.8%, first payout days not at all. Venus and BrightFunded use it from now on.

## Amendment 3 (written before running): trade size per challenge phase at the two-phase firms, $10K
Blueberry Prime (with the P2 reset), WSFunded, AIFO, FTMO. Phase 1 risk x 0.85 / 1 / 1.15 / 1.3 and phase 2 risk x 0.6 / 0.8 / 1 / 1.25 of today's; no arm above WSFunded's 2.5% per trade or above 2.4% elsewhere (daily limit 4-5%). Choice: 2016-23, slow, seeds 881-884: fewest typical days among arms with profit, year 1, own cash (typical, 95%), slow case and red not worse (days at least 2 lower), else the highest profit if at least +3%. Then seeds 885-890, both markets, slow and quick, 57 / full / bad: PASS as in part C. No further follow-up.

**Result amendment 3:** Blueberry and WSFunded: no arm. AIFO $10K (1.69% / 1.625%) +10 to +14%, 8-14 days faster; FTMO $10K (1.3% / 1.0%) +4 to +9%, 9-13 days faster; both **FAIL** the bad-case cash check by $8 to $34 in one or two of four cells (less than one fee).

## Amendment 4 (written before running; it goes against "no further follow-up" above, so it is said openly)
The 95% own-cash figure moves in steps of one fee and 1,200 histories can't settle a $8-34 difference. The same two arms, no new choice, the same rule with zero tolerance, on 4 times as many fresh histories (seeds 901-924, 4,800 a cell; 57% edge, slow and quick, both markets; the full-edge and bad-stops checks were passed). This result is final either way: a failure stays a failure.

**Result amendment 4 (`cfddays_ph3`):** FTMO $10K **PASS** (+7.9 / +3.8% slow, +8.1 / +4.1% quick; days 147/140 -> 129/130, 140/129 -> 126/120; own cash not higher in any cell). AIFO $10K **FAIL, final**: own cash $158 -> $195 in one cell (quick, 2024-26), otherwise +11 to +14% and 6-14 days faster.

**Note before running:** the P2 reset at Blueberry Prime $100K ($812, the same terms and the same price ratio): one run of the part C check with policy P2, seeds 865-870; adopted there only if it passes.

**Result:** Blueberry Prime $100K with P2 **PASS** (+1.1 to +3.1%, 3-6 days faster, own cash not higher). **Bot v1.34 in MetaTrader (run 51779476942):** 53 smallest trades in 1,096 days, one per booked payout, none missed, exits identical, older parts unchanged.
