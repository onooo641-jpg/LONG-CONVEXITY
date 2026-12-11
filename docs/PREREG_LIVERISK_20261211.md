# PREREG LIVERISK (2026-12-11): smaller risk per trade only in Lucid's live account (after the 5th payout)

**Why (lesson from DAILYZ/PAYSIZE: the cushion decides survival).** After the 5th payout Lucid moves the trader to a live
account: $0 balance, $2,000 EOD drawdown, daily payouts (16558826). At $1,300 a trade, two losses end it; the model's
live accounts rarely last. PHASERISK moved funded and live risk together. Here only the live account changes.

**Grid.** Live risk L ∈ {$600, $900, $1,100, $1,300 (current)}; evaluation and funded stay at $1,300.

**Model.** ZLEVERS R1300 pipeline, one LucidFlex 50K, worse of on-time / 1-minute-late entries, $/yr after FX and
CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10. `L.live_phase` reads the book built at
L (`C875._book(bars, {}, L, late)`, same DLL cap and costs); everything else reads the $1,300 book. L = $1,300 must
reproduce $1,325 / $2,981 / $5,794, cash $2,402, else void.

**Decisions and when inputs are known.** L is fixed before the account starts; the live phase begins at the 5th payout
(known that day).

**Decision rule.** Pick the L with the best VALIDATE. Adopt it only if it is not $1,300, its SEARCH ≥ current SEARCH and
its HOLDOUT ≥ current HOLDOUT. Re-run once; output must be identical.

## Addendum A (2026-12-11, after the run): the printed ADOPT is not a real pass
The script printed "ADOPT live risk $900", but: (1) $900, $1,100 and $1,300 tie exactly in VALIDATE ($2,981); the rule did
not say how to break a tie and `max()` took the first in the list ($900). (2) The whole HOLDOUT difference comes from ONE
live account (1 move to live in 2024–26, 0 in 2016–20). (3) The effect is not monotonic ($1,100 is below $1,300, $900 above).
Recorded as **NO EVIDENCE: keep $1,300** (the plan is unchanged). Revisit with the real live account when it happens
(~once in 3 years per account).
