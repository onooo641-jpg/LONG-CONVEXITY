# CFDAHEAD (25 Dec 2026): trade bigger on the funded account once four fees ahead, at the other CFD firms

Jx: at least 10% more profit, no more capital, no slower payout, not only FundingPips. The rule that passed at FundingPips $10K (CFDFRISK Addendum B), unchanged, at every other firm whose own rules leave room.

- **Rule:** funded trades keep today's size until payouts received minus all fees paid at that firm reach **four challenge fees**. From then on funded risk and the size cap are both multiplied by m, the cap never above the limit below. One-way. Challenge unchanged. Known in time: money already moved.
- **Arms:** m = 1.25, 1.5, 2.
- **Highest size cap allowed here** (multiple of the account; official leverage in brackets, from `backtest/rules_register.py`): Venus 20 (1:200), Finotive 1-Phase 12 (12.5x notional limit), Blueberry Prime 8 (1:10), WSFunded 8 (1:20, kept at 8 because its trading-day rule is unread), BrightFunded 12 (1:20), FTMO Swing 9 (1:15), AIFO 20 (40% margin rule at 1:50), CMC 20 (1:20 is our own cap), Audacity 12 (1:100).
- **Highest risk allowed:** 2.0% (WSFunded's limit is 2.5% per idea, Finotive's strike is at 2% floating, so Finotive is capped at 1.5%).
- **Left out:** Blueberry Flex and FXIFY (1% per-idea limits), Finotive Pro (its month-31 volume rule), FundingPips (done).
- **Sizes:** the published one ($100K) and $10K, with that size's real fee.
- **Data and costs:** 57% share, stop slips from ticks, 1 point worse fills, FX 0.985, 4-week shuffles, 148 weeks. The first payout can't change (events up to the switch are asserted equal).
- **Stage 1 (choose m per firm, 2016-23 only, seeds 61, 62):** highest profit relative to today, averaged over both sizes, among arms not below today in the bad-stops stress (1% of stops lose 2.5 times the plan). Firms whose best arm gains under 10% stop here.
- **Stage 2 (fresh seeds 63-66, chosen m only), PASS per firm and size if in BOTH markets:** profit at least +10%; typical and bad-case (95%) own cash not higher; first-year typical not lower; share in the red after a year at most 1 point higher; full edge higher; half edge not lower; bad-stops stress not lower (average of both markets).
- Eighteen firm-size cells are judged, so a pass by a hair is weak evidence; the size of the gain is reported.
- Discretionary clauses stay a risk: FTMO "overleveraging", BrightFunded "steady position sizes", Audacity "lot-size abuse". No size-up after losses anywhere: the switch follows payouts only.

## Result (seeds 61-66): PASS only at Venus
Venus $100K x2: $38,199 -> $62,320 (+63%) and $37,231 -> $61,710 (+66%), same days and own cash. No proof that Venus pays, so this is not counted as the answer. WSFunded (+9%) and BrightFunded (+7%) stopped at stage 1. Finotive +18% to +25% but more own cash; Blueberry Prime 0% in 2024-26; FTMO, AIFO, CMC, Audacity lower first year or more own cash: FAIL.
