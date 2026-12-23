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

## Results (23 Dec; repeat run identical)
```
Ticks 2024-26; $/yr 2024-26 / 2021-23 / 2016-20, cash 2024-26
  Blueberry 1-Step Classic 100K official lev8 pd   H0 +0    11,436    21,930    10,881  cash   5,445  1st pay 114/229 d, fees 1,815, first 2,884, never 18%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H1 +0    11,436    21,930    10,881  cash   5,445  1st pay 114/229 d, fees 1,815, first 2,884, never 18%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H2 +0     8,248    10,832     5,930  cash   6,655  1st pay 162/289 d, fees 3,630, first 6,455, never 25%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H0 +0    25,212    26,849    11,144  cash   4,136  1st pay 107/229 d, fees 1,039, first 7,600, never 16%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H1 +0    25,212    26,849    11,144  cash   4,136  1st pay 107/229 d, fees 1,039, first 7,600, never 16%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H2 +0    12,452    11,219    10,034  cash   5,190  1st pay 146/295 d, fees 2,068, first 12,327, never 25%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H1 +1     9,165    23,158     1,978  cash   5,445  1st pay 124/233 d, fees 1,815, first 3,177, never 18%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H1 +2     9,303    15,408    -3,067  cash   4,840  1st pay 134/246 d, fees 1,815, first 3,405, never 21%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H1 +3     8,389     7,216    -3,525  cash   4,235  1st pay 132/241 d, fees 1,815, first 2,866, never 25%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  Blueberry 1-Step Classic 100K official lev8 pd   H1 +6     3,045     6,272   -12,265  cash   7,260  1st pay 179/299 d, fees 3,025, first 5,165, never 29%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H1 +1    18,463    26,855     6,871  cash   3,112  1st pay 114/235 d, fees 1,039, first 6,739, never 16%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H1 +2    19,007    15,838     1,684  cash   5,175  1st pay 118/242 d, fees 1,044, first 7,478, never 18%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H1 +3    19,897     7,619     2,766  cash   5,180  1st pay 120/242 d, fees 1,044, first 6,364, never 18%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
  FXIFY PNPL 1-Step 200K official lev4 buf2        H1 +6    14,434    13,628     2,811  cash   4,151  1st pay 130/267 d, fees 1,044, first 7,523, never 19%  2024-26: 12 of 727 trades in window (0 winners), most in 14 days 2
```
**FXIFY 200K: PASS** ($25,212, 6.1x, 2016-20 $11,144); at $6/lot $14,434. H2 stress $12,452 (2.4x) at $0. 12 of 727 trades exit in a window, 0 winners, at most
2 in any 14 days, so H1 = H0. **Blueberry** trading daily also passes at $0 ($11,436, 2.1x), but its rule expressly counts stop hits, so the skip-days setting
(CFDNEWS2, $15,030) stays: it was a pre-registered pass and complies with the letter of the rule. The gap between the two is path noise, not an edge.
Limits: exit minute from bars; JOLTS/Conference Board/UMich dates estimated; unscheduled news and speeches not covered; FXIFY 15:43 flat not priced.
