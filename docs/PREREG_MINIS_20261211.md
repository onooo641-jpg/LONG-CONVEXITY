# PREREG MINIS (2026-12-11): Z with NQ minis + MNQ remainder instead of all micros

**Question.** Z at $1,300 risk trades 20–40 MNQ per trade. Lucid charges NQ $1.75/side and MNQ $0.50/side
(snapshot `data/radar/snapshots/lucid_help__164e8c5e*.txt`): 1 NQ = 10 MNQ in exposure for $3.50 instead of $10.00 per
round trip. Same exposure, same entries, same stops; only commission changes. Does this raise $/yr on one LucidFlex 50K?
#850 tested this on Jx's session streams (median ~12 micros/trade, +1–3%, "keep micros"); Z's trades are larger.

**Unclear point, priced as allowed (CLAUDE.md, 2026-12-08).** Lucid's cap reads "4 mini or 40 micros" (snapshot
`data/radar/snapshots/lucidflex_eval.txt`). Whether a mixed position (e.g. 2 NQ + 7 MNQ) is measured at 1 NQ = 10 MNQ
is not stated. Marked "risk". Funded ladder 20/30/40 micros = 2/3/4 minis, so whole-mini sizes are always allowed.

**Model.** ZLEVERS cell R1300 (one LucidFlex 50K, Z $1,300, lock-first, DLL on open loss, C40), worse of on-time and
1-minute-late entries, $/yr after FX and CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
- A (current): `C850.recost(t, "A")`, every contract a micro at $1.00 round trip.
- B: `C850.recost(t, "B")`, `n // 10` minis at $3.50 + `n % 10` micros at $1.00.
A must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402); otherwise the run is void.
Slippage is in points and is the same per unit of exposure, so it is unchanged.

**Decisions and when inputs are known.** Contract count is fixed at entry from risk and stop (known at entry); the split
into minis + micros is arithmetic on that count. Nothing uses later information.

**Decision rule.** BUILD (bot sends one NQ bracket + one MNQ bracket) only if B ≥ A in all three windows and HOLDOUT
gains ≥ 3%. Otherwise keep micros. Re-run once; output must be identical.
