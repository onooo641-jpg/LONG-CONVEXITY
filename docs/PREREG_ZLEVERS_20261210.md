# ZLEVERS: can Z earn more at Lucid without changing Z? (2026-12-10)

**Question (Jx):** "Can we improve anything like profits?" Z's settings are frozen (CLAUDE.md). The levers left are
sizing and account choices.
- **Risk per trade:** firmfit only tried $900 and $1,300.
- **Account size:** #879 tested 100K/150K for the own streams only, never for Z.
- **Payout timing:** #879 tested this for the own streams only.

**Rules gate:** LucidFlex 50K (friend's strategy) and LucidFlex 100K/150K (#879 entries) show 0 unknown in
`scripts.rule_gate`. 100K/150K DLL values are assumed from LucidPro (risk, Q26). 100K/150K prices: $195 and $265
(list x 0.70, as #879).

**Data and model.** This is the FIRMFIT Lucid path unchanged:
- **Pricing pipeline:** `C875._book(bars, {}, risk, late)` (Z, certain-only fill bar, AUDITW), then
  `M.capped(M.window(C850.recost(t, "A"), w), DLL)`, then `L.plan(st, False, True, True)`, then `L.series`, then
  `M.pstats`.
- **Daily loss limit:** applied on open loss (`capped_mae`: a trade whose worst open loss reaches the DLL ends at
  −DLL). The script asserts this is active.
- **Account count and fees:** one account. Net $/yr is after FX, less CrossTrade $588/yr.
- **Fill timing:** each figure is the worse of on-time and 1-minute-late entry.

**Cells (fixed list).**

| Cell | Size | Risk | DLL | Payout |
|---|---|---|---|---|
| R900 | 50K | $900 | $1,200 | lock first |
| R1100 | 50K | $1,100 | $1,200 | lock first |
| **R1300 (current plan)** | 50K | $1,300 | $1,200 | lock first |
| R1500 | 50K | $1,500 | $1,200 | lock first |
| R1700 | 50K | $1,700 | $1,200 | lock first |
| R2000 | 50K | $2,000 | $1,200 | lock first |
| S100a | 100K | $1,300 | $1,800 | lock first |
| S100b | 100K | $1,950 | $1,800 | lock first |
| S150a | 150K | $1,300 | $2,700 | lock first |
| S150b | 150K | $2,925 | $2,700 | lock first |
| IMM | 50K | $1,300 | $1,200 | immediate |

**Decision timing.** Every lever is chosen once, before the account starts: size, risk and payout policy. Nothing is
picked from later outcomes. Sizes and DLL come from the firm's pages; risk is a fixed number.

**Windows:** SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26 (headline).

**Pass criteria (pre-set).** A cell replaces R1300 only if all of these hold:
1. Its $/yr ≥ R1300's in SEARCH, in VALIDATE and in HOLDOUT. Eleven cells are tried, so no single window is enough.
2. Its HOLDOUT $/yr ≥ 1.10 × R1300's.
3. Its worst cash need across the three windows is ≤ max($4,000, 1.25 × R1300's worst cash).

If more than one cell qualifies, the one with the higher VALIDATE wins. Otherwise: keep R1300.
- **Stage:** single stage. Information only for the cash plan; no money is spent.

**Output.** `scripts/zlevers_20261210.py`, written to `docs/jx_runs/zlevers_20261210.txt`. Run twice and check the two
outputs are identical.

## Result (`docs/jx_runs/zlevers_20261210.txt`, re-run identical)

**DECISION: keep R1300, the current plan (50K, $1,300, lock first). No cell qualifies.**

$/yr for one account. "Cash" is the worst need across the three windows.

| Cell | 2016–20 | 2021–23 | 2024–26 | Cash |
|---|---|---|---|---|
| R900 | $77 | $167 | $3,854 | $3,927 |
| R1100 | $3 | $379 | $4,918 | $3,684 |
| **R1300** | **$1,325** | **$2,981** | **$5,794** | **$2,402** |
| R1500 | $922 | $2,711 | $2,440 | $4,304 |
| R1700 | $323 | $2,575 | $1,928 | $4,318 |
| R2000 | $248 | $853 | $1,731 | $3,925 |
| 100K at $1,300 / $1,950 | −$1,767 / $357 | −$1,781 / $670 | $2,798 / $4,360 | $10.1K / $12.3K |
| 150K at $1,300 / $2,925 | −$2,962 / −$88 | −$1,742 / $907 | $3,003 / $2,960 | $14.0K / $16.7K |
| IMM (immediate payout) | $1,360 | $1,554 | $5,778 | $1,982 |

- **Risk.** $1,300 is the peak. Above it, Lucid's $1,200 daily limit (applied on open loss) cuts more winning trades
  before they recover.
- **Account size.** Bigger accounts cost more and need $10–17K cash.
- **Payout timing.** Immediate payout ties in 2024–26 and loses in 2021–23.
