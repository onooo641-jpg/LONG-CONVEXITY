# #877 Profit levers at Lucid, Topstep and DayTraders under the corrected model (pre-registered 2026-12-08)

## Why
After FILLBAR, the friend's strategy earns about $1–4K/yr per account and Jx's five own streams about $12.9K/yr on 5 Lucid
accounts. Jx (2026-12-08): "Yes [test smaller risk sizes] also find ways to increase profits on the other firms such as
lucid and daytraders as well". Earlier sizing work (#863, #864, #847) used models from before FILLBAR/AUDITW, so it is
redone here. More strategy settings are not searched again (#875: none beat W or the original).

## Common model
- Friend's strategy: the #875 pipeline (AUDITW C1–C5, `certain_only`, strict fills; each window the worse of on-time and
  1 minute late). W = `ltf_sweep#868W`, original = `ltf_sweep` defaults.
- Own streams: the #829 book with through entries (the #850 planning basis), Lucid micros $1.00.
- Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (kill-only: HOLDOUT has been looked at many times).
  JUDGED 2021-01..2026-10 is reported for plans.
- Firms: Lucid and Topstep as `A.FIRMS_COST` (Lucid CrossTrade $49/mo, Topstep API $14.50/mo, FX 1.5% on positive
  years). DayTraders EOD 50K at $99 with the minimum-activity rule (`scripts.dt_activity_847_20261202.eod(99, True)`),
  no extra API fee (CrossTrade is charged once, at Lucid; a DayTraders-only plan pays $588/yr more).

## Part A: friend's risk per trade (W and his original), per firm (Lucid, Topstep, DayTraders EOD $99)
- Risk ∈ {$600, $900, $1,100, $1,300}. Current: $1,300 (Lucid, Topstep; #863), $900 at DayTraders (#847).
- **Pick** per strategy and firm: the risk with the best VALIDATE. **Adopt** it only if its SEARCH ≥ the current risk's
  SEARCH and its HOLDOUT ≥ the current risk's HOLDOUT; otherwise keep the current risk.
- Then the better strategy per firm = the higher VALIDATE at its adopted risk.

## Part B: own streams' risk per trade at Lucid (#850 model)
- Risk ∈ {$900 (current), $1,100, $1,300}, trades scaled by risk/900 and commission re-costed from contracts.
- **Pick:** the best VALIDATE with cash ≤ $5,000 (the plan's cash bar; #864's 1.5× filter is retired because Jx asked for
  every profit lever and $5,000 is the bar every plan uses). **Adopt** if SEARCH and HOLDOUT ≥ $900's.

## Part C: own streams at DayTraders EOD $99, packing streams per account (activity rule)
The activity rule (4 days ≥ $200 per rolling 30) hurts one-stream accounts. Packing several streams into one account
trades more days. Only streams that never overlap in time are packed, because the model cannot add open losses across
overlapping trades (NQ and ES both trade LONDON and NY). Variants, 5 accounts each:
- C1 one stream per account at $900 (current, #847);
- C2/C3/C4 each account trades the three NQ streams (ASIA, LONDON, NY) at $450 / $600 / $900 per trade (ES streams
  not used).
- **Pick:** the best VALIDATE with cash ≤ $8,000. **Adopt** if SEARCH and HOLDOUT ≥ C1's.

## Part D: combined plan (information, no pass/fail)
Lucid 5 own streams (Part B pick) + DayTraders 5 accounts (Part C pick) + n ∈ {0, 1, 3, 5} Topstep accounts on the
friend's strategy (Part A pick for Topstep), anti-hedge across every account (`no_cross_hedge`), CrossTrade once.
JUDGED and HOLDOUT $/yr, cash, plus the same figures with a provisional 22% selection-luck haircut (SELBIAS's Lucid
figure; the own streams' haircut is unmeasured).

## When each input is known
Risk, packing and firm choices are fixed before any trade; each trade's size is set from its stop distance at entry.
Accounts, breaches and payouts act on trades as they close (and open P&L where the firm's rule does). Anti-hedge
drops a later order that would oppose an open one, using only orders already live. No trade is chosen by outcome.

## Execution
`uv run python -m scripts.profit_levers_877_20261208 | tee docs/jx_runs/profit_levers_877_20261208.txt`; re-run once and
confirm identical; ledger LEV877; CANDIDATES #877.

## Addendum A (2026-12-08, mechanical, before any Part C result)
The first run stopped at Part C: `recycle()` refuses more than one trade per trading day for end-of-day limits. The three
NQ streams never overlap (the run printed 0 overlapping trades), so each packed account's day is collapsed into one row:
P&L summed; the day's worst open loss = max(0, max over trades of (adverse move − closed P&L earlier that day), worst
closed-P&L dip). This is exact for non-overlapping trades. Parts A and B (already printed) are unchanged; rules unchanged.

## Addendum B (2026-12-08, mechanical)
Part C printed all four variants, and none met the $8,000 cash bar in every window (C1 needs $19,337 in SEARCH). The pick
step then had no candidate and crashed. Per the rule's intent, no qualifying variant means the current choice (C1) is
kept. Code changed only for that empty case; Part D then runs with C1.

## Result (2026-12-08; `docs/jx_runs/profit_levers_877_20261208.txt`, re-run identical; ledger LEV877)
- **A:** keep $1,300 at Lucid and Topstep for both strategies; smaller risk is lower in VALIDATE everywhere. At DayTraders
  the friend's strategy loses in SEARCH at every risk (W also in HOLDOUT); W $600 is "adopted" by the rule there but is
  negative in two windows, so DayTraders is not used for the friend.
- **B:** keep $900 under the $5,000 cash bar. $1,300 is higher in every window (VALIDATE $13.8K vs $13.7K, SEARCH $4.8K vs
  $3.9K, HOLDOUT $19.5K vs $11.8K) but needs $5.8K cash in HOLDOUT. Jx then allowed about $10K of cash (2026-12-08,
  after seeing this): under that bar $1,300 is the pick; recorded as Jx's decision, made after the result.
- **C:** no variant meets the $8,000 cash bar; keep C1. DayTraders loses in SEARCH (−$3.5K/yr) for every variant.
- **D (information):** Lucid 5 own ($12.2K / $11.2K) + each Topstep W account (+$3.4K / +$2.2K) is the best use of
  about $10K of cash: 3 Topstep accounts → ≈ $22.3K / $17.8K a year on ≈ $8.5K cash (≈ $14–17K after a 22% haircut).
  W at Topstep loses in SEARCH 2016–20, so this rests on the post-2021 period.
