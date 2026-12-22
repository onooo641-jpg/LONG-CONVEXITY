"""CFDBOOST + CFDREAL (docs/PREREG_CFDBOOST_20261218.md).

    uv run python -u -m scripts.cfdboost_20261218 | tee docs/jx_runs/cfdboost_20261218.txt
    VMODE=real uv run python -u -m scripts.cfdboost_20261218 | tee docs/jx_runs/cfdreal_20261218.txt
"""
from __future__ import annotations

import ast
import itertools
import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

HOLA = "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)"
LITE = "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)"
FP = "FundingPips 1-Step Flex 100K"
FSQ = "Funded Squad 1-Step Lite 100K"
ACC = [n for n in A.SET]                       # the 7 dashboard accounts
F_OVR = {FSQ: .15}                             # CFDCOST2
LEV_EF = {FP: (20, 5)}                         # (challenge, funded) leverage; others CI.LEV both
COMM0 = {HOLA: 1.0}                            # $8/lot RT funded, $/pt per lot
COMM = dict(COMM0)
RF = (.0075, .01, .0125, .015)
ER = (.01, .0125, .015, .02)
L3 = ("none", "ES full", "ES split", "YM full", "YM split")
HI = "2026-10-29"
_G = {}


def choice(n):
    fam, f, k = CI.choices()[n]
    return fam, F_OVR.get(n, f), k


def levs(n):
    lv = CI.LEV.get(n, 20)
    return LEV_EF.get(n, (lv, lv))


COMM_USD = {}                                  # $ per lot per round trip where not Hola's $8 (CFDAUDIT4: FunderPro)


def comm(df, recs, rules, lev, risk, cv, usd=8.0):
    if not cv:
        return df
    size = rules["size"]
    c = [usd * min(risk * size / (S * 2.0), lev * size / (px * 2.0)) * 2.0 / cv * len(legs) for _, S, px, legs, _ in recs]
    df = df.copy()
    c = pd.Series(c, index=df.index)
    df["net_pnl"], df["fl_usd"] = df.net_pnl - c, df.fl_usd + c
    return df


def leg_frames(n, mk, rf, er, levdiv, cm, cv):
    c = _G[mk]
    h2 = A.SET[n][0] if n in A.SET else False
    fam, f, k = choice(n)
    rules = F3.P[n][0]
    le, lf = levs(n)
    recs = CI.days(c, (fam, f, k), h2, False)
    tf = comm(CI.frame(recs, rules, lf / levdiv, rf, cm), recs, rules, lf / levdiv, rf, cv)
    te = CI.frame(recs, rules, le / levdiv, er, cm)
    return tf, te


def merge(a, b):
    x = pd.concat([a, b])
    x["d"] = x.entry_ts.dt.tz_convert("America/New_York").dt.date
    g = x.groupby("d").agg(entry_ts=("entry_ts", "min"), exit_ts=("exit_ts", "max"), mae_usd=("mae_usd", "sum"),
                           mfe_usd=("mfe_usd", "sum"), gross_pnl=("gross_pnl", "sum"), net_pnl=("net_pnl", "sum"),
                           fl_usd=("fl_usd", "sum"))
    return g.sort_values("entry_ts").reset_index(drop=True)


def frames(n, rf, er, l3, cm, fee_mult=1.0):
    cv = COMM.get(n, 0.0)
    if l3 == "none":
        tf, te = leg_frames(n, "NQ", rf, er, 1.0, cm, cv)
    else:
        mk, how = l3.split()
        div, rs = (2.0, 1.0) if how == "full" else (1.0, 0.5)
        a = leg_frames(n, "NQ", rf * rs, er * rs, div, cm, cv)
        b = leg_frames(n, mk, rf * rs, er * rs, div, cm, cv)
        tf, te = merge(a[0], b[0]), merge(a[1], b[1])
    rules = dict(F3.P[n][0])
    rules["fee"] = rules["fee"] * fee_mult
    return tf, te, rules


def stats(n, rf, er, l3, cm):
    tf, te, rules = frames(n, rf, er, l3, cm)
    yv = [CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for lo, hi in CI.YRS.values()]
    win = {w: CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
    y24 = win["24-26"]
    dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
    return float(np.mean(sorted(yv)[:3])), win, dip


def boost_one(n):
    er0 = A.SET[n][1]
    base = (.01, er0, "none")
    rfs = [r for r in RF if not (n == FSQ and r > .0125)]
    grid = [g for g in itertools.product(rfs, ER, L3)]
    res = {g: stats(n, *g, 2.0) for g in grid}
    best = max(res, key=lambda g: (round(res[g][0], 6), g == base))
    b2, o2 = res[best], res[base]
    b1, o1 = stats(n, *best, 1.0), stats(n, *base, 1.0)
    ratio = lambda r: r[1]["24-26"] / r[2] if r[2] > 0 else np.inf
    ok = (best != base and b2[1]["24-26"] >= 1.10 * o2[1]["24-26"] and b2[1]["16-20"] >= 0
          and b1[1]["24-26"] >= o1[1]["24-26"] and ratio(b2) >= 0.8 * ratio(o2))
    top = sorted(res, key=lambda g: -res[g][0])[:8]
    out = [f"== {n}  adopted rf {base[0]:.2%} er {base[1]:.2%} {base[2]}  ->  chosen rf {best[0]:.2%} er {best[1]:.2%} {best[2]}"]
    for g in top + ([base] if base not in top else []):
        w3, win, dip = res[g]
        out.append(f"    rf {g[0]:.2%} er {g[1]:.2%} {g[2]:9s} worst3 {w3:>8,.0f}  $/yr " + " / ".join(f"{win[w]:>8,.0f}" for w in CI.WINS)
                   + f"  cash {dip:>7,.0f}" + ("  <adopted" if g == base else "") + ("  <chosen" if g == best else ""))
    out.append(f"    cost x2 24-26: adopted {o2[1]['24-26']:,.0f} (cash {o2[2]:,.0f})  chosen {b2[1]['24-26']:,.0f} (cash {b2[2]:,.0f})"
               f"  {b2[1]['24-26'] / o2[1]['24-26']:.2f}x;  cost x1 24-26: adopted {o1[1]['24-26']:,.0f} chosen {b1[1]['24-26']:,.0f}"
               f"  -> {'ADOPT' if ok else 'KEEP adopted'}")
    out.append(f"    BEST|{n}|{best if ok else base}")
    return "\n".join(out)


def setup():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = A.leg_tick
    CI.LEV[LITE] = 20
    A.AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    for mk in ("NQ", "ES", "YM"):
        c = B.mcache(B.bars(mk, "2015-01-01", HI))
        A.OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
        _G[mk] = c


def main():
    setup()
    print("CFDBOOST: funded risk x challenge risk x second index; chosen on worst-3 years 2016-23 at cost x2; judged 2024-26.\n")
    with mp.get_context("fork").Pool(len(ACC)) as p:
        for o in p.map(boost_one, ACC):
            print(o + "\n")


# ------------------------------------------------------------------ Part B: real-fill stats
def first_pay(tf, te, rules):
    ent = tf.entry_ts.dt.tz_convert(None).to_numpy()
    starts = ent[(ent >= np.datetime64("2024-01-01")) & (ent < np.datetime64("2026-05-01"))][::2]
    days, fees, first, unpaid = [], [], [], 0
    for s in starts:
        ev = sorted(CI.firm_sim2(tf, rules, pd.Timestamp(s).strftime("%Y-%m-%d %H:%M"), HI, te=te, events=True)[4],
                    key=lambda x: x[0])
        paid = [(t, a) for t, a in ev if a > 0 and abs(a - rules["fee"]) > 1e-6]
        if not paid:
            unpaid += 1
            continue
        t1, a1 = paid[0]
        days.append((t1 - ev[0][0]) / np.timedelta64(1, "D"))
        fees.append(-sum(a for t, a in ev if a < 0 and t <= t1))
        first.append(a1)
    if not days:                                   # CFDFIRMS5: a program that never pays (no crash on empty lists)
        return np.nan, np.nan, np.nan, np.nan, 1.0
    return np.median(days), np.percentile(days, 90), np.median(fees), np.median(first), unpaid / len(starts)


def real_one(job):
    label, n, g, ticks, cv = job
    A.DR.clear()
    if ticks:
        A.DR.update(_G["dr"])
    COMM.clear()
    COMM.update(COMM0)
    if cv is not None:
        COMM[n] = cv
    out = []
    for tag, cm, fm in (("real", 1.0 if ticks else 2.0, 1.0), ("quoted", 1.0, 1.0), ("real, fees 50%", 1.0 if ticks else 2.0, .5)):
        if tag == "quoted":
            A.DR.clear()
        elif ticks:
            A.DR.update(_G["dr"])
        tf, te, rules = frames(n, *g, cm, fm)
        win = {w: CI.firm_sim2(tf, rules, lo, hi, te=te)[0] for w, (lo, hi) in CI.WINS.items()}
        dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[1]
        if tag == "real":
            fp = first_pay(tf, te, rules)
            out.append(f"  {label:44s} {win['24-26']:>8,.0f} {win['16-20']:>8,.0f} {dip:>7,.0f} {win['24-26'] / dip:>6.1f}x"
                       f" {fp[0]:>5.0f} {fp[1]:>5.0f} {fp[2]:>7,.0f} {fp[3]:>7,.0f} {fp[4]:>6.0%}")
        else:
            out[-1] += f" | {tag} {win['24-26']:>8,.0f}"
    return out[0]


def real_main():
    setup()
    t = pd.read_csv(A.TICKS)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr"] = {(r.date, int(r.T), int(r.h2)): (int(r.d), float(r.dR_L1)) for r in t.itertuples()}
    best = {}
    try:
        for ln in open("docs/jx_runs/cfdboost_20261218.txt"):
            if ln.strip().startswith("BEST|"):
                _, n, g = ln.strip().split("|")
                best[n] = ast.literal_eval(g)
    except FileNotFoundError:
        pass
    jobs = []
    for n in ACC:
        g = best.get(n, (.01, A.SET[n][1], "none"))
        ticks = n != FSQ and g[2] == "none"
        jobs.append((n.replace(" 100K", "").replace(" (+EA add-on assumed 20%)", "") + ("" if n != HOLA else " $1/pt"),
                     n, g, ticks, None))
    jobs.append(("Hola Prime 1-Step Fly $10/pt lot", HOLA, best.get(HOLA, (.01, .01, "none")), True, 10.0))
    jobs.append(("Hola Prime 2-Step Lite ($0 comm.)", LITE, (.01, .01, "none"), True, 0.0))
    print("CFDREAL: every account at its final settings on real fills (NQ legs: tick adjustment + model cost; other legs:")
    print("cost x2). First payout: starts every 2nd trading day 2024-01..2026-04.\n")
    print(f"  {'account':44s} {'24-26':>8s} {'16-20':>8s} {'cash':>7s} {'ratio':>7s} {'d50':>5s} {'d90':>5s}"
          f" {'fees':>7s} {'1stpay':>7s} {'unpaid':>6s}")
    with mp.get_context("fork").Pool(len(jobs)) as p:
        for o in p.map(real_one, jobs):
            print(o)


if __name__ == "__main__":
    {"real": real_main}.get(os.environ.get("VMODE"), main)()
