# PREREG CFDBIG2 (23 Dec 2026): more profit, round 2 (Jx: "keep finding more ways to improve profit by a huge margin")

CFDBIG showed that what each firm really pays out is the limit, so more DIFFERENT firms that pass is worth more than more copies. Closing at the target was never priced at the firms that failed.

**Part 1, LOCKSCAN: every coded CFD program (CFDDEEP, CFDFIRMS3, CFDFIRMS4 batches 1-35) with the challenge closing at the target.** Bot setting OD575 f0.125 k8, engine and 200 histories of CFDBIG
(strict best price, 1 point beyond the order), known commissions as extra points, firms' own max-risk rules (cfdrescue CAPS; unknown = up to 2% / 1.5%).
Inputs known at each decision: as CFDBIG A (balance, days and price at entry).
Stage 1 (kill only, 30 histories per pool, challenge 1.5% / funded 1.0% or the cap): drop a program when the 2024-26 mean at +0 is < $5,000/yr.
Stage 2: challenge risk {1, 1.5, 2%} x funded risk {0.5, 0.75, 1, 1.25, 1.5%} within the caps, chosen on 2016-23 at +1 point (30 histories); then 200 histories.
PASS on numbers: at +1 point 2024-26 mean >= $10,000/yr, >= 2x the median cash, <= 10% of histories losing, 2016-23 mean >= 0; and 2024-26 > 0 at +2 points. Then the firm's status (bots, Malaysia, platform, price,
leverage) decides: only programs with no closed door count as new; unclear points are listed for Jx, never guessed.

**Part 2, SECOND: a same-direction second trade after a stop-out** (the reverse trade, ORB and last-half-hour second trades failed earlier). After the first trade is stopped, the first 1-minute bar that closes
beyond (a) the first entry price or (b) the day's extreme so far in the trade's direction, before 11:00 / 12:00 / 14:00 New York, opens one more trade at that close, same S, target 8 S, flat 15:55. Known at that close.
Kill only on bars: chosen of the 6 by 2016-23 mean R after 0.0075% cost + 1 point; dead unless the mean is >= 0.10 R in 2016-23 AND in 2024-26. If alive: accounts on 200 histories, adopt at >= 1.10x on both pools, then ticks.

**Part 3, ODFUT: the CFD opening bot on MNQ at the futures firms** (only Z, W and session streams were tried there). LucidFlex, Topstep Consistency, Elevate X, TTP Prime, DayTraders EOD where the engine and
the firm allow an own strategy. Same signal on NQ bars, commissions as FIRMFIT, one tick of slippage each way. Risk {300, 600, 900, 1300}, target {4, 8} S, with and without a daily take-profit at the largest day that still counts under the
firm's best-day rule (challenge) and at the target. Chosen on 2021-23; bar as FIRMFIT (2024-26 >= $3,000/yr per firm, 2021-23 >= 0, cash <= $15,000) and better than the current best strategy at that firm on both.

## Correction A (23 Dec, after the first LOCKSCAN run)
The first run took the CFDDEEP firms at their leverage from before their rules were read, and missed the 44 CFDFIRMS3 programs (that module replaces its list on import). Both favour a wrong answer, so its rows for those firms are void.
Re-run with the corrected 44 (cfdrescue P0; FundingPips 5x, Goat 8x, Finotive and FXIFY 4x sizing where official) replacing the CFDDEEP entries of the same name. **Verdicts now use at most 1% risk in every phase** (several firms ask for it; stricter than the plan), funded risk
{0.5, 0.75, 1%} chosen on 2016-23 at +1 point; the bigger-risk figures are context. Same bars.

## Addendum B (23 Dec, after Part 3 stage 1 and its checks; before this run): ODFUT on resampled histories, one account
Stage 1 passed Lucid and TTP on one history, but (1) the coin flip is also positive at Lucid (median $28.6K for 5 accounts), so the profit is mostly the firm's structure and the cash take-profit, (2) a $45 worse win turns three wins into four, so one history
cannot judge it, (3) with $1,300 risk the model closes losers at exactly the $1,200 daily limit, without slippage: a small gift.
So: ONE account per firm; risk at most $1,150 (the bot's stop comes before the firm's daily limit); order prices set from the real fill; 2 ticks of slippage on every market order. Cells: risk {600, 900, 1150} x daily take-profit {750, 1000, 1200, 1500, none},
target 4 S. Histories: 2016-23 and 2024-26 trading days resampled in 5-day blocks onto the 2024-26 calendar. Chosen per firm on 2016-23 (40 histories), judged on 120 new ones, next to W $1,300 and Z $1,300 (same resampling, only their usual costs).
ADOPT at a firm: 2024-26 mean >= $3,000/yr and median cash <= $3,000 ($15,000 / 5), 2016-23 mean >= 0, <= 20% losing histories in 2024-26, and mean >= 1.2x the best of W / Z on both pools; plus the 2024-26 pool on real US100 ticks (entry 3 ticks worse) >= $3,000/yr.

## Addendum C (23 Dec, after LOCKSCAN at 1% risk; before this run): the four new open firms on their confirmed rules
FTMO 2-Step, BrightFunded 2-Step Bright, City Traders Imperium 2-Step, The5ers High Stakes: own bots allowed on official pages, Malaysia not on their restricted lists, MT5. Rules from official pages (web search of the firms' own sites, 23 Dec):
- FTMO: 10% + 5%, daily 5% of the start size from the midnight balance, max 10% fixed, 4 trading days a phase, 80%, 14 days from the first trade, fee back with the first reward, $0 commission on indices, 2-minute news window when funded. 100K EUR 540 ($594); 200K EUR 1,080 ($1,188). Sizing up to 20x (1:50), stress 6x (1:15).
- BrightFunded: 8% + 5%, 4% / 8% fixed, 3 profitable days a phase (taken as 0.5%), 14 days, 80%, indices 1:20 (sizing 8x), $0 commission, funded news window 10 minutes.
- CTI: 10% + 5%, 5% / 10%, 3 profitable days a phase, monthly payout after 10 days, 80%, indices 1:10 (sizing 4x).
- The5ers: 10% + 5%, 5% / 10%, 3 days of 0.5%, 14 days, 80%; index leverage unread (sizing 8x, stress 4x).
1% risk in both phases (fixed, no choice). 200 histories per pool. Bars: the CFD bar at +1 point as Part 1. Stress shown: +2 and +3 points, every payout capped at $10,000, no challenge lock, the low leverage. Then the 22-point rules check before any figure goes on Jx's pages.

## Results (23 Dec)
- Part 1: at 1% risk 100+ of 206 programs clear the numbers; nearly all have a door already closed. Newly open: FTMO, BrightFunded, The5ers, CTI (Addendum C).
- Addendum C: FTMO, BrightFunded, The5ers PASS on numbers; CTI FAILS (<$10K at +1). The5ers' terms ban repeated concentration in one instrument: OUT. FTMO is quoted at Swing (no news rule, 6x) and 0.75%: chosen AFTER the run, for fewer challenges and less cash, not for more profit; it meets the same bars.
- Part 2: dead. Part 3 + Addendum B: no firm adopted (Lucid under 1.2x Z; Topstep over the cash limit; the others fail). The tick line first counted dips after a winner's target; corrected in odfut_ticks, same verdicts.
- Not done: neither firm's own prices tested; index commission at FTMO from its blog; BrightFunded's "profitable day" size assumed 0.5%.
