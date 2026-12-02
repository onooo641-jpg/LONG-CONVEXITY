# PREREG #863 (2026-12-02): prop-layer configuration sweep (risk per trade; target and range length)

**Why.** Jx asked whether different configurations (stops, targets, sizing) produce better prop results. Two families:
- **A. Friend's strategy:** only the prop-layer sizing changes (risk per trade). His stop/target logic is not changed
  (CLAUDE.md: no strategy-parameter changes; his code).
- **B. Jx's own five streams (#829):** target R and opening-range length per stream (ours to change).

**Data and model.** Friend's trades (`M.all_trades()['friend_ltf']`), #829 streams (`strategies/session_orb`), corrected
real-time model, the `M.PRODUCTS` rules (LucidFlex with 40% evaluation consistency and DLL $1,200 cap; Topstep 50K
Consistency).

Windows (`M.WIN`):
- SEARCH 2016–2020;
- VALIDATE 2021–2023;
- HOLDOUT 2024–2026-10.

One account per stream; $/yr per account.

**A. Risk per trade** ∈ {$500, $700, $900 (current), $1,100, $1,300} at Topstep and Lucid, trades scaled by risk/900.
- **Pick:** the risk with the best VALIDATE $/yr among those whose cash ≤ 1.5× the $900 cash.
- **Adopt only if** HOLDOUT ≥ 1.15 × the $900 HOLDOUT and SEARCH ≥ the $900 SEARCH.

**B. Own streams:** for each of the 5 streams, target_r ∈ {1.0, 1.25, 1.5, 2.0} × range_minutes ∈ {15, 30, 60}
(12 configs, the current one included), Lucid account.
- **Pick on SEARCH** (best $/yr).
- **Adopt only if** the pick beats the current config on both VALIDATE and HOLDOUT.

**Knowable at decision:** configs are fixed before each window; nothing uses later outcomes.

**Output:** `docs/jx_runs/prop_config_863_20261202.txt`; re-run once and confirm identical.

## Addendum A (2026-12-02, written AFTER the first results; robustness checks, not new selection)
The first run picked **$1,300 for the friend at both firms (ADOPT by the rule)**. Before any figure is used:
1. **Lucid contract limits:** `M.PRODUCTS['Lucid']` lacks the funded scaling plan (#842: 20/30/40 micros below $1,000
   / $2,000 / above). Re-run Lucid with `funded_ladder` as in `lucid_live_843.RULES`.
2. **Grid edge:** $1,300 was the top of the grid. Information rows at $1,500, $1,700 and $2,000 show whether the curve
   keeps rising (a warning sign of a sizing artefact) or turns. No re-selection from them.
3. **Coin flip and worst dip** (`M.single`, 200 runs, seed 1) at $900 and $1,300, full 2016–26, one account per firm.
4. **Contract caps:** share of trades whose size hits the firm's cap at $1,300.

The ADOPT stands only if, with item 1 applied, Lucid's $1,300 still beats $900 on SEARCH and HOLDOUT, and the
$1,300 coin flip is not below the $900 coin flip.

## Result (2026-12-02; `prop_config_863_20261202.txt`, `prop_config_863_robust.txt`, `prop_config_863_robust_maedll.txt`)

**A. Friend's strategy: raise risk per trade from $900 to $1,300 (ADOPT at both firms; addendum A conditions hold).**

| Firm, one account | $900 SEARCH / VALIDATE / HOLDOUT $/yr | $1,300 | Full 2016–26 real, coin flip, dip ($900 → $1,300) |
|---|---|---|---|
| Topstep 50K Consistency | 1,205 / 4,622 / 7,317 | 2,059 / 5,037 / **11,369** | $41.8K → $57.7K; flip $9.6K (86%) → $15.7K (90%); dip −$3.3K → −$3.0K |
| Lucid (scaling plan + DLL on open loss) | 1,647 / 3,751 / 6,396 | 3,174 / 5,258 / **13,012** | $39.3K → $72.2K; flip $20.1K (98%) → $35.9K (100%); dip −$3.2K → −$1.6K |

- **Model fix found on the way:** `marketmix.capped` clipped only the final P&L at the DLL, so a trade that dipped below
  −$1,200 and then won kept its win. That is harmless at $900 (the $900 rows are identical with and without the fix)
  but optimistic above $1,200.
  - With the fix, Lucid's curve peaks at $1,300 and falls after it ($1,500 → $10.2K, $2,000 → $7.4K holdout).
  - Without the fix it kept rising (the artefact).
- **Topstep:** above $1,100 the curve is a noisy plateau (holdout $9.0–12.4K for $1,100–2,000).
- **Why it works:** bigger risk per trade against the same $2,000 loss limit makes each account resolve faster. The
  structure pays the variance: the coin flip rises with risk.
- **Caveats:**
  1. Compliance: $1,300 is 65% of the $2,000 loss limit per trade. Topstep's "account stacking" ("repeatedly trading
     aggressively, hitting the MLL … switching to another account") and Lucid/Finotive/IQ rolling clauses fit
     aggressive sizing better than $900 did. Ask Topstep Q1 with the new size.
  2. At Lucid, every full stop above $1,200 is cut by the soft DLL (flat for the day).
  3. The bot's risk setting must change: 900 → 1300 for the friend's engines only.

**B. Own streams (target R × range length):** no change adopted. The SEARCH picks did not beat the current settings
on both VALIDATE and HOLDOUT.
