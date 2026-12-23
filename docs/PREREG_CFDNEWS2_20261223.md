# CFDNEWS2: Blueberry and FXIFY with the bot sitting out news days (23 Dec 2026)

Why: Jx says Blueberry approves the bot. Both firms restrict news trading (Blueberry 1-Step: "High Impact News Trading: No"; its Flex page defines
that as no open/close within 5 minutes; FXIFY Pay Later: 2 minutes each side). Neither was priced.
**Rule:** no trade on a listed day (EA `InpNewsHold` = true with a date file). The list is known before the open.
- N0: no list (must reproduce Blueberry 11,436 and FXIFY 200K 25,212).
- N1: ISM Manufacturing, ISM Services (10:00), FOMC decisions and minutes (14:00).
- N2: N1 + JOLTS, Conference Board, UMich x2 (`cfdscale.calendar_days`, weekday approximations) + FOMC. **Verdict cell: N2.**
Ticks 2024-26, commission $0 (Blueberry) and $0 / $6 (FXIFY 200K). FOMC dates: `fomc_hist.json` (2016-20), `fomc_calendar.json` (2021-26).
Bar: 2024-26 >= $10K/yr, $/yr / cash >= 2, 2016-20 >= 0. Limits: other high-impact items in the session (Powell speeches, unscheduled news) and
exact JOLTS/Conference Board/UMich dates are not in the list.

## Results (23 Dec; repeat run identical)
Official rule read after the run (help 9715375, 19 Nov 2026): no open, close, pending trigger, change, or stop/target hit within 2 minutes of red news;
3+ such trades in a payout request void it and reset the account. Skipping the day complies for every listed event.
```
Ticks 2024-26; $/yr 2024-26 / 2021-23 / 2016-20, cash 2024-26
  Blueberry 1-Step Classic 100K official lev8 pd   N0 $0/lot    11,436    21,930    10,881  cash   5,445  1st pay 114/229 d, never 18%  skipped 0 of 2990
  Blueberry 1-Step Classic 100K official lev8 pd   N1 $0/lot    11,253    25,240     9,975  cash   3,842  1st pay 99/220 d, never 24%  skipped 382 of 2990
  Blueberry 1-Step Classic 100K official lev8 pd   N2 $0/lot    15,030     4,937     5,267  cash   3,630  1st pay 122/238 d, never 0%  skipped 886 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N0 $0/lot    25,212    26,849    11,144  cash   4,136  1st pay 107/229 d, never 16%  skipped 0 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N1 $0/lot    15,815    30,779    19,459  cash   2,164  1st pay 121/191 d, never 20%  skipped 382 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N2 $0/lot    14,892     9,385    11,738  cash   3,112  1st pay 152/305 d, never 22%  skipped 886 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N2 $6/lot      -674     2,844    -1,898  cash   4,151  1st pay 218/443 d, never 18%  skipped 886 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N2 $1/lot    13,532    11,061     1,130  cash   3,112  1st pay 148/304 d, never 19%  skipped 886 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N2 $2/lot     3,638    10,134     2,412  cash   4,151  1st pay 156/405 d, never 18%  skipped 886 of 2990
  FXIFY PNPL 1-Step 200K official lev4 buf2        N2 $3/lot     2,856     6,983     1,386  cash   4,151  1st pay 164/405 d, never 18%  skipped 886 of 2990
  Blueberry 1-Step Classic 100K official lev8 pd   N2 $1/lot     8,663     3,971     3,065  cash   4,235  1st pay 122/252 d, never 3%  skipped 886 of 2990
  Blueberry 1-Step Classic 100K official lev8 pd   N2 $2/lot     9,619     6,795      -972  cash   4,235  1st pay 127/258 d, never 0%  skipped 886 of 2990
```
**Blueberry N2: PASS** ($15,030, 4.1x, 2016-20 $5,267), thin: +1 point gives $8,663. **FXIFY 200K N2: PASS only commission-free** ($14,892, 4.8x, 2016-20 $11,738);
+1 point $13,532 passes, +2 $3,638 and $6/lot -$674 fail. This replaces CFDKEEP2's "passes at $6/lot", which ignored the news rule.
The $1-3 rows were added after the first run as context. FXIFY preset flattens at 15:43 (Friday rule); that 12-minute change is not priced.

**FXIFY superseded (CFDNEWS3):** skipping whole days is stricter than its rule. Trading daily: $25,212.
