# PREREG EVALBUY (2026-12-11): how many Lucid evaluations Z buys per year, and what cheaper evaluations are worth

**Question.** For Z on ONE LucidFlex 50K account (the live plan: risk $1,300, lock-first, DLL on open loss, C40),
how many evaluations are bought per year, what do they cost, and what is the saving if they are bought at a deeper sale?

**Disclosure.** An exploratory count with the same code was run once before this file was written (same numbers will be
reproduced here). It is a descriptive count of the existing model; nothing is tuned and nothing is chosen from it.

**Data / model.** Same pipeline as ZLEVERS cell R1300 (on-time entries): `C875._book(bars, {}, 1300, False)` →
`M.capped(M.window(C850.recost(.,"A"), w), dll)` → `L.plan(st, False, True, True)`. Event counts from the plan rows.
Windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10 (headline).

**Decisions and when inputs are known.** Unchanged from ZLEVERS (the plan is an executable day-by-day chain; it was
replayed 111/111 against the bridge in LUCIDREPLAY). A promo saving is applied per evaluation at purchase time; it uses
no later information. Stocking up assumes evaluations bought in a sale can be held until needed (Lucid allows 10 at once;
whether unused evaluations expire is NOT verified, marked "risk").

**Figures.** evaluations/yr = (combine_bust + passed)/years; fee $/yr = −(sum of those deltas)/years;
saving/yr at a price p = evaluations/yr × ($80.50 − p) for p = $57.50 (50% off list) and $34.50 (70% off list).

**Pass criteria.** None (descriptive). Report as a lever only if the headline saving at 50% off is ≥ $300/yr.
