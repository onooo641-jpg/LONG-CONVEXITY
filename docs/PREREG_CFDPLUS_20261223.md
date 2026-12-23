# CFDPLUS (23 Dec 2026): other bot settings in the challenge, paid resets, untried account types

Question: can the ready CFD accounts earn clearly more (A) if the bot uses a different stop/target in the challenge than when funded, (B) by using
Blueberry's paid reset, and (C) do three account types at cleared firms pass that were never priced on their current rules?

## Data and engine
US100 trade of the bot (direction of 09:30-09:35 New York, one trade a day, flat 15:55), 2016-2026, 200 resampled histories per pool (2016-23, 2024-26), engine of
CFDBIG with the target close, costs 0.0075% of price plus 0 / +1 / +2 points. Part A compares settings on 1-minute bars for all years on both sides
(ticks exist only for the adopted setting); parts B and C use the adopted tick record as in CFDVERIFY.

## Part A: challenge-only setting
- Grid: stop = f x 20-day median range, f in {0.0625, 0.09, 0.125, 0.175, 0.25, 0.35}; target = k x stop, k in {3, 5, 8, 12, none}. Funded phase keeps f 0.125, k 8 and its present risk.
- Accounts: Venus, Finotive 1-Phase, FundingPips Flex, FXIFY Pay Later 200K, Blueberry Flex, FTMO Swing (sizing 6), BrightFunded, WSFunded Ultra. Challenge risk in {0.5, 0.75, 1, 1.5, 2%}
  up to each account's present cap; the baseline gets the same risk choice.
- Choice: ONE setting for all accounts, the highest total on 2016-23 at +1 point (60 histories). No choice uses 2024-26.
- Adopt only if at 200 histories the total beats the baseline by at least 5% in both pools at +1 and +2, at least 6 of 8 accounts improve in both pools at +1, and no account's median cash rises by more than half.
  Then still needs a tick replay and an EA change with its own MT5 check before it is a PASS. Fail otherwise.

## Part B: Blueberry resets (help.blueberryfunded.com article 15285827)
Flex 1-Step 100K $835: a lost challenge can be reset once at $585; a lost funded account can be reset once at $1,670 and starts funded again. A reset account cannot be reset again. Policies:
none / challenge reset only / funded reset only / both. The policy is fixed in advance and applied at the loss. Adopt the best on 2016-23 (+1) if it also beats "none" by 5% on 2024-26 at +1 and +2.

## Part C: programs (bar: +1 point 2024-26 mean >= $10K, >= 2x median cash, <= 10% losing histories, 2016-23 >= 0, > 0 at +2). Risks chosen on 2016-23.
- **Blueberry Prime 2-Step 100K** $812: 8% + 6%, 4% daily, 10% static, no per-trade limit, 80%, every 14 days with 3 days of at least 0.5% per cycle; indices 1:10 (sizing 8 and 4); no trade on big-news days; with and without resets ($568 / $812 / $1,624).
- **FTMO 1-Step 100K** (EUR 499, modelled $549): 10%, 3% daily, 10% end-of-day trailing, best day at most 50% of total profit at the pass and at each payout, 90%, limits reset at each payout.
- **FTMO Instant 100K** (EUR 2,999, modelled $3,352, price from third-party pages): 3% daily, 10% trailing on closed balance, best day 30%, 90%, limit does not reset.
  FTMO programs use sizing 8 and 20 (index leverage on these types unread).

## When each input is known
Direction and stop: at 09:35 entry (previous 20 sessions and the first five minutes). Size and setting: phase of the account before the entry. Target close: live price against the balance before the trade.
Reset: after the breach. Payout request: closed balance and best day so far. News days: published calendar. No trade is dropped or merged by a later outcome.

## Costs of being wrong
Bars overstate fills against ticks; Part A therefore compares bars with bars. Results go to `docs/jx_runs/cfdplus_20261223.txt`.

## Addendum 1 (23 Dec, after Part B/C's first run, before this one)
Blueberry Prime 100K at sizing 8 passed with every reset policy; "funded reset" is best on 2016-23 (+1). Added: the same account at $200K ($1,462; resets $1,023 / $1,462 / $2,924), same bar,
resets none and funded; first-payout statistics (information only) for Prime and Flex with the funded reset. FTMO Instant buffer variants (0/5/10%) were added while coding, before any result.

## Addendum 2 (23 Dec): correction before any verdict on Prime
The first run let Prime's profitable days carry from one 14-day cycle to the next. The help page says they do not. The count now restarts at every review, paid or not; the first figures for Prime are void.
Prime also gets a second replay written from the rules page without the shared engine; it must agree within 5%.

## Addendum 3 (23 Dec, before running): Prime trading every day
Prime's news page (article 12140938) bans only opening a trade within 2 minutes of a scheduled high-impact release; closing and stops are always allowed. The bot opens at 09:35 New York;
US high-impact releases are at 08:30, 09:45, 10:00, 14:00. Test: Prime 100K and 200K with no skipped days, resets none / funded, risks re-chosen on 2016-23 (+1), same bar, second replay as before.
Use daily trading only if it also beats skipping on 2024-26 at +1 and +2.

## Results (23 Dec)
- **Part A FAIL.** Chosen on 2016-23: stop 0.09, no target. 2016-23 +5.4% at +1 but +3.9% at +2; 2024-26 -2.8% / -2.2%. No change to the bot.
- **Part B:** Flex with one funded reset $25,188 / $23,154 / $21,019 against $20,882 / $18,734 / $16,749 without: ADOPTED. A challenge reset adds almost nothing.
- **Part C:** Blueberry Prime 100K PASS (skipping news days, funded reset: $29,246 / $27,077 / $24,425). FTMO 1-Step passes ($17,129 / $13,988) but is below the FTMO Swing already chosen. FTMO Instant FAIL.
- **Addendum 3 ADOPTED:** Prime every day, funded reset $40,435 / $36,850 / $32,765; 2016-23 $39,062 / $29,380 / $21,261; cash $7,308 (bad case $11,601); first payout 95 days, 3 challenges. Without any reset $30,317 / $27,566 / $23,767.
- Part B's rule picked "both resets" for Prime by $107; the funded reset alone is used because it is simpler and equal within noise.
- Not modelled: Blueberry's "risk limit adjustment", which can impose 1% per trade and a 30% best-day rule on a funded account.

## Addendum 4 (23 Dec, before running): Eightcap Two Phase and a FundingPips strike check
Source: www.consistry.com/prop-firm-rules (92 firms, third-party, dated 30 Nov 2026) plus search extracts of Eightcap's own rules PDF (21 Sep 2026). Desk screen of the 92: every other firm with a loss limit
at least as big as its target is already priced, bans own bots, is crypto only, has no MT5, bans Malaysia, or has heavy payout complaints.
- **D. Eightcap Challenges Two Phase 100K**, $599: 9% then 5%, 5% daily, 10% static, 3 trading days a phase (5 funded); in the challenge one day counts for at most half of that phase's target
  (day profit capped at 4.5% / 2.5%); funded: every 14 days, 80%, best day at most 50% of the profit paid (modelled: no payout until the best day is at most half), at most $10,000 a cycle, balance resets after a payout.
  $5 a lot at opening, at most 20 index lots, indices 1:30. The size of one NDX100 lot is unread, so three cases: free of commission (sizing 12); $10 a point (sizing 12, +0.5 point);
  $1 a point (sizing 4.5 because of the 20-lot limit, +5 points). Usual bar; PASS only if it holds in every case, "waiting on lot size" if it holds in the first two.
- **E. FundingPips Flex:** a funded trade idea that loses 1% earns a strike on the On Demand cycle; whether the Bi-Weekly cycle has it is no longer published. Worst case modelled on Bi-Weekly: a strike at a 1% live loss,
  payout after a strike at 40% instead of 80%, third strike closes the account. Funded risk 1.0 / 0.9 / 0.8 / 0.7%, with and without the strike rule, 1.5% in the challenge.
  If a lower risk earns more under strikes and costs less than 5% without them (both pools, +1), the funded preset moves to it.

## Results of addendum 4 (23 Dec)
- **D. Eightcap FAIL** in all three lot-size cases ($2,666 / $793 / -$920 free of commission).
- **E. FundingPips funded risk 0.9% ADOPTED:** without strikes -4.5% (2016-23) and -2.1% (2024-26) at +1; with strikes $24,153 against $14,363. 0.8% costs 10% on 2016-23, over the 5% limit.
  The strike rule is from a third-party page (consistry.com, 30 Nov 2026); the firm's help centre refuses automated reading.
