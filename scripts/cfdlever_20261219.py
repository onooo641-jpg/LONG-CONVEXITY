"""CFDLEVER (docs/PREREG_CFDLEVER_20261219.md): more profit levers for the 7 CFD accounts.

  --ticks TRADES.csv I N OUT   (GitHub) L4 limit-entry replays (15 variants), 1 s latency, CFDFILLS tick cache
  --summary OUT.csv PART...    merge slices, per-trade statistics (2024 selection / 2025-26 check)
  --bars                       L3 -> L2 -> L1 -> L5 selection on NQ bars 2016-23, judged on real fills 2024-26
"""
from __future__ import annotations

import itertools
import multiprocessing as mp
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.cfdfills_20261218 as C  # noqa: E402

ENTRIES = ("A1", "LB30", "LB60", "LM30", "LM60")
STOPS = (None, 1.25, 1.5)
VAR = tuple((e, h) for h in STOPS for e in ENTRIES)
# TICKHARNESS Addendum B: CFDLEVER_QUOTE=prev replays with the EA's own quote rule (0 s delay; every decision uses the
# last tick at or before its second) instead of the model's (first tick at or after the second + 1 s).
QUOTE = os.environ.get("CFDLEVER_QUOTE", "next")
LAT = 0.0 if QUOTE == "prev" else 1.0
OUT_CSV = os.environ.get("CFDLEVER_OUT", "data/public/cfdlever_us100.csv")


def at(tk, t):
    """Index of the quote used for a decision at time t (model: first tick >= t; EA: last tick <= t)."""
    if QUOTE != "prev":
        return C.first_at(tk, t)
    i = int(np.searchsorted(tk[:, 0], t, side="right")) - 1
    return i if i >= 0 else None


def vname(v):
    e, h = v
    return e if h is None else f"{e}_C{h:g}"


def replay3(tr: dict, tk: np.ndarray, entry: str, H) -> dict:
    d, S, K = tr["d"], tr["S"], C.FC.K
    t0 = pd.Timestamp(tr["ent_utc"]).timestamp() + LAT
    tf = pd.Timestamp(tr["flat_utc"]).timestamp() + LAT
    i = at(tk, t0)
    if i is None or abs(tk[i, 0] - t0) > 120:
        return dict(pts=np.nan, kind="no_ticks", lim=np.nan)
    ask0, bid0 = tk[i, 1], tk[i, 2]
    filled = 1.0
    if entry == "A1":
        fi, px, q0 = i, (ask0 if d > 0 else bid0), (bid0 if d > 0 else ask0)
    else:
        W = float(entry[2:])
        L = (bid0 if d > 0 else ask0) if entry[1] == "B" else 0.5 * (ask0 + bid0)
        q0 = bid0 if d > 0 else ask0
        t, a, b = tk[i + 1:, 0], tk[i + 1:, 1], tk[i + 1:, 2]
        ok = (t <= t0 + W) & (t < tf) & ((a <= L) if d > 0 else (b >= L))
        hit = np.flatnonzero(ok)
        if len(hit):
            fi, px = i + 1 + hit[0], L
        else:                                         # market fallback, re-anchored on the quote then
            fi = at(tk, t0 + W)
            if fi is None or tk[fi, 0] >= tf:
                return dict(pts=0.0, kind="unfilled", lim=0.0)
            px, q0 = (tk[fi, 1], tk[fi, 2]) if d > 0 else (tk[fi, 2], tk[fi, 1])
            filled = 0.0
    sl, tp = q0 - d * S, q0 + d * K * S
    hard = q0 - d * H * S if H else sl
    j = fi + 1
    if tr["h2"]:
        th = tk[fi, 0] + 60.0
        jh = at(tk, th)
        if jh is None or tk[jh, 0] >= tf:
            jf = at(tk, tf)
            k = jf if jf is not None else len(tk) - 1
            qq = tk[k, 2] if d > 0 else tk[k, 1]
            return dict(pts=(qq - px) * d, kind="close", lim=filled, _fi=fi, _px=px, _xt=tk[k, 0])
        qq = tk[jh, 2] if d > 0 else tk[jh, 1]
        if d * (qq - sl) <= 0 or d * (qq - tp) >= 0:
            return dict(pts=(qq - px) * d, kind="min1", lim=filled, _fi=fi, _px=px, _xt=tk[jh, 0])
        j = jh + 1
    t, a, b = tk[j:, 0], tk[j:, 1], tk[j:, 2]
    trig = b if d > 0 else a
    live = t < tf
    ev = []
    hs = np.flatnonzero(live & ((trig <= hard) if d > 0 else (trig >= hard)))
    if len(hs):
        ev.append((t[hs[0]], trig[hs[0]], "stop" if not H else "hard"))
    ht = np.flatnonzero(live & ((trig >= tp) if d > 0 else (trig <= tp)))
    if len(ht):
        ev.append((t[ht[0]], tp, "target"))
    if H and live.any():
        tl, pl = t[live], trig[live]
        mi = np.floor(tl / 60.0)
        last = np.r_[np.flatnonzero(mi[1:] != mi[:-1]), len(mi) - 1]
        cl = pl[last]
        beyond = np.flatnonzero((cl <= sl) if d > 0 else (cl >= sl))
        for kk in beyond:
            te = (mi[last[kk]] + 1) * 60.0 + LAT
            jx = at(tk, te)
            if jx is None or tk[jx, 0] >= tf:
                break
            ev.append((tk[jx, 0], tk[jx, 2] if d > 0 else tk[jx, 1], "soft"))
            break
    if ev:
        tx, pr, kind = min(ev, key=lambda x: (x[0], x[2] != "hard"))
        return dict(pts=(pr - px) * d, kind=kind, lim=filled, _fi=fi, _px=px, _xt=tx)
    jf = at(tk, tf)
    k = jf if jf is not None else len(tk) - 1
    qq = tk[k, 2] if d > 0 else tk[k, 1]
    return dict(pts=(qq - px) * d, kind="close", lim=filled, _fi=fi, _px=px, _xt=tk[k, 0])


def path_ext(tr, tk, r):
    """CFDTICKPATH: worst and best open P&L (points, closing-side quote: BID for a long, ASK for a short) from the fill
    tick to the exit tick inclusive, as the platform shows floating P&L. NaN when the trade has no tick fill."""
    if "_fi" not in r:
        return np.nan, np.nan
    d, fi, px, xt = tr["d"], r["_fi"], r["_px"], r["_xt"]
    j = int(np.searchsorted(tk[:, 0], xt, side="right"))
    q = tk[fi:max(j, fi + 1), 2] if d > 0 else tk[fi:max(j, fi + 1), 1]
    pl = (q - px) * d
    return float(max(-pl.min(), 0.0)), float(max(pl.max(), 0.0))


def _replay_as_lat(tr, tk, lat):
    r = replay3(tr, tk, *VAR[int(lat)])
    if os.environ.get("CFDTICKPATH"):
        r["mae"], r["mfe"] = path_ext(tr, tk, r)
    return {k: v for k, v in r.items() if not k.startswith("_")}


def load_dr4(t):
    """Per variant: (date, T, h2) -> (d, tick-minus-bar R[, tick worst open R, tick best open R]). The last two only with
    CFDTICKPATH set and a table that has the mae_/mfe_ columns (docs/PREREG_CFDTICKPATH_20261222.md)."""
    t = t.rename(columns=lambda c: c.replace(".", "_"))
    path = bool(os.environ.get("CFDTICKPATH"))
    us = bool(os.environ.get("CFDUS100"))
    out = {}
    if us:   # CFDAUDIT4 B: (d, dR, maeR, mfeR, tick R) per row; the book uses the US100 trade as it stands
        import scripts.cfdtick2_20261218 as T2
        T2._G["us_rng"] = (str(t.date.min()), str(t.date.max()))
        for v in VAR:
            nm = vname(v).replace(".", "_")
            hm = f"mae_{nm}" in t
            out[vname(v)] = {(r.date, int(r.T), int(r.h2)):
                             (int(r.d), float((getattr(r, f"pts_{nm}") - r.m_pts) / r.S),
                              float(getattr(r, f"mae_{nm}") / r.S) if hm else np.nan,
                              float(getattr(r, f"mfe_{nm}") / r.S) if hm else np.nan,
                              float(getattr(r, f"pts_{nm}") / r.S))
                             for r in t.itertuples()}
        return out
    for v in VAR:
        nm = vname(v).replace(".", "_")
        has = path and f"mae_{nm}" in t
        out[vname(v)] = {(r.date, int(r.T), int(r.h2)):
                         ((int(r.d), float((getattr(r, f"pts_{nm}") - r.m_pts) / r.S))
                          + ((float(getattr(r, f"mae_{nm}") / r.S), float(getattr(r, f"mfe_{nm}") / r.S)) if has else ()))
                         for r in t.itertuples()}
    return out


def summary(out: str, parts: list[str]) -> None:
    f = pd.concat([pd.read_csv(p) for p in parts]).sort_values(["date", "rule", "h2"])
    keep = ["date", "rule", "h2", "d", "S", "m_kind", "m_pts"]
    cols = {}
    for k, v in enumerate(VAR):
        cols[f"pts_L{k}"] = f"pts_{vname(v)}"
        cols[f"kind_L{k}"] = f"kind_{vname(v)}"
        cols[f"lim_L{k}"] = f"lim_{vname(v)}"
        if f"mae_L{k}" in f:
            cols[f"mae_L{k}"] = f"mae_{vname(v)}"
            cols[f"mfe_L{k}"] = f"mfe_{vname(v)}"
    f = f[keep + list(cols)].rename(columns=cols).reset_index(drop=True)
    f.to_csv(out, index=False)
    stats(f)


def stats(f: pd.DataFrame) -> None:
    f = f.reset_index(drop=True)
    print(f"CFDLEVER L4 limit-entry tick replay, Dukascopy US100, {f.date.min()} .. {f.date.max()}, trades {len(f)}, latency 1 s\n")
    yr = f.date.str[:4]
    for (r, h), g in f.groupby(["rule", "h2"]):
        print(f"{r} h2={h}: n {len(g)}  (2024 n {int((yr[g.index] == '2024').sum())})")
        for v in VAR:
            nm = vname(v)
            x = g[f"pts_{nm}"] / g.S
            y = yr[g.index]
            lim = g[f"lim_{nm}"]
            print(f"   {nm:10s} mean R all {np.nanmean(x):+.4f}  2024 {np.nanmean(x[y == '2024']):+.4f}"
                  f"  2025-26 {np.nanmean(x[y >= '2025']):+.4f}  limit filled {np.nanmean(lim):.0%}")
        print()


# ------------------------------------------------------------------ bar levers (local)
_G = {}
RF_CAP = {"Finotive 1-Phase Pro 100K": .016, "Finotive 1-Phase 100K": .016, "Funded Squad 1-Step Lite 100K": .0125}
FINAL = {"Finotive 1-Phase 100K": "C1.25", "FunderPro Classic 100K": "C1.5"}
ER3 = (None, .025, .03)
PAYX = (None, .01, .02, .04)
SIZER = ("flat", "press", "protect", "cushion6", "cushion8")   # "recover" removed: Addendum A (compliance)
ORB = ("none", "600 full", "600 split", "615 full", "615 split")


def sizer_fn(kind, rf, cap):
    """-> m(bal, D, size): multiplier on the frame's funded trade (frame sized at rf)."""
    def m(bal, D, size):
        cush = bal + D * size
        if kind == "flat":
            x = 1.0
        elif kind == "press":
            x = float(np.clip(1 + bal / (D * size), 1, 2))
        elif kind == "protect":
            x = float(np.clip(cush / (D * size), .5, 1))
        elif kind == "recover":
            x = float(np.clip(1 + max(-bal, 0.0) / (D * size), 1, 2))
        else:
            N = 6.0 if kind == "cushion6" else 8.0
            x = float(np.clip(cush / N / size, .005, .02)) / rf
        return min(x, cap / rf) if cap else x
    return m


def build_sim(fsrc=None):
    """firm_sim2 copy with a per-trade funded multiplier (F['sizer'], capped by the trade's leverage room 'mmax').
    fsrc: optional patched firm_sim source (CFDADDON Addendum A); default = the engine's own."""
    import inspect
    import scripts.cfddeep_firm_20261217 as FM
    import scripts.cfdimprove_20261217 as CI
    src = fsrc or inspect.getsource(FM.firm_sim)
    src = src.replace("def firm_sim(t, F, lo, hi, cm=1.0, events=False):",
                      "def firm_sim3(t, F, lo, hi, cm=1.0, events=False, te=None):")
    old = "    fl = mae + cm * cost\n"
    assert old in src
    src = src.replace(old, old + (
        "    if 'fl_usd' in t:\n"
        "        fl = t.fl_usd.to_numpy() + (cm - 1.0) * cost\n"
        "    mm_f = t.mmax.to_numpy() if 'mmax' in t else np.full(len(t), np.inf)\n"
        "    A_f = (mae, mfe, net, fl)\n"
        "    A_e = A_f\n"
        "    if te is not None:\n"
        "        te = te[(te.entry_ts >= lo) & (te.entry_ts < hi)]\n"
        "        c_e = (te.gross_pnl - te.net_pnl).to_numpy()\n"
        "        fl_e = (te.fl_usd.to_numpy() + (cm - 1.0) * c_e) if 'fl_usd' in te else te.mae_usd.to_numpy() + cm * c_e\n"
        "        A_e = (te.mae_usd.to_numpy(), te.mfe_usd.to_numpy(), te.net_pnl.to_numpy() - (cm - 1.0) * c_e, fl_e)\n"
        "    SZ = F.get('sizer')\n"
        "    D_f = F['funded']['dd']\n"))
    old2 = '        funded = st["phase"] == len(phases) - 1\n'
    assert old2 in src
    src = src.replace(old2, old2 + (
        "        mae, mfe, net, fl = A_f if funded else A_e\n"
        "        if funded and SZ is not None:\n"
        "            _m = min(SZ(st['bal'], D_f, size), mm_f[i])\n"
        "            mae, mfe, net, fl = (mae.copy(), mfe.copy(), net.copy(), fl.copy())\n"
        "            mae[i] *= _m; mfe[i] *= _m; net[i] *= _m; fl[i] *= _m\n"), 1)
    ns = dict(FM.__dict__)
    exec(compile(src, "firm_sim3", "exec"), ns)
    return ns["firm_sim3"]


def sim(tf, rules, lo, hi, te):
    return _G["sim"](tf, rules, lo, hi, te=te)


def frames_lever(n, er, orb, cm, ticks):
    """Funded and challenge frames at the adopted settings with challenge risk er and the optional ORB trade."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    rf, er0, _ = _G["best"].get(n, (.01, A.SET[n][1], "none"))
    er = er0 if er is None else er
    c = BO._G["NQ"]
    h2 = A.SET[n][0]
    fam, f, k = BO.choice(n)
    rules = F3P(n)
    le, lf = BO.levs(n)
    cv = BO.COMM.get(n, 0.0)
    import scripts.cfdtick2_20261218 as T2
    T2._G["H"] = float(FINAL[n][1:]) if (n in FINAL and not ticks) else None   # close-stop on bars where adopted
    A.DR.clear()
    if ticks:
        A.DR.update(_G["dr"][FINAL.get(n, "A1")])
    if orb == "none":
        recs = CI.days(c, (fam, f, k), h2, False)
        tf = BO.comm(frame_mm(recs, rules, lf, rf, cm), recs, rules, lf, rf, cv, BO.COMM_USD.get(n, 8.0))
        te = frame_mm(recs, rules, le, er, cm)
        if os.environ.get("CFDCOMM_EVAL"):          # CFDCOMMFIX (23 Dec): commission in the challenge phase too
            te = BO.comm(te, recs, rules, le, er, cv, BO.COMM_USD.get(n, 8.0))
        return tf, te, rules
    T, how = orb.split()
    rs = 1.0 if how == "full" else 0.5
    recs = CI.days(c, (fam, f, k), h2, False)
    A.DR.clear()
    orecs = CI.days(c, (("ORB", int(T)), .15, 4), h2, False)
    # direction of each OD day (known at 09:35/09:50) and of each ORB signal, from the signal tables
    nyd = lambda e: pd.Timestamp(e).tz_localize("UTC").tz_convert("America/New_York").date()
    odd = {nyd(s["ent"]): s["drive"] for s in c["st"][fam]}
    ord_ = {s["ent"]: s["drive"] for s in c["st"][("ORB", int(T))]}
    if ticks:
        A.DR.update(_G["dr"][FINAL.get(n, "A1")])
    a_f = BO.comm(frame_mm(recs, rules, lf, rf * rs, cm), recs, rules, lf, rf * rs, cv, BO.COMM_USD.get(n, 8.0))
    a_e = frame_mm(recs, rules, le, er * rs, cm)
    keep = []
    for r in orecs:
        dd = nyd(r[0])
        if dd in odd and ord_.get(r[0]) is not None and ord_[r[0]] != odd[dd]:
            continue
        keep.append(r)
    b_f = BO.comm(frame_mm(keep, rules, lf, rf * rs, 2.0), keep, rules, lf, rf * rs, cv)
    b_e = frame_mm(keep, rules, le, er * rs, 2.0)
    return merge_mm(a_f, b_f), merge_mm(a_e, b_e), rules


def F3P(n):
    import scripts.cfdfirms3_20261217 as F3
    return dict(F3.P[n][0])


def frame_mm(recs, rules, lev, risk, cm):
    """CI.frame plus 'mmax' = leverage room / size, so a funded multiplier never exceeds the leverage cap."""
    import scripts.cfdimprove_20261217 as CI
    df = CI.frame(recs, rules, lev, risk, cm)
    size = rules["size"]
    mm = []
    for ent, S, px, legs, ts in recs:
        n_r, n_l = risk * size / (S * 2.0), lev * size / (px * 2.0)
        mm.append(n_l / min(n_r, n_l))
    df["mmax"] = mm
    return df


def merge_mm(a, b):
    x = pd.concat([a, b])
    x["d"] = x.entry_ts.dt.tz_convert("America/New_York").dt.date
    g = x.groupby("d").agg(entry_ts=("entry_ts", "min"), exit_ts=("exit_ts", "max"), mae_usd=("mae_usd", "sum"),
                           mfe_usd=("mfe_usd", "sum"), gross_pnl=("gross_pnl", "sum"), net_pnl=("net_pnl", "sum"),
                           fl_usd=("fl_usd", "sum"), mmax=("mmax", "min"))
    return g.sort_values("entry_ts").reset_index(drop=True)


def rules_with(rules, payx, sizer, rf, cap):
    r = dict(rules)
    fu = dict(r["funded"])
    if payx is not None:
        if fu["mode"][0] == "every":
            fu["min_pay"] = max(fu.get("min_pay", 0.0), payx)
        else:
            m = fu["mode"]
            fu["mode"] = (m[0], m[1], m[2], max(m[3], payx))
    r["funded"] = fu
    if sizer != "flat":
        r["sizer"] = sizer_fn(sizer, rf, cap)
    return r


def evaluate(n, g, cm, ticks):
    """g = (er, payx, sizer, orb) -> (worst-3 2016-23, {win: $/yr}, cash)."""
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    er, payx, sizer, orb = g
    tf, te, rules = frames_lever(n, er, orb, cm, ticks)
    rf = _G["best"].get(n, (.01, A.SET[n][1], "none"))[0]
    cap = RF_CAP.get(n)
    R = rules_with(rules, payx, sizer, rf, cap)
    yv = [sim(tf, R, lo, hi, te)[0] for lo, hi in CI.YRS.values()]
    win = {w: sim(tf, R, lo, hi, te)[0] for w, (lo, hi) in CI.WINS.items()}
    dip = sim(tf, R, "2021-01-01", CI.WINS["24-26"][1], te)[1]
    return float(np.mean(sorted(yv)[:3])), win, dip


def lever_one(n):
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    ticks_ok = n != BO.FSQ
    cm_real = 1.0 if ticks_ok else 2.0
    base = (None, None, "flat", "none")
    out = [f"== {n}"]
    cur = base
    steps = []
    for pos, opts in ((0, ER3), (1, PAYX), (2, SIZER), (3, ORB)):
        res = {}
        for o in opts:
            g = cur[:pos] + (o,) + cur[pos + 1:]
            res[o] = evaluate(n, g, 2.0, False)
        pick = max(opts, key=lambda o: (round(res[o][0], 6), o == cur[pos]))
        nm = ("L3 challenge risk", "L2 payout threshold", "L1 funded sizing", "L5 ORB second trade")[pos]
        for o in opts:
            w3, win, dip = res[o]
            out.append(f"    {nm:20s} {str(o):10s} worst3 16-23 {w3:>8,.0f}  16-20 {win['16-20']:>8,.0f}  24-26 {win['24-26']:>8,.0f}"
                       f"  cash {dip:>7,.0f}" + ("  <chosen" if o == pick else ""))
        if pick != base[pos]:
            steps.append(base[:pos] + (pick,) + base[pos + 1:])
        cur = cur[:pos] + (pick,) + cur[pos + 1:]
    b0 = evaluate(n, base, cm_real, ticks_ok)
    out.append(f"    baseline (CFDFINAL settings) real fills 24-26 {b0[1]['24-26']:,.0f}  cash {b0[2]:,.0f}")

    def judge(g):
        r = evaluate(n, g, cm_real, ticks_ok)
        r2 = evaluate(n, g, 2.0, False)
        ok = (r[1]["24-26"] >= 1.10 * b0[1]["24-26"] and r2[1]["16-20"] >= 0
              and r[1]["24-26"] / r[2] >= 0.8 * b0[1]["24-26"] / b0[2])
        return ok, r, r2

    adopted = base
    if cur != base:
        ok, r, r2 = judge(cur)
        out.append(f"    bundle {cur}: real fills 24-26 {r[1]['24-26']:,.0f} ({r[1]['24-26'] / b0[1]['24-26']:.2f}x)  cash {r[2]:,.0f}"
                   f"  16-20 x2 {r2[1]['16-20']:,.0f}  -> {'ADOPT' if ok else 'fail'}")
        if ok:
            adopted = cur
        else:
            passing = []
            for g in steps:
                ok1, r1, r21 = judge(g)
                out.append(f"    single {g}: real fills 24-26 {r1[1]['24-26']:,.0f} ({r1[1]['24-26'] / b0[1]['24-26']:.2f}x)"
                           f"  cash {r1[2]:,.0f}  16-20 x2 {r21[1]['16-20']:,.0f}  -> {'pass' if ok1 else 'fail'}")
                if ok1:
                    passing.append((r21[0], g))
            if passing:
                adopted = max(passing)[1]
    else:
        out.append("    nothing chosen over the current settings on 2016-23")
    if adopted != base:
        r = evaluate(n, adopted, cm_real, ticks_ok)
        out.append(f"    ADOPTED {adopted}: real fills 24-26 {r[1]['24-26']:,.0f}  16-20 {r[1]['16-20']:,.0f}  cash {r[2]:,.0f}")
    out.append(f"    LEVER|{n}|{adopted}")
    return "\n".join(out)


def bars():
    import ast
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(T2.OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr"] = {v: {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{v.replace('.', '_')}") - r.m_pts) / r.S))
                    for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in T2.VAR}
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    _G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                  for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    _G["sim"] = build_sim()
    print("CFDLEVER bar levers: L3 challenge risk -> L2 payout threshold -> L1 funded sizing -> L5 ORB second trade,")
    print("each chosen on NQ bars 2016-23 at cost x2 (worst-3 years); bundle judged on real fills 2024-26 vs CFDFINAL.\n")
    with mp.get_context("fork").Pool(len(A.SET)) as p:
        for o in p.map(lever_one, list(A.SET)):
            print(o + "\n")


# ------------------------------------------------------------------ L4 pricing (local)
L4PICK = {}   # filled from the tick table by the pre-registered 2024 rule


def l4_pick(f):
    """Per (rule, h2) and stop type: entry with the highest 2024 mean R; kept only if its 2025-26 mean R beats A1's."""
    f = f.reset_index(drop=True)
    y = f.date.str[:4]
    out = {}
    for (r, h), g in f.groupby(["rule", "h2"]):
        yy = y[g.index]
        for H in STOPS:
            names = [vname((e, H)) for e in ENTRIES]
            m24 = {nm: np.nanmean((g[f"pts_{nm}"] / g.S)[yy == "2024"]) for nm in names}
            m25 = {nm: np.nanmean((g[f"pts_{nm}"] / g.S)[yy >= "2025"]) for nm in names}
            best = max(names, key=lambda nm: (round(m24[nm], 9), nm == names[0]))
            ok = best != names[0] and m25[best] > m25[names[0]]
            out[(r, int(h), H)] = (names[0], best if ok else names[0], m24[best], m25[best], m25[names[0]])
    return out


def l4_one(job):
    n, base_v, cand_v = job
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    res = {}
    for v in (base_v, cand_v):
        _G["dr"] = {FINAL.get(n, "A1"): _G["dr4"][v]}
        lever = _G["lever"].get(n, (None, None, "flat", "none"))
        res[v] = evaluate(n, lever, 1.0, True)
    b, c = res[base_v], res[cand_v]
    ok = c[1]["24-26"] >= 1.05 * b[1]["24-26"]
    return (f"  {n:52s} {base_v:>9s} {b[1]['24-26']:>8,.0f} (cash {b[2]:>6,.0f})  {cand_v:>10s} {c[1]['24-26']:>8,.0f}"
            f" (cash {c[2]:>6,.0f})  {c[1]['24-26'] / b[1]['24-26']:.2f}x  16-20 {c[1]['16-20']:>7,.0f}  -> {'ADOPT' if ok else 'keep market'}")


def l4():
    import ast
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(OUT_CSV)
    picks = l4_pick(t)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr4"] = {vname(v): {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{vname(v).replace('.', '_')}") - r.m_pts) / r.S))
                            for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in VAR}
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    _G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                  for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    _G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                   for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    _G["sim"] = build_sim()
    print("CFDLEVER L4 limit entry: pick per rule and stop type on 2024 ticks, kept only if 2025-26 mean R beats market (A1);")
    print("account adopts it if real-fill 2024-26 $/yr >= 1.05x market entry at the adopted settings.\n")
    for k, (a1, pick, m24, m25, m25a) in sorted(picks.items(), key=str):
        print(f"  {k[0]} h2={k[1]} stop {'intrabar' if k[2] is None else 'C' + format(k[2], 'g'):8s}: pick {pick:11s}"
              f" (2024 {m24:+.4f}; 2025-26 {m25:+.4f} vs market {m25a:+.4f})")
    print()
    jobs = []
    for n in A.SET:
        if n == BO.FSQ:
            continue
        fam, f, k = BO.choice(n)
        H = float(FINAL[n][1:]) if n in FINAL else None
        a1, pick, *_ = picks[(f"OD{fam[1]}", int(A.SET[n][0]), H)]
        if pick != a1:
            jobs.append((n, a1, pick))
        else:
            print(f"  {n:52s} market entry kept (no limit variant chosen for its rule)")
    with mp.get_context("fork").Pool(max(len(jobs), 1)) as p:
        for o in p.map(l4_one, jobs):
            print(o)


ENTRY = {"Finotive 1-Phase Pro 100K": "LB60", "FunderPro Classic 100K": "LB30_C1.5", "WSFunded Ultra 2-Phase 100K": "LB60"}


def final_one(n):
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    ticks = n != BO.FSQ
    v = ENTRY.get(n, FINAL.get(n, "A1").replace("C", "A1_C") if n in FINAL else "A1")
    _G["dr"] = {FINAL.get(n, "A1"): _G["dr4"][v]}
    lever = _G["lever"].get(n, (None, None, "flat", "none"))
    er, payx, sizer, orb = lever
    tf, te, rules = frames_lever(n, er, orb, 1.0 if ticks else 2.0, ticks)
    R = rules_with(rules, payx, sizer, _G["best"].get(n, (.01,))[0], RF_CAP.get(n))
    win = {w: CI.firm_sim2(tf, R, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
    dip = CI.firm_sim2(tf, R, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
    fp = BO.first_pay(tf, te, R)
    lab = n.replace(" 100K", "").replace(" (+EA add-on assumed 20%)", "") + f" [{v}{'' if er is None else f' ch{er:.1%}'}]"
    return (f"  {lab:50s} {win['24-26']:>8,.0f} {win['16-20']:>8,.0f} {dip:>7,.0f} {win['24-26'] / dip:>6.1f}x"
            f" {fp[0]:>5.0f} {fp[1]:>5.0f} {fp[2]:>7,.0f} {fp[3]:>7,.0f} {fp[4]:>6.0%}")


def final():
    import ast
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    t = pd.read_csv(OUT_CSV)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr4"] = {vname(v): {(r.date, int(r.T), int(r.h2)): (int(r.d), float((getattr(r, f"pts_{vname(v).replace('.', '_')}") - r.m_pts) / r.S))
                            for r in t.rename(columns=lambda c: c.replace(".", "_")).itertuples()} for v in VAR}
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    _G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                  for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    _G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                   for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    print("CFDFINAL2: every CFD account at its adopted settings after CFDLEVER, real fills (Funded Squad: cost x2, no ticks).")
    print("First payout: starts every 2nd trading day 2024-01..2026-04 (as CFDREAL).\n")
    print(f"  {'account [entry/stop]':50s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s} {'ratio':>7s} {'d50':>5s} {'d90':>5s}"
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
    elif a[0] == "--final":
        final()
    elif a[0] == "--l4":
        l4()
    elif a[0] == "--stats":
        stats(pd.read_csv(OUT_CSV))
    elif a[0] == "--bars":
        bars()
