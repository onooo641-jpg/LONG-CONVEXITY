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
