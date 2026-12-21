"""CFDREGIME (docs/PREREG_CFDREGIME_20261221.md): risk multiplier by a regime known before entry (V volatility,
T trend efficiency, D drive strength; expanding terciles), six CFD accounts, NQ 1m bars, cost x2, CFDLEVER engine.

Run: uv run python -u -m scripts.cfdregime_20261221
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdexit2_20261221 as X
import scripts.cfdlever_20261219 as L

VARS = [("BASE",)] + [(f, way) for f in ("V", "T", "D") for way in ("up", "down")]
_G = {}


def vname(v):
    return v[0] if v[0] == "BASE" else f"{v[0]}_{v[1]}"


def features(c):
    """-> {entry datetime64: (V, T, D)} known before the entry."""
    b = c["b"]
    td = pd.to_datetime(b.trading_date).dt.date.to_numpy()
    mins = b.minutes_from_midnight.to_numpy()
    cl = b.close.to_numpy()
    op = b.open.to_numpy()
    closes = pd.Series(cl[mins == 959], index=td[mins == 959])
    closes = closes[~closes.index.duplicated(keep="last")]
    out = {}
    Mser = pd.Series(c["M"]).sort_index()
    for s in c["st"][("OD", 575)]:
        day = pd.Timestamp(s["day"])
        m = c["M"].get(day, np.nan)
        prevM = Mser[Mser.index < day].tail(250)
        V = m / prevM.median() if len(prevM) >= 50 and np.isfinite(m) else np.nan
        pc = closes[closes.index < day.date()].tail(21)
        T = abs(pc.iloc[-1] - pc.iloc[0]) / pc.diff().abs().sum() if len(pc) == 21 else np.nan
        k0 = int(s["e"])
        while k0 > 0 and mins[k0] > 570:
            k0 -= 1
        S = 0.125 * m if np.isfinite(m) else np.nan
        D = abs(s["px"] - op[k0]) / S if mins[k0] == 570 and np.isfinite(S) and S > 0 else np.nan
        out[s["ent"]] = (V, T, D)
    return out


def multipliers(feat, v):
    if v[0] == "BASE":
        return {}
    i = "VTD".index(v[0])
    ents = sorted(feat)
    vals = [feat[e][i] for e in ents]
    hist, mult = [], {}
    lo_hi = (0.5, 1.0, 1.5) if v[1] == "up" else (1.5, 1.0, 0.5)
    for e, x in zip(ents, vals):
        if np.isfinite(x) and len(hist) >= 250:
            q1, q2 = np.percentile(hist, [100 / 3, 200 / 3])
            mult[e] = lo_hi[0] if x <= q1 else (lo_hi[2] if x > q2 else lo_hi[1])
        if np.isfinite(x):
            hist.append(x)
    return mult


def frame_m(recs, rules, lev, risk, cost_mult=1.0):
    """CI.frame with the per-day risk multiplier (capped as pre-registered)."""
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdscale_20261217 as SC
    size = rules["size"]
    cap = _G.get("cap", 9.9)
    rows = []
    for ent, S, px, legs, ts in recs:
        m = min(_G["mult"].get(ent, 1.0), cap)
        n = min(risk * m * size / (S * 2.0), lev * size / (px * 2.0))
        net = cum = mae = mfe = flt = cost = 0.0
        for g in legs:
            cst = n * 2.0 * SC.COST_FRAC * g["px"] * cost_mult
            v = n * 2.0 * g["pts"] - cst
            ex = ts[g["x"]]
            if SC.NEWS and v > 0 and SC._news_hit(ex):
                v = 0.0
            mae = max(mae, -cum + n * 2.0 * g["mae"])
            mfe = max(mfe, cum + n * 2.0 * g["mfe"])
            flt = max(flt, n * 2.0 * g["mae"] + cst)
            cum += v
            net += v
            cost += cst
        rows.append((ent, ts[legs[-1]["x"]], mae, mfe, net + cost, net, flt - cost))
    df = pd.DataFrame(rows, columns=["entry_ts", "exit_ts", "mae_usd", "mfe_usd", "gross_pnl", "net_pnl", "fl_usd"])
    df["entry_ts"] = pd.to_datetime(df.entry_ts).dt.tz_localize("UTC")
    df["exit_ts"] = pd.to_datetime(df.exit_ts).dt.tz_localize("UTC")
    return df


def one(job):
    n, v = job
    X._G["var"] = ("BASE",)
    _G["mult"] = _G["mults"][vname(v)]
    _G["cap"] = 1.0 if n.startswith("FundingPips") else 9.9
    r = X.one((n, ("BASE",)))
    return (n, vname(v)) + r[2:]


def main():
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    import ast
    BO.setup()
    L.FINAL.clear()
    L.FINAL["FunderPro Classic 100K"] = "C1.5"
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    X._G["orig_days"] = CI.days
    CI.days = X.days_v
    CI.frame = frame_m
    feat = features(BO._G["NQ"])
    _G["mults"] = {vname(v): multipliers(feat, v) for v in VARS}
    for vn, m in _G["mults"].items():
        if m:
            s = pd.Series(m)
            print(f"  {vn}: days sized {len(s)}, x0.5 {np.mean(s == .5):.0%}, x1 {np.mean(s == 1):.0%}, x1.5 {np.mean(s == 1.5):.0%}")
    jobs = [(n, v) for n in X.ACCTS for v in VARS]
    with mp.get_context("fork").Pool(4) as p:
        res = p.map(one, jobs)
    R = {}
    for n, vn, yr, win, cash in res:
        R.setdefault(n, {})[vn] = (yr, win, cash)
    train = [str(y) for y in range(2016, 2024)]
    print("\nCFDREGIME: risk x0.5/x1/x1.5 by regime tercile (V volatility, T trend, D drive), NQ 1m bars, cost x2\n"
          "choice = best mean of the 3 worst years 2016-23; PASS needs 24-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x,"
          " cash <= 1.25x\n")
    for n in X.ACCTS:
        r = R[n]
        print(n)
        print(f"   {'variant':9s} {'w3 16-23':>9s} {'16-20':>8s} {'24-26':>8s} {'cash':>7s}   " +
              " ".join(f"{y[2:]:>6s}" for y in X.YW))
        for vn, (yr, win, cash) in r.items():
            print(f"   {vn:9s} {X.w3(yr, train):>9,.0f} {win['16-20']:>8,.0f} {win['24-26']:>8,.0f} {cash:>7,.0f}   " +
                  " ".join(f"{yr[y] / 1000:>6.1f}" for y in X.YW))
        ch = max(r, key=lambda vn: (round(X.w3(r[vn][0], train), 6), vn == "BASE"))
        wf, wb = [], []
        for y in range(2019, 2027):
            past = [str(z) for z in range(2016, y)]
            pick = max(r, key=lambda vn: (round(X.w3(r[vn][0], past), 6), vn == "BASE"))
            wf.append(r[pick][0][str(y)])
            wb.append(r["BASE"][0][str(y)])
        b24, c24 = r["BASE"][1]["24-26"], r[ch][1]["24-26"]
        ok = (ch != "BASE" and c24 >= 1.10 * b24 and np.mean(wf) >= 1.05 * np.mean(wb)
              and r[ch][2] <= 1.25 * r["BASE"][2])
        print(f"   choice {ch}: 24-26 {c24:,.0f} vs BASE {b24:,.0f} ({c24 / b24:.2f}x); walk-forward 2019-26 "
              f"{np.mean(wf):,.0f} vs {np.mean(wb):,.0f} ({np.mean(wf) / np.mean(wb):.2f}x); cash {r[ch][2]:,.0f} vs "
              f"{r['BASE'][2]:,.0f} -> {'STAGE 1 PASS' if ok else 'FAIL'}\n")


if __name__ == "__main__":
    main()
