# PREREG PHASERISK (2026-12-11): a different risk per trade in the evaluation and in the funded account

**Question.** Z on one LucidFlex 50K uses $1,300 a trade in both phases. The two phases cost different things when they
fail: a failed evaluation costs an $80 reset; a busted funded account loses the payouts still to come. Does a different
risk per phase earn more? (Untested: LEVERSZ/#877/ZLEVERS moved one risk for both phases.)

**Grid.** Evaluation risk E ∈ {$900, $1,100, $1,300, $1,600, $2,000} × funded (and live) risk F ∈ {$900, $1,100, $1,300}.
15 cells; (1,300, 1,300) is the current plan.

**Model.** ZLEVERS R1300 pipeline (one LucidFlex 50K, lock-first, DLL $1,200 on open loss via `M.capped`, Lucid's 40-micro
evaluation cap and 20/30/40 funded ladder inside the rules, Lucid micro costs `C850.recost(.., "A")`), worse of on-time
and 1-minute-late entries, $/yr after FX and CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT
2024-01..2026-10. The evaluation phase (`L.eval_phase`) reads the book built at E; the funded and live phases
(`L.funded_phase`, `L.live_phase`) read the book built at F (`C875._book(bars, {}, risk, late)`). Cell (1,300, 1,300)
must reproduce $1,325 / $2,981 / $5,794, worst cash $2,402; otherwise the run is void.

**Decisions and when inputs are known.** E and F are fixed before the account starts. Which book applies is set by the
account's phase, known at each trade (pass and bust events come from earlier trades only). Each trade's size comes
from its stop distance at entry.

**Decision rule (fixed now).** Pick the cell with the best VALIDATE. Adopt it only if it is not (1,300, 1,300), its
SEARCH ≥ the current plan's SEARCH, and its HOLDOUT ≥ 1.03 × the current plan's HOLDOUT. Otherwise keep $1,300 in both
phases. Re-run once; output must be identical.
