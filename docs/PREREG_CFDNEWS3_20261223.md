# CFDNEWS3: trade every day, apply the news rule only to trades that break it (23 Dec 2026)

Jx: the firms cannot restrict that much when the trade is not aimed at news. Correct that CFDNEWS2's skipped days were our choice, not the rule.
**Official facts.** Blueberry 9715375: holding is not listed as a violation; opening, closing, or a stop/target hit within 2 minutes of red news is, whatever the
intent; that profit is removed at payout; 3+ such trades in one payout request void it and reset the account; repeated periods may breach.
FXIFY Pay Later page: "Restricted two minutes before and after applicable news releases"; penalty not stated; its FAQ names three account-failing
rules (daily, max, 1% per symbol) and news is not among them. On other FXIFY plans a review site says holding is allowed and window profit is not counted.
**Rule.** Bot trades every day (entry 09:35, never in a window). News list = CFDNEWS2 N2 (10:00) and FOMC decisions/minutes (14:00). A trade whose exit
bar is within 3 minutes of the release (1 minute wider than the rule, for bar timing) is a violation. It is identified from its own exit; no trade is dropped.
- H1 (**verdict cell**): a violating winner counts zero profit, a violating loser keeps its loss, both phases. Applied to equity at once (stricter than at payout).
- H2 (stress): every violating trade kills the account (daily-limit loss), any phase.
- Blueberry also: number of 14-day periods with 3+ violations (void rule).
Ticks 2024-26 at $0, then +1, 2, 3, 6 points as context. Bar: 2024-26 >= $10K/yr, ratio >= 2, 2016-20 >= 0; Blueberry: no 14-day period with 3+ in 2024-26.
