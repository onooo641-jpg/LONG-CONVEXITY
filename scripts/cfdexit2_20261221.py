"""CFDEXIT2 (docs/PREREG_CFDEXIT2_20261221.md): partial profit-taking (P) and a last-half-hour second trade (LH) on the
six CFD accounts, NQ 1m bars 2016-26, cost x2, CFDLEVER firm simulator.

Run: uv run python -u -m scripts.cfdexit2_20261221
"""
from __future__ import annotations

import ast
import multiprocessing as mp

import numpy as np

import scripts.cfdlever_20261219 as L

ACCTS = ["WSFunded Ultra 2-Phase 100K", "Finotive 1-Phase Pro 100K", "Finotive 1-Phase 100K", "FunderPro Classic 100K",
         "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)", "FundingPips 1-Step Flex 100K"]
VARS = [("BASE",)] + [("P", x, fr) for x in (2, 3, 4) for fr in (1 / 3, 1 / 2)] + [("LH", r) for r in ("day", "fh", "od")]
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
CM = 2.0
_G = {}


def vname(v):
    if v[0] == "P":
        return f"P{v[1]}_{round(v[2] * 100)}"
    return v[0] if v[0] == "BASE" else f"LH_{v[1]}"


def days_v(c, choice, h1, sar, dirs=None):
    import scripts.cfdimprove_20261217 as CI
    recs = _G["orig_days"](c, choice, h1, sar, dirs)
    v = _G["var"]
    if v[0] == "BASE":
        return recs
    h, l, cl, ts = c["arrs"]
    mins = c["b"].minutes_from_midnight.to_numpy()
    op = c["b"].open.to_numpy()
    by_ent = {s["ent"]: s for s in c["st"][choice[0]]}
    out = []
    for ent, S, px, legs, tss in recs:
        s = by_ent[ent]
        d, e0, last = s["drive"], int(s["e"]), int(s["last"])
        legs = [dict(g) for g in legs]
        g = legs[0]
        if v[0] == "P":
            x, fr = v[1], v[2]
            xb = int(g["x"])
            a = e0 + 2 if h1 else e0 + 1
            b = xb if g["kind"] in ("target", "close") else xb - 1
            for j in range(a, b + 1):
                fav = (h[j] - px) if d > 0 else (px - l[j])
                if fav >= x * S:
                    g["pts"] = fr * x * S + (1 - fr) * g["pts"]
                    break
            legs[0] = g
        else:
            i = next((j for j in range(e0, last + 1) if mins[j] == 15 * 60 + 24), None)
            if i is not None and int(legs[-1]["x"]) < i:
                k0 = e0
                while k0 > 0 and mins[k0] > 570:
                    k0 -= 1
                i959 = next((j for j in range(k0, e0 + 30) if mins[j] == 599), None)
                if mins[k0] == 570:
                    if v[1] == "day":
                        dd = np.sign(cl[i] - op[k0])
                    elif v[1] == "fh":
                        dd = np.sign(cl[i959] - op[k0]) if i959 is not None else 0
                    else:
                        dd = d
                    if dd != 0:
                        g2 = CI.leg(c["arrs"], i, last, cl[i], int(dd), S, 1000.0, False)
                        g2["px"] = cl[i]
                        legs.append(g2)
        out.append((ent, S, px, legs, tss))
    return out


def one(job):
    import scripts.cfdaudit_20261218 as A
    n, v = job
    _G["var"] = v
    er, payx, sizer, orb = L._G["lever"].get(n, (None, None, "flat", "none"))
    tf, te, rules = L.frames_lever(n, er, orb, CM, False)
    rf = L._G["best"].get(n, (.01, A.SET[n][1], "none"))[0]
    R = L.rules_with(rules, payx, sizer, rf, L.RF_CAP.get(n))
    yr = {y: L.sim(tf, R, lo, hi, te)[0] for y, (lo, hi) in YW.items()}
    win = {w: L.sim(tf, R, lo, hi, te)[0] for w, (lo, hi) in (("24-26", ("2024-01-01", "2026-10-29")),
                                                             ("16-20", ("2016-01-01", "2021-01-01")))}
    cash = L.sim(tf, R, "2021-01-01", "2026-10-29", te)[1]
    return n, vname(v), yr, win, cash


def w3(yr, years):
    return float(np.mean(sorted(yr[y] for y in years)[:3]))


def main():
    import scripts.cfdboost_20261218 as BO
    import scripts.cfdimprove_20261217 as CI
    import scripts.cfdtick2_20261218 as T2
    BO.setup()
    L.FINAL.clear()
    L.FINAL["FunderPro Classic 100K"] = "C1.5"                 # v1.27 settings (Finotive 1-Phase soft stop off)
    T2._G["H"] = None
    CI.leg = lambda *a: T2._tick_on(T2.leg_cs, *a)
    L._G["best"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                    for ln in open("docs/jx_runs/cfdboost_20261218.txt") if ln.strip().startswith("BEST|")}
    L._G["lever"] = {ln.strip().split("|")[1]: ast.literal_eval(ln.strip().split("|")[2])
                     for ln in open("docs/jx_runs/cfdlever_20261219.txt") if ln.strip().startswith("LEVER|")}
    L._G["sim"] = L.build_sim()
    _G["orig_days"] = CI.days
    CI.days = days_v
    jobs = [(n, v) for n in ACCTS for v in VARS]
    with mp.get_context("fork").Pool(4) as p:
        res = p.map(one, jobs)
    R = {}
    for n, vn, yr, win, cash in res:
        R.setdefault(n, {})[vn] = (yr, win, cash)
    train = [str(y) for y in range(2016, 2024)]
    print("CFDEXIT2: partial profit-taking (P x_frac%) and last-half-hour second trade (LH), NQ 1m bars, cost x2\n"
          "choice = best mean of the 3 worst years 2016-23; PASS needs 24-26 >= 1.10x BASE, walk-forward 2019-26 >= 1.05x,"
          " cash <= 1.25x\n")
    for n in ACCTS:
        r = R[n]
        print(n)
        print(f"   {'variant':9s} {'w3 16-23':>9s} {'16-20':>8s} {'24-26':>8s} {'cash':>7s}   " +
              " ".join(f"{y[2:]:>6s}" for y in YW))
        for vn, (yr, win, cash) in r.items():
            print(f"   {vn:9s} {w3(yr, train):>9,.0f} {win['16-20']:>8,.0f} {win['24-26']:>8,.0f} {cash:>7,.0f}   " +
                  " ".join(f"{yr[y] / 1000:>6.1f}" for y in YW))
        ch = max(r, key=lambda vn: (round(w3(r[vn][0], train), 6), vn == "BASE"))
        wf, wb = [], []
        for y in range(2019, 2027):
            past = [str(z) for z in range(2016, y)]
            pick = max(r, key=lambda vn: (round(w3(r[vn][0], past), 6), vn == "BASE"))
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
