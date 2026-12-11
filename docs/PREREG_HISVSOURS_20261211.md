# PREREG HISVSOURS (2026-12-11): the friend's own setup (Z $900 at Topstep) vs Jx's plan (Z $1,300 at Lucid)

**Question (Jx).** How much better is Jx's plan than the friend's Topstep-only setup, and why? Same strategy (Z, the
friend's default rules), one account each, same corrected engine.

**Cells (one 50K account each, worse of on-time and 1-minute-late entries):**
- HIS: Z $900 at Topstep 50K Consistency (`C892.TS_RULES`, the CLAUDE.md benchmark product), Topstep API $174/yr.
- TS1300: Z $1,300 at Topstep (isolates risk size).
- LU900: Z $900 at LucidFlex 50K (isolates the firm).
- OURS: Z $1,300 at LucidFlex 50K (ZLEVERS R1300 pipeline, CrossTrade $588/yr). It must reproduce $1,325 / $2,981 /
  $5,794; otherwise the run is void.
Pricing: `scripts.firmfit_20261208.price` (FIRMFIT/TOPSTEPZ method), one book instead of five; $/yr after FX and the
platform fee; cash = worst need 2016–26. Windows: SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024-01..2026-10
(headline); EARLY 2010-06..2015 shown as information (books built on all years, as in TOPSTEPZ).

**Decisions and when inputs are known.** As FIRMFIT/ZLEVERS. Nothing is chosen in this run: it is a comparison of
already-fixed setups. Re-run once; the output must be identical.

**Report.** The four cells, OURS − HIS per window, and the split of the gap into the risk effect (TS1300 − HIS) and the
firm effect (LU900 − HIS).

## Addendum A (2026-12-11, after run 1, before any $500 figure was seen)
- The EARLY (2010–15) column printed 0 for every cell: the window is not wired through `FF.price` (it sets
  `PF.DAYS` to the 2016+ default). EARLY is information only and is dropped from the report. The 2016–26 columns
  are unaffected, and OURS reproduces ZLEVERS R1300.
- Added at Jx's request: cell HIS500 = Z $500 at Topstep. His forward log trades about $500 risk; his launcher uses
  $900. Same method; run as `--his500`.
