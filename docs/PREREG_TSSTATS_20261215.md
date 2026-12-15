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
