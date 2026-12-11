# PREREG PROLUCID (2026-12-11): Z on one LucidPro 50K instead of one LucidFlex 50K

**Question.** Same strategy (Z, risk $1,300, frozen), same firm, one account. Does the LucidPro 50K rule set pay more
than the LucidFlex 50K that Jx plans to buy?

**Why it might.** Lucid's own pages (rules register entry "LucidPro 50K (friend's strategy)"; rules gate 0 unknown):
- No funded scaling plan: 40 micros from day one (Flex 20/30/40; the ladder cost Z 8–9% in #842).
- Payout = everything above the $52,100 buffer (max $2,000 first, $2,500 after). Flex pays only 50% of profit, max $2,000.
- Per payout cycle: profit ≥ $500 and best day ≤ 40% of cycle profit, instead of Flex's 5 days ≥ $150.
- No evaluation consistency rule.
- Costs more: $126 (DLL on, Jx's screenshot 2026-12-10), against $80.50.

**Data / model.** Exactly ZLEVERS cell R1300, with only the rule objects changed:
`C875._book(bars, {}, 1300, late)` → `M.capped(M.window(C850.recost(.,"A"), w), 1200)` → `L.plan(st, False, True, True)`
→ `L.series` → `M.pstats`; $/yr = `P877.fx(yr) − CROSSTRADE`. Worse of on-time and 1-minute-late entries; cash = worst need.
Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (headline).

**LucidPro rules as modelled** (dataclass replace on the Flex RULES / FUNDED objects):
`combine_consistency=None, funded_ladder=None, funded_scaling=False` (cap = 40 micros),
`winning_days_required=0, winning_day_min=0, consistency_target=0.40, consistency_days=1` (per cycle, since last payout),
`payout_goal=(500, 500), payout_buffer=2100, payout_cap=2500, early_payouts=(1, 2000, 0.90), payout_min=500`,
price/reset $126 (sensitivity $180 = $126 / 0.70). Unchanged: $3,000 target, $2,000 EOD MLL locking at +$100 once above
+$2,100, payout locks MLL, 5 payouts then all live (same LIVE object), 90% split, DLL $1,200 as a per-trade cap
(Pro's funded DLL only grows above $52,100, so this is conservative).

**Decisions and when their inputs are known.** Enter/size/exit: Z's own rules, unchanged (bar-by-bar, replayed 111/111
in LUCIDREPLAY). Payout: requested at a day's close using that day's closing balance, best day so far this cycle and
cycle profit, all known at that close. Pass/bust/reset: at the close that triggers them. No trade is dropped or chosen by
a later outcome. The Flex baseline row must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402); if it does
not, the run is void.

**Pass criteria (switch Jx's purchase to Pro).** All of:
1. HOLDOUT Pro@$126 ≥ 1.15 × Flex (differences under ~15% are noise, AUDITW-B lesson);
2. VALIDATE Pro@$126 ≥ Flex, and SEARCH Pro@$126 ≥ 0.90 × Flex;
3. worst cash need Pro@$126 ≤ Flex + $500;
4. Pro@$180 still ≥ Flex in HOLDOUT (price robustness).
Otherwise Jx buys Flex as planned. Re-run once; output must be identical.
