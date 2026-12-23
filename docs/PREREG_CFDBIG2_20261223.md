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
