# ruff: noqa: I001
"""FWDSWITCH scorer (docs/PREREG_FWDSWITCH_20261211.md): may a Z variant replace Z, on forward data only.

    uv run python -m scripts.fwdswitch_score            # status (report only, never acted on before the gate)
    uv run python -m scripts.fwdswitch_score --judge    # adds rule 3 (Lucid replay); only counts after the gate

Implementation of the registered rule (fixed 2026-12-11, before any judging-window row existed):
- Rows dated >= 2026-12-11 from data/forward/own822_log.csv. R = net_pnl_strict_certain / risk; no signal, unfilled
  or blank = 0 R. Paired by date over dates where Z and the candidate both have a row.
- Rule 1: one-sided t = mean(d) / (sd(d)/sqrt(n)), d = cand R - Z R per date. Holm across the 4 candidates on the
  normal one-sided p; passes if Holm-adjusted p <= 1 - Phi(2.0) = 0.02275 (the "t >= 2" level).
- Rule 2: total R(cand) >= total R(Z) + 10.
- Rule 3 (--judge): ZLEVERS one-account LucidFlex plan (Z/candidate settings, $1,300, worse of on-time / 1-min late)
  on the judging window's 1-minute bars; candidate $/yr must beat Z's. Needs bars covering the window.
- Gate: first judged after 2027-06-01 and >= 80 Z filled trades in the window.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import pandas as pd

LOG = Path("data/forward/own822_log.csv")
START, GATE_DATE, GATE_FILLS = "2026-12-11", "2027-06-01", 80
Z = "ltf_sweep"
CANDS = ("ltf_sweep#868W", "ltf_sweep#868a", "ltf_sweep#868c", "ltf_sweep#872i")
NAMES = {Z: "Z", "ltf_sweep#868W": "W", "ltf_sweep#868a": "868a", "ltf_sweep#868c": "868c", "ltf_sweep#872i": "872i"}
ALPHA = 0.5 * math.erfc(2.0 / math.sqrt(2))  # one-sided p at t = 2


def load() -> pd.DataFrame:
    d = pd.read_csv(LOG)
    d = d[(d["date"] >= START) & d["model"].isin((Z, *CANDS))].copy()
    pnl = pd.to_numeric(d["net_pnl_strict_certain"], errors="coerce")
    risk = pd.to_numeric(d["risk"], errors="coerce")
    d["R"] = (pnl / risk).where(risk > 0).fillna(0.0)
    d["fill"] = d["filled"].astype(str).str.lower().eq("true")
    return d.drop_duplicates(["date", "model"], keep="last")


def paired(d, c):
    p = d.pivot(index="date", columns="model", values="R")
    if c not in p or Z not in p:
        return pd.Series(dtype=float), pd.Series(dtype=float)
    p = p[[Z, c]].dropna()
    return p[c], p[Z]


def tstat(x):
    n = len(x)
    if n < 3 or x.std(ddof=1) == 0:
        return 0.0
    return float(x.mean() / (x.std(ddof=1) / math.sqrt(n)))


def holm(ps: dict) -> dict:
    order = sorted(ps, key=ps.get)
    out, run = {}, 0.0
    for k, c in enumerate(order):
        run = max(run, min(1.0, ps[c] * (len(order) - k)))
        out[c] = run
    return out


def replay(lo, hi):
    """Rule 3: one-account LucidFlex $/yr for Z and each candidate over [lo, hi), worse of on-time / late."""
    import scripts.lucid_levers_879_20261208 as P879
    import scripts.lucid_live_843_20261201 as L
    from backtest.recycle import Policy
    from bridge.signals import FRIEND_VARIANTS

    P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
    L.live_phase = P879._orig_live
    M.WIN["JUDGE"] = (lo, hi)
    bars = C875._bars()
    bars = bars[bars.ts >= pd.Timestamp(lo, tz="UTC") - pd.Timedelta(days=10)].reset_index(drop=True)
    last = bars.ts.max()
    if last < pd.Timestamp(hi, tz="UTC") - pd.Timedelta(days=3):
        return None, f"1-minute bars end {last.date()}, window ends {hi}: fetch bars first"
    out = {}
    for m in (Z, *CANDS):
        kw = {} if m == Z else dict(FRIEND_VARIANTS[m])
        v = []
        for late in (False, True):
            dll = P879.set_size(50, "base")
            L.POLICY = Policy.LOCK_FIRST
            t = M.capped(M.window(C850.recost(C875._book(bars, kw, 1300.0, late), "A"), "JUDGE"), dll)
            try:
                rows, _, _ = L.plan([t] if len(t) else [], False, True, True)
                _, yr, _ = M.pstats(L.series(rows, "JUDGE"), "JUDGE")
                v.append(P877.fx(yr) - P877.CROSSTRADE)
            except ValueError:
                v.append(-P877.CROSSTRADE)
        out[m] = min(v)
    return out, ""


def main() -> int:
    judge = "--judge" in sys.argv
    d = load()
    if d.empty:
        print(f"FWDSWITCH: no forward rows dated >= {START} yet.")
        return 0
    lo, hi = d["date"].min(), d["date"].max()
    zf = int(d[(d.model == Z) & d.fill].shape[0])
    gate = hi >= GATE_DATE and zf >= GATE_FILLS
    print(f"FWDSWITCH forward scorer: rows {lo}..{hi}, Z filled trades {zf}/{GATE_FILLS}, "
          f"gate date {GATE_DATE}: {'GATE OPEN' if gate else 'NOT JUDGED YET (report only)'}\n")
    zr = paired(d, CANDS[0])[1]
    print(f"  {'model':<6}{'days':>6}{'fills':>7}{'total R':>9}{'mean R/day':>12}{'vs Z: t':>9}{'Holm p':>9}"
          f"{'R1':>4}{'R2':>4}")
    print(f"  {'Z':<6}{len(zr):>6}{zf:>7}{zr.sum():>9.2f}{(zr.mean() if len(zr) else 0):>12.3f}")
    T, P, R2 = {}, {}, {}
    for c in CANDS:
        cr, z = paired(d, c)
        T[c] = tstat(cr - z)
        P[c] = 0.5 * math.erfc(T[c] / math.sqrt(2))
        R2[c] = cr.sum() >= z.sum() + 10
    H = holm(P)
    for c in CANDS:
        cr, z = paired(d, c)
        nf = int(d[(d.model == c) & d.fill].shape[0])
        print(f"  {NAMES[c]:<6}{len(cr):>6}{nf:>7}{cr.sum():>9.2f}{(cr.mean() if len(cr) else 0):>12.3f}"
              f"{T[c]:>9.2f}{H[c]:>9.3f}{'Y' if H[c] <= ALPHA else '-':>4}{'Y' if R2[c] else '-':>4}")
    if not judge:
        print("\n  Rule 3 (Lucid replay) runs with --judge once the gate is open. Nothing is acted on before then.")
        return 0
    rep, why = replay(lo, (pd.Timestamp(hi) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"))
    if rep is None:
        print(f"\n  Rule 3: {why}")
        return 0
    print("\n  Rule 3, one LucidFlex 50K, $/yr after FX and CrossTrade (worse of on-time / late): "
          + "  ".join(f"{NAMES[m]} ${v:,.0f}" for m, v in rep.items()))
    ok = [c for c in CANDS if H[c] <= ALPHA and R2[c] and rep[c] > rep[Z]]
    if not gate:
        print("\nVERDICT FWDSWITCH: not judged (gate closed); figures above are report only")
    elif ok:
        best = max(ok, key=lambda c: paired(d, c)[0].mean())
        print(f"\nVERDICT FWDSWITCH: {NAMES[best]} passes all rules; recommend to Jx (his decision)")
    else:
        print("\nVERDICT FWDSWITCH: Z stays; next check in 6 months under the same rule")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
