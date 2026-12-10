# ZLEVERS2: one Lucid account, checkout options (consistency 40/50%, DLL on/off) (2026-12-10)

**Question (Jx):** "Per account, because that's what we can do now." ZLEVERS kept 50K at $1,300. This tests the two
checkout toggles on Lucid's 50K FLEX card (Jx's screenshot, 2026-12-10):
- Consistency: 40% or 50%.
- Daily Loss Limit: $1,200 or OFF. OFF also drops On Demand Payouts, which are not modelled anyway.

**Rules gate:** LucidFlex 50K (friend's strategy) shows 0 unknown. The prices of the 50% and DLL-OFF options are
**unknown**: the screenshot shows only the 40% / DLL-on price ($80.50). Each option is therefore priced at several
fees. Jx reads the real price by flipping the toggles; no email is needed.

**Model.** The ZLEVERS pipeline, unchanged.
- **Consistency:** 50% sets `combine_consistency=0.50` on the evaluation rules. "None" is information only: it shows
  whether the rule binds at all.
- **DLL off:** no open-loss cap (`M.capped(t, None)`). A trade runs to its own stop or target.
- **Account and fills:** one account; $/yr after FX and CrossTrade; worse of on-time and 1-minute-late entry.

**Cells (fixed list).** The baseline is C40 = ZLEVERS R1300: 50K, $1,300, DLL $1,200, 40%, $80.50 / $80.

| Cell | Consistency | DLL | Risk | Eval price / reset |
|---|---|---|---|---|
| C50@80.5 | 50% | $1,200 | $1,300 | $80.50 / $80 |
| C50@100 | 50% | $1,200 | $1,300 | $100 / $100 |
| CNONE (information) | none | $1,200 | $1,300 | $80.50 / $80 |
| D1100@x | 40% | off | $1,100 | x ∈ {$80.50, $100, $126} |
| D1300@x | 40% | off | $1,300 | x ∈ {$80.50, $100, $126} |
| D1500@x | 40% | off | $1,500 | x ∈ {$80.50, $100, $126} |

**Decision timing.** Every option is chosen once, at checkout. Nothing is selected from later outcomes.

**Pass criteria (same as ZLEVERS).** A cell replaces C40 only if all of these hold:
1. Its $/yr ≥ C40's in SEARCH 2016–20, in VALIDATE 2021–23 and in HOLDOUT 2024–26.
2. Its HOLDOUT ≥ 1.10 × C40's.
3. Its worst cash ≤ max($4,000, 1.25 × C40's worst cash).

A qualifying cell is reported with the **highest fee at which it still qualifies**. Jx buys that option only if the
checkout price is at or below that fee. CNONE cannot be bought and is information only.

**Output.** `scripts/zlevers2_20261210.py`, written to `docs/jx_runs/zlevers2_20261210.txt`. Run twice and check the
two outputs are identical.

## Result (`docs/jx_runs/zlevers2_20261210.txt`, re-run identical)

**DECISION: keep C40 (40% consistency, DLL $1,200 on). No toggle qualifies.**

| Cell | 2016–20 | 2021–23 | 2024–26 | Worst cash |
|---|---|---|---|---|
| **C40 (current)** | **$1,325** | **$2,981** | **$5,794** | **$2,402** |
| C50 @ $80.50 (same as CNONE) | $1,342 | $2,872 | $5,794 | $2,784 |
| DLL off, $1,300 @ $80.50 | $288 | −$54 | $6,137 | $3,923 |
| DLL off, $1,500 @ $80.50 | $236 | $927 | $5,877 | $3,282 |

- **Consistency 40% vs 50%.** The two are equal in 2024–26. 50% is the same as having no rule at all, so the rule
  barely binds. 40% is slightly better in 2021–23 because of path effects.
- **DLL off.** It adds at most +6% in 2024–26. 2016–23 collapse, because the $1,200 cap on open loss saves money on
  bad days. A higher fee makes it worse.
