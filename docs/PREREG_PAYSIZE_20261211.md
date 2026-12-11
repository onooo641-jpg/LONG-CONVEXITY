# PREREG PAYSIZE (2026-12-11): how much to request per Lucid payout

**Question.** Every Lucid figure requests the largest payout allowed (50% of profit, at most $2,000). Lucid allows any
request from $500 up to that maximum (LUCID 12945796). Would smaller requests earn more per year? A smaller request
leaves more cushion above the locked loss limit. But it uses up one of the 5 payouts before the move to live, and it
leaves more money at risk.

**Model.** ZLEVERS cell R1300 (one LucidFlex 50K, Z $1,300, lock-first, DLL on open loss, C40), worse of on-time and
1-minute-late entries, $/yr after FX and CrossTrade; windows SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10.
Cells (sim funded phase only; the live phase keeps its own rules):
- MAX: current (payout_share 0.5, cap $2,000);
- HALF: half the maximum (payout_share 0.25, cap $1,000);
- MIN: always $500 (cap $500);
- CAP1000: 50% of profit, at most $1,000.
No code change: only `payout_share` / `payout_cap` on the FUNDED rule object.

**Decisions and when inputs are known.** As ZLEVERS. The request amount uses the balance at that close only.
MAX must reproduce ZLEVERS R1300 ($1,325 / $2,981 / $5,794, cash $2,402); otherwise the run is void.

**Decision rule.** Change the request size only if one cell beats MAX by ≥ 15% in HOLDOUT, is ≥ MAX in VALIDATE, and is
≥ 0.90 × MAX in SEARCH. Otherwise keep requesting the maximum. Re-run once; the output must be identical.
