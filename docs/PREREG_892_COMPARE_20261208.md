# PREREG #892 (2026-12-08): his original vs W vs Jx's own streams, like for like (comparison, no pass/fail)

**Why (Jx).** "Compare his original strat to our best one." No luck haircut (Jx: it can go either way).

## Setups (all at $1,300 risk, strict through fills, certain-only fill bar, current costs)
- **His original:** the friend's default ltf_sweep, built at $1,300 the AUDITW way (`C875._book` logic).
- **W:** `FRIEND_VARIANTS["ltf_sweep#868W"]`, the same way.
- **Jx's own:** the #829 five session streams, built through the #879 S50 path.

## Firms
- **Lucid:** 5 LucidFlex 50K, the S50 pipeline (Lucid micro costs, $1,200 per-trade cap, `L.plan`, after FX and
  CrossTrade). The friend's strategies run as 5 copies on 5 accounts. Jx's own run as the 5 streams after
  `no_cross_hedge` among them.
- **Topstep:** 5 Topstep 50K Consistency accounts (real-time floor), the sum of single-account series, after FX and API.

## Windows
- EARLY 2010-06-07..2015-12 (never used for any choice);
- SEARCH 2016–20;
- VALIDATE 2021–23;
- HOLDOUT 2024-01..2026-10;
- FULL 2016–26;
- JUDGED 2021–26.

Also reported for each strategy: raw own-money net $/yr at $1,300 (one contract set, no firm) and win rate, per window.

Mechanical: Topstep's daily calendar (`portfolio_20261120.DAYS`) is set to the window being priced, as #869 did.

Command: `uv run python -m scripts.compare_892_20261208 | tee docs/jx_runs/compare_892_20261208.txt`. Re-run once and
confirm identical output.

## Addendum A (Jx: "include before/after in the table")
Every setup is run twice:
- **before:** the old engine default, fill-bar target "allow";
- **after:** the corrected rule, "certain_only" (FILLBAR).

Jx's own streams get the same switch, so both columns are like for like. The first run (after only, own streams on the
engine default) is replaced by this one.

## Addendum B (promised to Jx, before running it)
A third row for each setup, "after late": the corrected fill bar with every order valid 1 minute later (the C875 `late`
switch, applied to Jx's streams too). This is the stricter view, because a live bot is sometimes a minute late. The
re-run also reproduces the before/after rows; those must match the first output exactly (identity check).
