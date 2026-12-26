# CFDVERIFY: Finotive's payout cuts, WSFunded's days, CMC's commission (25 Dec 2026)

Jx: "Check finotive reliability and cmc and wsfunded questions and verify". Facts come from the firms' own live pages (25 Dec);
the runs below only put a price on them. No setting is changed, so nothing here can "pass" as an improvement.

**A. CMC commission: a correction, adopted whatever it does to profit.** CMC's own lesson "Spreads and trading costs" says the commission is
"$25 for every $1 million of position value each way, on every symbol" = 0.005% round trip (about 1.5 points at Nasdaq 29,919). The model had $0.
Before / after at $10K and $100K. The markup on some symbols is not published; an extra +1 point is shown as information.

**B. Finotive payout cuts (information).** T&C 7.13-7.26 let the firm cut a cycle's payout to 10%, or refuse it, after a review. Nobody publishes how often.
Each payout is independently cut to 10% with chance 0 / 10 / 25 / 50 / 100%, and separately paid at nothing with chance 25 / 50%. The profit
taken still leaves the account. Report the chance at which Finotive $10K earns less than the best other ready $10K accounts, and at which it loses money.
Not modelled: account closed at a refusal. The rule-based 2% floating-loss strike is already in the model.

**C. WSFunded (information).** The Ultra page and FAQ say 4 *trading* days (modelled); the shop box says "Minimum profitable days 4". Priced: today; 4 days of
at least 0.5% per phase; the same per phase and per payout; and funded accounts opened only on Wednesdays and Sundays (5 working days after the pass instead of 2).

**Known at each decision:** as in the base simulator; the cut is drawn after the request, the bot never sees it in advance.
**Data:** same 57% edge, 1 point worse, slow official times, pools 2016-23 / 2024-26, seeds 1361-1368 (1,600 histories a cell). A is repeated once (adopted).

## Written after the runs
- C, opening days: the FAQ states that funded accounts are activated only on Wednesdays and Sundays. That is an official wait, so it goes into the model as a correction
  (5 working days slow, 2 quick; was 2 / 1). It lowers WSFunded by 1-2%. It was listed above as information only.
