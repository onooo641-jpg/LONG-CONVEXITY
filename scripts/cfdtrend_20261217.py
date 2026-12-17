"""CFDTREND (docs/PREREG_CFDTREND_20261217.md): day filters known at entry, on the confirmed-rules CFD book."""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdverify_replay_20261217 as R

W = {"FundingPips 1-Step Flex": 3, "Funded Squad 1-Step Lite": 2, "Goat Premium 2-Step": 1}
YW = {str(y): (f"{y}-01-01", f"{y + 1}-01-01" if y < 2026 else "2026-10-29") for y in range(2016, 2027)}
ALLY = list(range(2016, 2027))


def day_features(b, M):
    rth = b[(b.minutes_from_midnight >= 570) & (b.minutes_from_midnight <= 955)]
    g = rth.groupby("trading_date")
    d = pd.DataFrame({"o": g["open"].first(), "h": g["high"].max(), "l": g["low"].min(), "c": g["close"].last(),
                      "first": g["minutes_from_midnight"].first()})
    d = d[d["first"] == 570]
    d.index = pd.to_datetime(d.index)
    d["trend"] = ((d.c - d.o).abs() > .6 * (d.h - d.l)).astype(float)
    d["rng"] = d.h - d.l
    for n in (20, 60):
        d[f"ts{n}"] = d.trend.shift(1).rolling(n).mean()
    d["vol"] = d.rng.shift(1).rolling(20).median() / d.rng.shift(1).rolling(250).median()
    d["prevc"] = d.c.shift(1)
    d["M"] = [M.get(pd.Timestamp(x), np.nan) for x in d.index]
    d["gap"] = (d.o - d.prevc).abs() / d.M
    return d


def options():
    out = [("NONE",)]
    out += [("TS", n, q) for n in (20, 60) for q in (.30, .35, .40)]
    out += [("VOL", v) for v in (.8, .9, 1.0, 1.1)]
    out += [("DRV", x) for x in (.05, .10, .15, .20, .30)]
    out += [("GAPHI", x) for x in (.10, .25, .50)] + [("GAPLO", x) for x in (.25, .50)]
    out += [("SW", n, q) for n in (20, 60) for q in (.30, .35, .40)]
    return out


def apply(opt, st, feat, arrs):
    """-> (kept setups, dirs or None)."""
    c = arrs[2]
    if opt[0] == "NONE":
        return st, None
    keep, dirs = [], {}
    for s in st:
        day = pd.Timestamp(s["day"])
        if day not in feat.index:
            continue
        f = feat.loc[day]
        if opt[0] in ("TS", "SW"):
            v = f[f"ts{opt[1]}"]
            if not np.isfinite(v):
                continue
            ok = v >= opt[2]
            if opt[0] == "TS":
                if ok:
                    keep.append(s)
            else:
                keep.append(s)
                dirs[s["day"]] = s["drive"] if ok else -s["drive"]
            continue
        if opt[0] == "VOL":
            ok = np.isfinite(f.vol) and f.vol >= opt[1]
        elif opt[0] == "DRV":
            ok = np.isfinite(f.M) and abs(c[s["e"]] - f.o) >= opt[1] * f.M
        elif opt[0] == "GAPHI":
            ok = np.isfinite(f.gap) and f.gap >= opt[1]
        else:
            ok = np.isfinite(f.gap) and f.gap <= opt[1]
        if ok:
            keep.append(s)
    return keep, (dirs if opt[0] == "SW" else None)


def name(o):
    return o[0] + "(" + ",".join(f"{x:g}" for x in o[1:]) + ")" if len(o) > 1 else o[0]


def main():
    B.setup_rules()
    p = R.PROGRAMS["FundingPips 1-Step Flex"]
    R.PROGRAMS["FundingPips 1-Step Flex"] = (p[0], 5, p[2], p[3])
    choice = {}
    for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
        n, fam, T, f, k = line.strip().split("|")
        choice[n] = ((fam, int(T)), float(f), int(k))
    b = B.bars("NQ", "2015-01-01", "2026-10-29")
    c = B.mcache(b)
    feat = day_features(b, c["M"])
    allw = {**YW, **R.WIN}
    res = {}                                   # (program, option) -> {window: run_program tuple}
    for n in W:
        fam, f, k = choice[n]
        for o in options():
            st, dirs = apply(o, c["st"].get(fam, []), feat, c["arrs"])
            tr = B.size(B.walk(st, c["arrs"], c["M"], f, k, dirs))[n]
            res[(n, o)] = {w: R.run_program(tr, R.PROGRAMS[n][0], lo, hi) for w, (lo, hi) in allw.items()}
    print("CFDTREND: per program, 2016-23 worst-3 / mean of yearly $/yr for each filter (top 6 + NONE)")
    for n in W:
        sc = {o: (np.mean(sorted(res[(n, o)][str(y)][0] for y in range(2016, 2024))[:3]),
                  np.mean([res[(n, o)][str(y)][0] for y in range(2016, 2024)])) for o in options()}
        top = sorted(sc, key=lambda o: sc[o], reverse=True)[:6]
        print(f"  {n}: NONE {sc[('NONE',)][0]:,.0f} / {sc[('NONE',)][1]:,.0f}; " + "; ".join(
            f"{name(o)} {sc[o][0]:,.0f} / {sc[o][1]:,.0f}" for o in top))
    print("\n1. Walk-forward (fresh accounts each year)")
    print(f"{'year':>6} {'WF filters':>11} {'WF none':>9}   picks")
    wf, wn = {}, {}
    for Y in range(2019, 2027):
        tr_y = [y for y in ALLY if y < Y]
        tot = 0.0
        picks = []
        for n, m in W.items():
            sc = {o: (np.mean(sorted(res[(n, o)][str(y)][0] for y in tr_y)[:3]), np.mean([res[(n, o)][str(y)][0] for y in tr_y]))
                  for o in options()}
            best = max(sc, key=lambda o: sc[o])
            tot += m * res[(n, best)][str(Y)][0]
            picks.append(f"{n.split()[0]}:{name(best)}")
        wf[Y] = tot
        wn[Y] = sum(m * res[(n, ("NONE",))][str(Y)][0] for n, m in W.items())
        print(f"{Y:>6} {wf[Y]:>11,.0f} {wn[Y]:>9,.0f}   " + "  ".join(picks))
    a_f, a_n = np.mean(list(wf.values())), np.mean(list(wn.values()))
    print(f"average 2019-26: filters {a_f:,.0f}  none {a_n:,.0f}  ratio {a_f / a_n:.2f}; 2024-26: "
          f"{np.mean([wf[y] for y in (2024, 2025, 2026)]):,.0f} vs {np.mean([wn[y] for y in (2024, 2025, 2026)]):,.0f}")
    print("\n2. Fixed pick on 2016-23, continuous windows")
    fixed = {}
    for n in W:
        sc = {o: (np.mean(sorted(res[(n, o)][str(y)][0] for y in range(2016, 2024))[:3]),
                  np.mean([res[(n, o)][str(y)][0] for y in range(2016, 2024)])) for o in options()}
        fixed[n] = max(sc, key=lambda o: sc[o])
    R.WINS_NOW = dict(allw)
    out = {}
    for lab, pick in (("NONE (current book)", {n: ("NONE",) for n in W}), ("FIXED filters", fixed)):
        rr = {n: res[(n, pick[n])] for n in W}
        R.BOOKS["t"] = W
        L = {w: R.book_line(rr, "t", w) for w in allw}
        out[lab] = L
        print(f"  {lab:22s} " + ", ".join(f"{n.split()[0]}:{name(pick[n])}" for n in W))
        print(f"  {'':22s} " + " / ".join(f"{L[w][0]:>9,.0f}" for w in R.WIN) + f"  cash 24-26 {L['24-26'][1]:,.0f}")
        print(f"  {'':22s} years " + " ".join(f"{y[2:]}:{L[y][0] / 1000:,.0f}K" for y in YW))
    fx = out["FIXED filters"]["24-26"]
    va, vb = a_f >= 1.10 * a_n, fx[0] >= 1.10 * 129105 and fx[1] <= 15000
    print(f"\nVERDICT: (a) WF {a_f:,.0f} vs 1.10 x {a_n:,.0f} -> {'met' if va else 'NOT met'}; (b) fixed 24-26 {fx[0]:,.0f} vs "
          f"{1.1 * 129105:,.0f}, cash {fx[1]:,.0f} -> {'met' if vb else 'NOT met'} => {'BETTER' if va and vb else 'no change'}")


if __name__ == "__main__":
    main()
