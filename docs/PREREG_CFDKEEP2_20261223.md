# CFDKEEP2: make Blueberry and FXIFY usable (Jx: "don't skip it", 23 Dec 2026)

## Facts (official pages)
- **Blueberry** (help 9550892, 8 Oct 2026): an EA qualifies only if you wrote the code yourself, own the strategy, and have support's consent
  first. Jx's EA was written by an AI assistant, so it is not claimed as self-written. Trades placed by hand need no consent. No index commission
  (help 9715159).
- **FXIFY** Pay Later (fxify.com/pass-now-pay-later): the $5 entry also buys the $200K account; activation $1,029 only if passed; same percentages
  (5% target, 4% daily, 8% trailing). The checkout offers an "All-In (Commission Free)" feed; US100 spread unread. EAs permitted.

## Part B: Blueberry by hand (OD575 f0.125 k8, risk 0.75%/0.75%, sizing 8, unchanged)
Same signal (sign of the 09:35 close minus the 09:30 open), known at 09:35. A person enters D minutes later at that minute's close, D = 1, 2, 3,
with the stop and target distances unchanged, and closes at 15:55 (as the bot) or at 12:00 New York (01:00 Malaysia in winter).
Stage 1 on 1-minute bars (kill only): a cell dies if 2024-26 < $10K/yr or $/yr / cash < 2 or 2016-20 < 0. D = 0 at 15:55 is the reference.
Stage 2 (only survivors): 2024-26 ticks with the same quote rule. Verdict cell fixed now: **D = 2 min**; 15:55 and 12:00 judged separately.
No strategy setting is changed or chosen here.

## Part F: FXIFY Pay Later 200K (buffer 2%, sizing 4, risk 0.75%/0.50%, unchanged)
Ticks 2024-26 at 0, 1, 2, 3 points of extra round-trip spread in both phases (1 point = $1 per $1/point lot, `CFDCOMM_EVAL=1`).
Pass at 0 extra: >= $10K/yr, ratio >= 2, 2016-20 >= 0. Output also gives the largest extra spread that still passes.
Regression: the 100K must give 12,384 and Blueberry on ticks 11,436.

## Results (23 Dec)
**Part B: KILLED at Stage 1.** Verdict cells (D = 2): $3,534/yr to 15:55 and $6,960/yr to 12:00, both under $10K. +3 min to 15:55 shows $17,376, but
neighbours at $3.5K and $10.6K show the spread between cells is noise; it is not adopted and no Stage 2 was run.
```
Part B: Blueberry 1-Step 100K by hand, 1-minute bars (2024-26 / 2021-23 / 2016-20 $/yr, cash 2024-26)
  entry +0 min, flat 15:55     20,740    21,930    10,881  cash   3,025  1st pay 104/233 d, never 15%  trades 3010, shifted 0
  entry +1 min, flat 15:55     10,588    13,533     6,051  cash   3,630  1st pay 124/259 d, never 0%  trades 3010, shifted 1
  entry +2 min, flat 15:55      3,534    11,100     8,953  cash   3,025  1st pay 147/259 d, never 0%  trades 3010, shifted 2
  entry +3 min, flat 15:55     17,376    11,155    10,605  cash   3,025  1st pay 91/169 d, never 0%  trades 3010, shifted 2
  entry +1 min, flat 12:00      6,723     5,799     5,103  cash   3,025  1st pay 116/227 d, never 11%  trades 3010, shifted 1
  entry +2 min, flat 12:00      6,960     9,072     8,890  cash   4,235  1st pay 155/318 d, never 0%  trades 3010, shifted 2
  entry +3 min, flat 12:00     16,839     8,762     9,149  cash   1,815  1st pay 117/184 d, never 0%  trades 3010, shifted 2
```
**Part F: PASS** at 0 extra ($25,212, ratio 6.1, 2016-20 $11,144) and at every spread tested up to 3 points. The +6 row was added after the first run as
context (third-party $6/lot raw fee). Repeat run identical. Limits: FXIFY's 2-minute news rule is not modelled; device/VPS policy unread; whether
Pay Later offers the All-In feed is unread but no longer decides the result. $/yr is not monotone in spread (18.5K, 19.0K, 19.9K): path noise.
```
Part F: ticks 2024-26, extra round-trip spread in points, both phases (2024-26 / 2021-23 / 2016-20 $/yr, cash 2024-26)
  Blueberry 1-Step Classic 100K official lev8 pd   +0 pt    11,436    21,930    10,881  cash   5,445  1st pay 114/229 d, fees 1,815, never 18%
  FXIFY PNPL 1-Step 100K official lev4 buf2        +0 pt    12,384    13,176     5,389  cash   2,296  1st pay 107/229 d, fees 579, never 16%
  FXIFY PNPL 1-Step 200K official lev4 buf2        +0 pt    25,212    26,849    11,144  cash   4,136  1st pay 107/229 d, fees 1,039, never 16%
  FXIFY PNPL 1-Step 200K official lev4 buf2        +1 pt    18,463    26,855     6,871  cash   3,112  1st pay 114/235 d, fees 1,039, never 16%
  FXIFY PNPL 1-Step 200K official lev4 buf2        +2 pt    19,007    15,838     1,684  cash   5,175  1st pay 118/242 d, fees 1,044, never 18%
  FXIFY PNPL 1-Step 200K official lev4 buf2        +3 pt    19,897     7,619     2,766  cash   5,180  1st pay 120/242 d, fees 1,044, never 18%
  FXIFY PNPL 1-Step 200K official lev4 buf2        +6 pt    14,434    13,628     2,811  cash   4,151  1st pay 130/267 d, fees 1,044, never 19%
```
Bugs found while running (before any figure was used): an imported module rewrites sys.argv (now an env var); pool workers reused already-shifted
signals (two rows were identical), fixed by keeping the original signal list.

**Superseded for FXIFY (23 Dec):** these figures ignore its news rule. See docs/PREREG_CFDNEWS2_20261223.md ($14,892, fails at $6/lot).
