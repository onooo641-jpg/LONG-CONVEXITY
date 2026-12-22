"""CFDTICK2 (docs/PREREG_CFDTICK2_20261218.md): trigger-side SL/TP anchoring and a close-based stop, on real US100 ticks.

  --ticks TRADES.csv I N OUT   (GitHub) replay variants A0, A1, C1.25, C1.5, C2 per trade, 1 s latency; tick hours from
                               the CFDFILLS cache (scripts.cfdfills_20261218.fetch_hour)
  --summary OUT.csv PART...    merge slices, print statistics
  --price                      select on NQ bars 2016-23, price on the tick table 2024-26 (CFDREAL basis)
"""
from __future__ import annotations

import multiprocessing as mp
import sys
from pathlib import Path

import os

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.cfdfills_20261218 as C  # noqa: E402

VAR = ("A0", "A1", "C1.25", "C1.5", "C2")
LAT = 1.0
OUT_CSV = "data/public/cfdtick2_us100.csv"


def replay2(tr: dict, tk: np.ndarray, v: str) -> dict:
    d, S, K = tr["d"], tr["S"], C.FC.K
    t0 = pd.Timestamp(tr["ent_utc"]).timestamp() + LAT
    tf = pd.Timestamp(tr["flat_utc"]).timestamp() + LAT
    i = C.first_at(tk, t0)
    if i is None or tk[i, 0] > t0 + 120:
        return dict(pts=np.nan, kind="no_ticks")
    ask, bid = tk[i, 1], tk[i, 2]
    px = ask if d > 0 else bid                       # fill
    q0 = px if v == "A0" else (bid if d > 0 else ask)  # anchor
    sl, tp = q0 - d * S, q0 + d * K * S
    H = float(v[1:]) if v.startswith("C") else None
    hard = q0 - d * H * S if H else sl
    j = i + 1
    if tr["h2"]:
        th = tk[i, 0] + 60.0
        jh = C.first_at(tk, th)
        if jh is None or tk[jh, 0] >= tf:
            jf = C.first_at(tk, tf)
            k = jf if jf is not None else len(tk) - 1
            qq = tk[k, 2] if d > 0 else tk[k, 1]
            return dict(pts=(qq - px) * d, kind="close")
        qq = tk[jh, 2] if d > 0 else tk[jh, 1]
        if d * (qq - sl) <= 0 or d * (qq - tp) >= 0:
            return dict(pts=(qq - px) * d, kind="min1")
        j = jh + 1
    t, a, b = tk[j:, 0], tk[j:, 1], tk[j:, 2]
    trig = b if d > 0 else a
    live = t < tf
    ev = []                                           # (time, price, kind)
    hs = np.flatnonzero(live & ((trig <= hard) if d > 0 else (trig >= hard)))
    if len(hs):
        ev.append((t[hs[0]], trig[hs[0]], "stop" if not H else "hard"))
    ht = np.flatnonzero(live & ((trig >= tp) if d > 0 else (trig <= tp)))
    if len(ht):
        ev.append((t[ht[0]], tp, "target"))
    if H and live.any():
        tl, pl = t[live], trig[live]
        mi = np.floor(tl / 60.0)
        last = np.r_[np.flatnonzero(mi[1:] != mi[:-1]), len(mi) - 1]     # last tick of each minute = bar close
        cl = pl[last]
        beyond = np.flatnonzero((cl <= sl) if d > 0 else (cl >= sl))
        for kk in beyond:
            te = (mi[last[kk]] + 1) * 60.0 + LAT
            jx = C.first_at(tk, te)
            if jx is None or tk[jx, 0] >= tf:
                break
            # the minute must have fully ended before this tick (complete bar)
            ev.append((tk[jx, 0], tk[jx, 2] if d > 0 else tk[jx, 1], "soft"))
            break
    if ev:
        te_, pr, kind = min(ev, key=lambda x: (x[0], x[2] != "hard"))
        return dict(pts=(pr - px) * d, kind=kind)
    jf = C.first_at(tk, tf)
    k = jf if jf is not None else len(tk) - 1
    qq = tk[k, 2] if d > 0 else tk[k, 1]
    return dict(pts=(qq - px) * d, kind="close")


def _replay_as_lat(tr, tk, lat):
    """Plug into cfdfills.ticks_slice: its 'latency' loop runs over variant ids 0..4."""
    return replay2(tr, tk, VAR[int(lat)])


def summary(out: str, parts: list[str]) -> None:
    f = pd.concat([pd.read_csv(p) for p in parts]).sort_values(["date", "rule", "h2"])
    keep = ["date", "rule", "h2", "d", "S", "m_kind", "m_pts"]
    cols = {}
    for k, v in enumerate(VAR):
        cols[f"pts_L{k}"] = f"pts_{v}"
        cols[f"kind_L{k}"] = f"kind_{v}"
    f = f[keep + list(cols)].rename(columns=cols)
    f.to_csv(out, index=False)
    print(f"CFDTICK2 tick replay, Dukascopy US100, {f.date.min()} .. {f.date.max()}, trades {len(f)}, latency 1 s\n")
    for (r, h), g in f.groupby(["rule", "h2"]):
        print(f"{r} h2={h}: n {len(g)}  bar-model mean R {np.nanmean(g.m_pts / g.S):+.3f}")
        for v in VAR:
            x = g[f"pts_{v}"] / g.S
            kinds = g[f"kind_{v}"].value_counts().to_dict()
            print(f"   {v:6s} mean R {np.nanmean(x):+.3f}  vs bar {np.nanmean(x - g.m_pts / g.S):+.3f}  kinds {kinds}")
        print()


# ------------------------------------------------------------------ pricing (local)
_G = {}


def leg_cs(arrs, e0, last, px, d, S, k, h1):
    """NQ-bar leg with a close-based soft stop at S and a hard stop at H*S (H in _G['H']); intrabar if H is None."""
    import scripts.cfdaudit_20261218 as A
    H = _G.get("H")
    if H is None:
        return A.leg_audit(arrs, e0, last, px, d, S, k, h1)
    h, l, c, ts = arrs
    stop, hard, tgt = px - d * S, px - d * H * S, px + d * k * S
    worst = best = 0.0
    j = e0 + 1
    if j > last:
        return dict(x=e0, xp=c[e0], pts=0.0, mae=0.0, mfe=0.0, kind="none", viol=False)
    if h1:
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        worst, best = max(adv, 0.0), max(fav, 0.0)
        r = (c[j] - px) * d
        if r <= -S or r >= k * S or j == last:
            return dict(x=j, xp=px + d * r, pts=r, mae=max(worst, -r), mfe=best, kind="min1", viol=False)
        j += 1
    while j <= last:
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        if (l[j] <= hard) if d > 0 else (h[j] >= hard):
            return dict(x=j, xp=hard, pts=-H * S, mae=max(worst, H * S), mfe=max(best, fav, 0.0), kind="hard", viol=False)
        worst, best = max(worst, adv), max(best, fav)
        if (h[j] >= tgt) if d > 0 else (l[j] <= tgt):
            return dict(x=j, xp=tgt, pts=k * S, mae=worst, mfe=max(best, k * S), kind="target", viol=False)
        if (c[j] <= stop) if d > 0 else (c[j] >= stop):
            r = (c[j] - px) * d
            return dict(x=j, xp=c[j], pts=r, mae=max(worst, -r), mfe=best, kind="soft", viol=False)
        j += 1
    return dict(x=last, xp=c[last], pts=(c[last] - px) * d, mae=worst, mfe=best, kind="close", viol=False)


HCAP = {"Funded Squad 1-Step Lite 100K": 1.4, "Finotive 1-Phase Pro 100K": 1.6}


def price_one(n):
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    g = _G["best"].get(n, (.01, A.SET[n][1], "none"))
    out = [f"== {n}  risk funded {g[0]:.2%} challenge {g[1]:.2%}"]

    def run(H, tick_var, cm):
        _G["H"] = H
        A.DR.clear()
        if tick_var:
            A.DR.update(_G["dr"][tick_var])
        tf, te, rules = BO.frames(n, *g, cm)
        win = {w: CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
        dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
        yv = [CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
        return win, dip, float(np.mean(sorted(yv)[:3]))

    ticks_ok = n != BO.FSQ
    tk = (lambda v: v if ticks_ok else None)
    cm_real = 1.0 if ticks_ok else 2.0
    res = {}
    for v in ("A0", "A1"):
        res[v] = run(None, tk(v), cm_real)
        w, dip, _ = res[v]
        out.append(f"    {v:6s} real fills 24-26 {w['24-26']:>8,.0f}  16-20 {w['16-20']:>8,.0f}  cash {dip:>7,.0f}  ratio {w['24-26'] / dip:.1f}x")
    a1 = res["A1"][0]["24-26"] >= res["A0"][0]["24-26"]
    base = "A1" if a1 else "A0"
    out.append(f"    step 1: A1 {'ADOPTED' if a1 else 'not adopted'} (baseline {base})")
    # step 2: select on NQ bars 2016-23 at cost x2
    cands = [None] + [h for h in (1.25, 1.5, 2.0) if h <= HCAP.get(n, 9)]
    sel = {}
    for h in cands:
        sel[h] = run(h, None, 2.0)
        w, dip, w3 = sel[h]
        out.append(f"    select {('intrabar' if h is None else f'C{h}'):8s} NQ bars cost x2: worst3 16-23 {w3:>8,.0f}  16-20 {w['16-20']:>8,.0f}")
    pick = max(cands, key=lambda h: (round(sel[h][2], 6), h is None))
    if pick is None:
        out.append("    step 2: intrabar stop kept (selection on 2016-23)")
        return "\n".join(out)
    rv = f"C{pick:g}"
    # judged like A0/A1: the current-rule NQ leg plus the tick outcome of the variant (bars at cost x2 without ticks)
    w, dip, _ = run(None if ticks_ok else pick, tk(rv), cm_real)
    bw, bdip, _ = res[base]
    ok = (w["24-26"] >= 1.10 * bw["24-26"] and sel[pick][0]["16-20"] >= 0
          and w["24-26"] / dip >= 0.8 * bw["24-26"] / bdip)
    out.append(f"    step 2: chosen {rv}: real fills 24-26 {w['24-26']:,.0f} vs baseline {bw['24-26']:,.0f}"
               f" ({w['24-26'] / bw['24-26']:.2f}x), cash {dip:,.0f} -> {'ADOPT' if ok else 'not adopted'}")
    return "\n".join(out)


def price():
    import ast
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    BO.setup()
    t = pd.read_csv(OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr"] = {v: {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{v.replace('.', '_')}") - r.m_pts) / r.S))
                    for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in VAR}
    CI.leg = lambda *a: _tick_on(leg_cs, *a)
    best = {}
    for ln in open("docs/jx_runs/cfdboost_20261218.txt"):
        if ln.strip().startswith("BEST|"):
            _, n, g = ln.strip().split("|")
            best[n] = ast.literal_eval(g)
    _G["best"] = best
    print("CFDTICK2 pricing: step 1 trigger-side anchoring (A1) vs current (A0) on real fills; step 2 close-based stop,")
    print("chosen on NQ bars 2016-23 at cost x2, judged on real fills 2024-26 (Funded Squad: cost x2, no tick coverage).\n")
    with mp.get_context("fork").Pool(len(A.SET)) as p:
        for o in p.map(price_one, list(A.SET)):
            print(o + "\n")


def _tick_on(base, arrs, e0, last, px, d, S, k, h1):
    import scripts.cfdaudit_20261218 as A
    g = base(arrs, e0, last, px, d, S, k, h1)
    if not A.DR:
        return g
    t = pd.Timestamp(arrs[3][e0]).tz_localize("UTC").tz_convert("America/New_York")
    v = A.DR.get((str(t.date()), t.hour * 60 + t.minute, int(bool(h1))))
    if os.environ.get("CFDUS100"):   # CFDAUDIT4 B: the US100 trade itself (direction, stop, tick fills, tick path)
        rng = _G.get("us_rng")
        if v is None:
            if rng and rng[0] <= str(t.date()) <= rng[1]:      # NQ traded, US100 did not: no trade
                g = dict(g)
                g["pts"], g["mae"], g["mfe"] = 0.0, 0.0, 0.0
                g["xp"] = px
            return g
        if len(v) > 4 and np.isfinite(v[4]):
            g = dict(g)
            g["pts"] = v[4] * S
            g["xp"] = px + d * g["pts"]
            tm = v[2] * S if np.isfinite(v[2]) else g["mae"]
            tb = v[3] * S if np.isfinite(v[3]) else g["mfe"]
            g["mae"], g["mfe"] = max(tm, -g["pts"], 0.0), max(tb, g["pts"], 0.0)
        return g
    if v is not None and v[0] == d and np.isfinite(v[1]):
        g = dict(g)
        g["pts"] = g["pts"] + v[1] * S
        g["xp"] = px + d * g["pts"]
        g["mae"] = max(g["mae"], -g["pts"])
        if len(v) > 2 and np.isfinite(v[2]):          # CFDTICKPATH: open P&L extremes from the tick path
            mode = os.environ.get("CFDTICKPATH")
            tm, tb = v[2] * S, v[3] * S
            if mode == "replace":
                g["mae"], g["mfe"] = max(tm, -g["pts"], 0.0), max(tb, g["pts"], 0.0)
            elif mode == "max":
                g["mae"], g["mfe"] = max(g["mae"], tm), max(g["mfe"], tb)
    return g

FINAL = {"Finotive 1-Phase 100K": "C1.25", "FunderPro Classic 100K": "C1.5"}   # CFDTICK2 step-2 adoptions; others A1


def final_one(n):
    """Dashboard row at the adopted v1.24 settings: real fills + first-payout stats (same as CFDREAL)."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    g = _G["best"].get(n, (.01, A.SET[n][1], "none"))
    ticks_ok = n != BO.FSQ
    _G["H"] = None
    A.DR.clear()
    if ticks_ok:
        A.DR.update(_G["dr"][FINAL.get(n, "A1")])
    tf, te, rules = BO.frames(n, *g, 1.0 if ticks_ok else 2.0)
    win = {w: CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
    dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
    fp = BO.first_pay(tf, te, rules)
    lab = n.replace(" 100K", "").replace(" (+EA add-on assumed 20%)", "") + f" [{FINAL.get(n, 'A1')}]"
    return (f"  {lab:46s} {win['24-26']:>8,.0f} {win['16-20']:>8,.0f} {dip:>7,.0f} {win['24-26'] / dip:>6.1f}x"
            f" {fp[0]:>5.0f} {fp[1]:>5.0f} {fp[2]:>7,.0f} {fp[3]:>7,.0f} {fp[4]:>6.0%}")


def final():
    import ast
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    BO.setup()
    t = pd.read_csv(OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr"] = {v: {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{v.replace('.', '_')}") - r.m_pts) / r.S))
                    for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in VAR}
    CI.leg = lambda *a: _tick_on(leg_cs, *a)
    _G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                  for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    print("CFDFINAL: every CFD account at its adopted v1.24 settings on real fills (Funded Squad: cost x2, no ticks).")
    print("First payout: starts every 2nd trading day 2024-01..2026-04 (as CFDREAL).\n")
    print(f"  {'account [stop]':46s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s} {'ratio':>7s} {'d50':>5s} {'d90':>5s}"
          f" {'fees':>7s} {'1stpay':>7s} {'unpaid':>6s}")
    with mp.get_context("fork").Pool(len(A.SET)) as p:
        for o in p.map(final_one, list(A.SET)):
            print(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--ticks":
        C.replay = _replay_as_lat
        C.LATS = tuple(float(k) for k in range(len(VAR)))
        C.ticks_slice(a[1], int(a[2]), int(a[3]), a[4])
    elif a[0] == "--summary":
        summary(a[1], a[2:])
    elif a[0] == "--price":
        price()
    elif a[0] == "--final":
        final()
