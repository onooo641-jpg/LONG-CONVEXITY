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
