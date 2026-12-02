# Lessons from 1–2 Dec, how to find good edges, and the plan (2026-12-02)

## What went wrong, and the fix
Ten results changed after the fact. Every time, the cause was a firm rule read **after** the backtest:

| Result | Rule found late | Effect |
|---|---|---|
| #822 | Lucid 40% evaluation consistency | PASS → FAIL |
| Friend at Lucid | Lucid funded scaling plan (#842) | −9% |
| #829 / #839b | Lucid move to live closes all sim accounts (#843) | −6 to −20%; reserves fail |
| #836 / #841 | DayTraders minimum activity (#847) | PASS → FAIL |
| #849 | FFN activation, inactivity, news (#849 A) | PASS → FAIL |
| #837 | TTP $2,000 cap; one account per IP | blocked |
| #853 | Topstep "Account Stacking" ban | blocked |

**Fix (in force now):**
- `backtest/rules_register.py`: 22 categories per product, each with the firm's page and a status.
- `scripts/rule_gate.py` blocks any product with an unknown category.
- Search gate G8 and CLAUDE.md rule: **rules and compliance first, economics second.**
- Every "risk" becomes a written support question before money.

## How good edges are found here (what the evidence says)
1. **The money is the firm's rulebook, not the strategy.** Trades with no edge (coin flips) earn about $14 each at the
   right firms and shapes (#826). Start every product with the coin-flip test on its full rulebook.
2. **Shape the trades to the rulebook:**
   - targets 1.25–1.5× the stop;
   - stops wide enough that commission stays under $30;
   - about one trade a day.
   - The session strategies (#829) were built this way and passed.
3. **Capacity is the binding limit** (5 funded per household at Lucid). Growth comes from more firms whose rules pay, not
   from better strategies.
4. **Rules kill more ideas than markets do.** Read every category first; compliance clauses (stacking, rolling,
   coordination, IP) before economics.
5. **Robustness that matters:**
   - entry timing (1 minute late ≈ −30%);
   - fill realism (touch vs through ≈ −7%);
   - firm events such as move to live.
   - Slippage (3 ticks) and commission ($2/micro) barely matter.
6. **Declare a pass only after:** full rules gate → coin flip → selection on 2016–20 only → holdout → executable replay →
   reproduced run → forward log.

## Plan
**Now (Claude, no money):**
1. Daily forward log of the five Lucid engines; report after 20 clean sessions. Measure order latency on the PC practice
   runs (must stay under ~30 s).
2. Keep the rules register current. When the radar flags a change on a watched rule page, re-read it, update the
   register, and re-run the affected figure.
3. New candidates only through the search gate (G1–G8) in this order:
   1. Malaysia access, own-bot policy, compliance clauses;
   2. account caps;
   3. full register;
   4. coin flip;
   5. own streams;
   6. replay;
   7. forward.
   The candidate list is short; most firms are already closed (`docs/CANDIDATES.md` #821–#855).

**Jx (only you can):** send these, in writing, in this order (text in `docs/SUPPORT_QUESTIONS_20261201.md`):
1. **Lucid Q17:** own NY streams sometimes opposite a friend's separate account. Decides the main line.
2. **Lucid Q16:** move-to-live details.
3. **Topstep Q1, Q2, Q19:** the friend's strategy, account stacking, and $3K Challenges.
4. **TTP Q20 / Q11 / Q15:** one account per IP, account limit, live transition; plus your view of the SC alert list.

**Decision tree on the answers:**

| Answer | Then |
|---|---|
| Q17 yes | buy 5 LucidFlex 50K after 20 clean forward sessions; about $12.9–13.9K/yr at $80.50 per evaluation ($10.5–11.6K at $115; 2021–26 backtest), cash about $3.5–4K |
| Q17 no | Lucid without NY streams is weak (#845: holdout $6.3K/yr); re-plan before buying |
| Q1 + Q2 yes | the friend's strategy on Topstep: +$2.2K/yr beside the own NY streams, about $6K/yr per account without them |
| Q19 yes | buy $3K Challenge drops (about $100 profit per $49 attempt; skip ES LONDON) |
| Q20 yes and you accept TTP | +5 TTP Prime accounts, about +$14K/yr |
