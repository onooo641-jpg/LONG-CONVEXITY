# PREREG CASHOUT (2026-12-11): at the 5th Lucid payout, move live or cash out?

**Question.** After the 5th payout Lucid moves the trader live. Lucid's live-structure page (LUCID 16558826, snapshot
`data/radar/snapshots/lucid_live_structure.txt`) adds: "A cashout option ... equal to 50% of a traders live starting
balance and is subject to a 90/10 profit split. If no choice to cashout is made within 24 hours ... your accounts will
automatically move to Live." All sim accounts close either way. For Z on one LucidFlex 50K: which pays more?

**Unclear points, priced as if allowed (CLAUDE.md, 2026-12-08):**
- "Live starting balance": live accounts start at a $0 balance with a $2,000 drawdown. Read as the $2,000 allocation:
  cash-out = $1,000 gross, $900 after the split. If it means $0, cash-out is worth nothing and the answer is "go live".
- The cooldown after a cash-out is not stated. The page gives "2 weeks" after blowing a live account. Priced at both
  14 days and 0 days.

**Model.** ZLEVERS cell R1300 (one LucidFlex 50K, Z $1,300, lock-first, DLL on open loss, C40), worse of on-time and
1-minute-late entries, $/yr after FX and CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
- LIVE (current): `L.plan(st, False, True, True)`.
- CASH14: `L.plan(st, False, True, False)` (decline live, sim restarts after the 14-day COOLDOWN), plus a +$900 row at
  each `xfa_complete` event.
- CASH0: as CASH14 with `L.COOLDOWN = 0 days`.
LIVE must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402); otherwise the run is void.

**Decisions and when inputs are known.** The choice is made at the 5th payout (known that day). Everything else is
as in ZLEVERS.

**Decision rule.** Recommend cash-out only if CASH14 (the conservative reading) ≥ LIVE in HOLDOUT and in at least one
other window. Otherwise go live as modelled. Re-run once; the output must be identical.
