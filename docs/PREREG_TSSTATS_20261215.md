# PREREG TSSTATS (2026-12-15): Z at Topstep 50K, the friend's GitHub setup: stats, pass rate, cost per pass, edge vs coin flip

**Question (Jx).** "How much do I need for Topstep per account ... per month ... with 25 50 75 100 pass rate ... is there
an edge? He says it's 50 50." Strategy: Z, the friend's GitHub strategy with default settings, at his $900 risk per trade.

**Data and book.**
- Book: `C875._book(C875._bars(), {}, 900, late)`, built the same way as HVO/HISVSOURS.
- Fills: certain-only fills, Topstep commission.
- Rules: `C892.TS_RULES` (Topstep 50K Consistency).

**Topstep facts used (rules register, help.topstep.com 14289835/8284204):**
- Fees: $49/month subscription, $49 reset, $149 activation. Free reset per monthly rebill as modelled.
- Evaluation: $3,000 target, $2,000 trailing loss limit on open P&L.

**Windows:** 2016–20, 2021–23, 2024-01..2026-10 (headline). Timing: on-time, and 1 minute late (headline).

**Output, per window:**
1. Trades, win rate, average win and average loss, expectancy per trade.
2. Profit on own money (no prop firm).
3. One Topstep account run sequentially with `recycle()`:
   - Combines bought, passes, pass rate = passes ÷ (passes + Combine busts), months per attempt.
   - Payouts, cost, net.
4. Edge test (CLAUDE.md coin flip):
   - 200 random-sign copies, seed 1, commission kept, through `scripts/radar_price.flip`.
   - Report the share of flips with net ≥ the real net.
   - **Edge** if that share is < 5%; **no edge** (indistinguishable from 50/50) otherwise. Applied to both own-money
     P&L and Topstep net.
5. Cost table (arithmetic) at pass rates 25/50/75/100%:
   - Expected cost per funded account = months per attempt × $49 ÷ p + $149.
   - Cash to survive the bad run of attempts (90% confidence) = attempts needed at 90% × months per attempt × $49 + $149.
   - Uses the measured months per attempt.

**Decisions and when their inputs are known:** the book is the replay engine's own trades, and recycle() buys, busts
and pays day by day. Nothing is selected on outcomes.

**Output file:** `docs/jx_runs/tsstats_20261215.txt`. Descriptive; it is re-run only if it backs a decision.

## Result (2026-12-15)
`docs/jx_runs/tsstats_20261215.txt`, 2024–26, 1 minute late.

**Z's trades:**
- Win rate 51.0%. Average win $846, average loss $889, −$3.7 per trade.
- **No edge on own money:** −$700/yr. 30% of coin flips do as well.

**Topstep, one account:**
- 62 Combines bought, 17 passed: **pass rate 28%** (25% in 2021–23, 14% in 2016–20).
- 17 funded accounts busted; 8 payouts totalling $10,079. Costs $5,571, about $164/month before the API.
- Net **+$1,238/yr**, against a coin-flip median of $3,237/2.83 yr. 46% of flips do as well, so **no edge**.

**The friend's "50/50" is right.** Z's direction is a coin flip in every window. The small Topstep profit comes from the
firm's structure (losses capped at fees), not from Z. Cost per funded account at the measured 28% pass rate is about
$258.

Not re-run: this is descriptive and backs no adoption.

## Addendum A (2026-12-15, before running): cash needed to survive
Jx asked how much cash is needed "to survive" at each pass rate. The PDF must name no other firm or strategy. Two
measures:

1. **By pass rate (arithmetic).** For pass rates 25 / 50 / 75 / 100% and confidence levels 50 / 75 / 90 / 99% (100%
   is impossible below a 100% pass rate):
   - attempts k = ceil(ln(1 − c) / ln(1 − p));
   - cash = k × 0.6 months × $49 + $149 activation + API $14.50 × months.
2. **Real data.** One account started on the 1st of each month, 2016-01..2025-10 (118 starts), runs to 2026-10-29, 1
   minute late.
   - Each start's hole is the most negative point of (payouts − fees − activations − API $14.50/month), read on
     recycle()'s own timeline.
   - Report the cash that covers 50 / 75 / 90 / 100% of starts, for all starts and for 2024–25 starts.
   - Also report each start's median net per year.

Script: `scripts/tssurvive_20261215.py`. Output: `docs/jx_runs/tssurvive_20261215.txt`. The PDF goes to `docs/`.

## Addendum B (2026-12-15, before running): his strategy vs Jx's (W) at Topstep
Jx: "compare his to ours". Cells, one Topstep 50K account, 1 minute late, built exactly as in the main test (same rules,
same windows, same 200-flip coin test, same 118-start survival measure):
- **Z $900:** his setup.
- **Z $1,300:** his strategy at our sizing.
- **W $900.**
- **W $1,300:** Jx's strategy (`FRIEND_VARIANTS["ltf_sweep#868W"]`).

W's settings were chosen on 2016–23 data (#868), so W's 2016–23 figures are in-sample. 2024–26 is the fair comparison.
Script: `scripts/tscompare_20261215.py`. Output: `docs/jx_runs/tscompare_20261215.txt`.

### Addendum B result
`docs/jx_runs/tscompare_20261215.txt`. Figures are for 2024–26, 1 minute late, one Topstep 50K account.

| Cell | Win rate | Per trade | Own $/yr | Pass rate | Net $/yr | Flips ≥ real |
|---|---|---|---|---|---|---|
| Z $900 | 51% | −$4 | −$700 | 28% | +$1,238 | 46% |
| Z $1,300 | 51% | −$7 | −$1,340 | 25% | +$2,614 | 38% |
| W $900 | 66% | −$38 | −$7,162 | 15% | +$76 | 38% |
| W $1,300 | 66% | −$54 | −$10,219 | 21% | +$790 | 36% |

- **No cell has an edge in 2024–26.**
- W shows an edge only in 2021–23 (4% of flips ≥ real at $1,300). Those are the years its settings were chosen on, so
  this is in-sample.
- **Survival cash, 2024–25 starts, 75% / 100%:** Z $900 $1,439 / $2,125; Z $1,300 $1,649 / $2,609; W $1,300
  $2,066 / $3,262.
- **At Topstep, Z at $1,300 earns the most.** Descriptive only; not re-run.
