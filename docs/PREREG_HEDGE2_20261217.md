# PREREG HEDGE2 (2026-12-17): Z at Lucid + the CFD book with no opposite positions, CFD side first

**Why (Jx, 2026-12-17):** find a setup above $150K/yr that is not hedging. Lucid bans opposite positions across a
trader's accounts and firms (rules_register "risk", support.lucidtrading.com 11404734). CFDHEDGE rule A (CFD stays out
whenever Z has an opposite order resting or a position open) gives ~$132K in total; rule B (CFD follows Z) ~$103K for
the CFD side alone. Both make Z the priority although Z is worth ~$31K/yr and the CFD book ~$140-160K.

**Rule C (CFD first; positions never opposite).** Decisions use only what is known at that moment:
1. At a CFD entry (each account's own entry bar close): skip it if Z holds an open OPPOSITE position at that moment.
2. When a CFD position is opened: every Z order opposite to it that has not filled yet is cancelled and not re-placed that
   day; while the CFD position is open, Z places no opposite order. (Model: a Z trade is removed if it is opposite and
   filled at or after the CFD entry while its order was placed before the CFD exit.)
3. CFD book internal (accounts at different firms): **blocked variant** (primary): a CFD entry opposite to another CFD
   account's open position is skipped; **allowed variant** (context): no check. The internal conflict count is reported.
Same-direction positions are allowed (not hedging).

**Books.** Primary: the CFDBEST Addendum A steady book (`docs/jx_runs/cfdbest_steady_choice.txt`). Context: the
CFDSCALE book expressed in CFDBEST terms (OD 09:50 f .125 k 6; Goat OD 09:45 f .1875 k 6; TFW OD 09:35 f .125 k 4),
reported with its reproduction gap vs 140,709. Official rules (FP 1:20, calendar news), as CFDBEST.
**Z.** `compare_892_20261208.friend_book` (corrected fills, $1,300), on time and 1 minute late; 5 LucidFlex 50K through
the #892 Lucid path (`L.plan`, `M.capped(..., 1200)`, FX, CrossTrade): reproduces $31,321 (2024-26) unfiltered.

**Checker.** After the rule, count (CFD kept, Z kept) pairs whose position windows overlap with opposite direction: must
be 0. Same for CFD internal pairs in the blocked variant.

**Judge (primary variant).** Total = CFD book + Z (5 accounts), worse of Z on time / late.
PASS if total 2024-01..2026-10 >= $150,000/yr, 2016-20 and 2021-23 totals > 0, and the checker shows 0 opposite overlaps.
Reported: each part, skips and cancellations per year, the allowed variant, the CFDSCALE book, Z unfiltered.
Executable: `scripts/hedge2_20261217.py`. Fail recorded once; a PASS is re-run once and must match.

## Result (`docs/jx_runs/hedge2_20261217.txt`, re-run identical): PASS
Primary (steady book, CFD internal opposite blocked), TOTAL worse of Z on time / late: 122,446 / 180,274 / 191,409 $/yr
(16-20 / 21-23 / 24-26); 2024-26 = CFD 165,232 + Z 26,178. Checker: 0 Z-CFD and 0 CFD-CFD opposite overlaps.
Per year: ~120 Z orders cancelled, 2-3 CFD entries skipped for an open Z position, ~12 CFD entries skipped for another CFD
account. Unfiltered for reference: Z 31,321 + steady CFD 161,503. Blocking CFD-CFD opposites raised the CFD book
(165,232 vs 159,155 allowed). Context: the CFDSCALE book under the same rule 162,354 in 2024-26 but 65,474 in 2016-20.
Cash 2024-26: CFD 12,326, Z 2,808. Not modelled: delays between the bots (file polling), partial fills.
