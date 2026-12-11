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
