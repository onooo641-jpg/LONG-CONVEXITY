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
