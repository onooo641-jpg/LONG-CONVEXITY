# PREREG #865 (2026-12-02): is there a strategy better than the friend's for prop firms? (multi-market, frozen parameters)

**Asked by Jx:** "we should find one that's better". The search is built so a winner is unlikely to be luck.
- **Frozen strategies only:** every strategy in the repo, at its pre-registered parameters. No tuning:
  - the 7 ICT registry strategies (`strategies/registry.py`);
  - `or5_retest`;
  - `ltf_sweep` (the friend's, as benchmark and on other markets);
  - `session_orb` NY 15m / LONDON 30m / ASIA 30m at 1.25R.
- **Several markets:** NQ (MNQ), ES (MES), YM (MYM). A real effect should not live in one market only.
- **Prop model:**
  - $1,300 risk per trade (#863);
  - one account per candidate;
  - Lucid (scaling plan, DLL on open loss, 40% evaluation consistency) and Topstep 50K Consistency.
- **Windows:** SEARCH 2016–20, VALIDATE 2021–23, HOLDOUT 2024–26-10.

**"Better than the friend's" requires ALL of:**
1. at **both** firms, VALIDATE and HOLDOUT $/yr per account above the friend's (`ltf_sweep` NQ, $1,300) in the same
   window;
2. positive in at least 2 of the 3 windows at both firms;
3. full-period real net above its own coin-flip median (200 runs, seed 1) at both firms: an edge beyond trade shape.

Everything is reported, losers included. With ~33 candidates × 2 firms, requiring both firms and both unseen windows
is the guard against picking a lucky one.

**Command:** `uv run python -m scripts.better_865_20261202 | tee docs/jx_runs/better_865_20261202.txt`; re-run once,
identical.

## Addendum A (mechanical fix after a crash, before any verdict line was produced)
The first run crashed on a YM candidate with no trades in one window (`daily_from_recycle` on an empty frame). A window
with fewer than 5 trades now scores $0/yr for that window. Nothing else changes; the full run is repeated.

## Addendum B (second mechanical fix, before a verdict line)
A window can contain trades yet produce no account events in `recycle` (empty timeline). Such a window also scores $0,
with a printed note.

## Result (2026-12-02; `docs/jx_runs/better_865_20261202.txt`): no frozen strategy beats the friend's
- **34 candidates** (12 strategies × NQ/ES/YM, minus too-few-trade cases).
- **None** beats `ltf_sweep` NQ ($1,300; Lucid VALIDATE/HOLDOUT $5,258/$13,012, Topstep $5,037/$11,369) at both firms
  in both unseen windows.
- **Nearest:**
  - NQ session ORB NY: Topstep VALIDATE $9,199, but HOLDOUT $8,763, and Lucid below in both.
  - ES session ORB NY: $4,426/$7,168 and $2,778/$7,880.
- The friend's strategy on ES ($2,792/$5,047 Lucid) and YM ($2,552/$1,324) is far weaker than on NQ, so its edge is
  NQ-specific.
- Every YM ICT strategy loses money.
- The confirmation re-run is pending.
