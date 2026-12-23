# PREREG FINFLEX: Finotive Futures "Flex" 50K (23 Dec 2026)

**Why.** New plan, not the 1-Step that failed on 9 Dec. Its public rules resemble LucidFlex: no daily limit, no buffer, no
consistency once funded. **Search gate:** new product at a known firm; payer = failed evaluations; Malaysia not on either restricted list;
own bots allowed (ownership check); data in the repo.
**Rules.** Official home page (search extract, page age ~130 days): 1-step 50K, 40% consistency in the evaluation only, no daily
limit, trailing drawdown that locks just above the start; funded: no buffer, 5 profitable days + 1% ($500) new profit per payout,
90% split, minimum $250; $240 list, $72 with the holiday code. From the firm's general 50K tables, assumed for Flex: target $3,000, drawdown
$2,000 end-of-day trailing, 4 minis / 40 micros. **Unknown, priced as follows:** payout cap $2,000 then $2,500 as the 1-Step
(base), or none (context); profitable day >= $125; ends (live) after 5 payouts; commission $1.88 per micro (base), $1.24 (context).
**Method.** As FINOTIVE 9 Dec: 5 accounts, Z / W / five session streams x $900 / $1,300, corrected engine, worse of on-time and 1 minute late;
choose on 2021-23. **PASS:** 2024-26 >= $3,000/yr, 2021-23 >= 0, cash <= $15,000 at the $240 list price and $1.88. Context: $72 price, no cap,
$1.24, one account. A pass still needs the unknowns read before any money.

## Result (23 Dec): FAIL
Chosen on 2021-23: W $1,300, 5 accounts, $240, $1.88: 2021-23 -$5,733/yr, 2024-26 -$20,113/yr, cash $62,609. $72 price +$13,663 / +$4,193; $1.24 commission -$15,925 (2024-26);
closed-P&L limit -$800; coin flips median -$5,129. `uv run python -u -m scripts.finflex_20261223` -> `docs/jx_runs/finflex_20261223.txt`.
