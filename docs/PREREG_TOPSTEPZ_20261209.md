# PREREG TOPSTEPZ (2026-12-09): Z on 5 Topstep 50K accounts, FIRMFIT method

**Why:** Jx (2026-12-09): the friend will not trade until 2028, so Topstep's "same strategy simultaneously with
others" clause no longer bites. FIRMFIT only allowed the session streams at Topstep. This prices Z there.

- **Rules gate:** register entry "Topstep 50K Consistency (friend's strategy)", 0 unknown. Risks: coordination (Jx's
  statement), call-up, news (bot skips FOMC), account stacking.
- **Model:** exactly FIRMFIT's Topstep branch:
  - `C892.TS_RULES`, no extra daily cap;
  - Topstep API $174/yr;
  - 5 accounts, Z book identical on each (`FF.accounts`);
  - FX;
  - every figure is the worse of on-time and 1-min-late.
- **Cells:** Z $900, Z $1,300. The choice is by 2021–23 worse-of.
- **PASS:** 2024–26 ≥ $3,000/yr, 2021–23 ≥ $0, max cash 2021–26 ≤ $15,000.
- **Information only:**
  - 2010–15 per cell (`M.LO` lowered, as NEARMISS9 addendum A);
  - coin flip, 1 account, 2021–23, 200 runs, seed 1.
- **Decision times:** as FIRMFIT (stream's own bars; account state at each close; cell chosen on 2021–23).
- **Records:**
  - `uv run python -m scripts.topstepz_20261209 | tee docs/jx_runs/topstepz_20261209.txt`, re-run identical;
  - ledger row TSZ, CANDIDATES row, NOTES_JX line.

## Result (2026-12-09, `docs/jx_runs/topstepz_20261209.txt`, re-run identical)
**FAIL on cash.** Chosen Z $900: 2021–23 +$2,087/yr, 2024–26 +$5,928/yr, cash $24,140. Z $1,300: 2024–26 +$11,679/yr,
cash $23,929. 2010–15 (information): −$2,937 / −$2,628. Coin flip: real $1,258 vs median $894 (68% > 0). A first run
crashed before any output (pricing pool forked before the books existed); fixed, no figure seen.
