"""CFDBIG Parts A and B (docs/PREREG_CFDBIG_20261223.md): close at the target, challenge risk re-chosen, firms' scaling plans.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv BIG=<fxify|fpips|venus|fin1|blue|finpro> uv run python -u -m scripts.cfdbig_20261223
"""
import datetime as dt
import inspect
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdboot_20261223 as C
import scripts.cfddeep_firm_20261217 as FM

G, L, FP = C._G, C.L, C.FP
SCALE = {"venus": (.15, .30, 0, 0, 99), "blue": (.10, .25, 4, 0, 4), "fxify": (.10, .25, 0, 2, 4)}   # profit in 90 days, step, payouts, green months, max steps


def engine():
    s = inspect.getsource(FM.firm_sim)

    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    rep("        f = floor(P)\n", """        f = floor(P)
        if F.get('tlock') and not funded:
            _need = (P['target'] + .0005) * size - st['bal']
            _pdn = st['pd'] < P.get('min_pd', 0)
            if _need <= 0:
                _need = .0055 * size if _pdn else 0.0
                if not _pdn:
                    mae, net = mae.copy(), net.copy()
                    mae[i] = 0.0; net[i] = 0.0
            elif _pdn and st['pd'] + 1 < P.get('min_pd', 0):
                _need = max(_need, .0055 * size)
            if _need > 0 and mfe[i] >= _need + (c_e[i] if te is not None else cost[i]):
                net = net.copy()
                net[i] = _need
        if funded and F.get('fin') and st['bal'] >= F['fin'][0] * size and (
                st['qd'] < fu['mode'][1] if fu['mode'][0] == 'ondemand' else st.get('fpd', 0) < fu.get('min_pd', 0)):
            _q = F['fin'][1]                                  # frame at the finisher's risk (same rows)
            mae, mfe, net, fl = (x.copy() for x in (_q['mae_usd'], _q['mfe_usd'], _q['net_pnl'], _q['fl_usd']))
            if mfe[i] >= .0055 * size + _q['gross_pnl'][i] - _q['net_pnl'][i]:
                net[i] = .0055 * size
""")
    rep('        if funded and fu.get("min_pd") and nv', """        if funded and F.get('scale'):
            _t, _s, _np, _gm, _mx = F['scale']
            _w = st.setdefault('win', None) or dict(t=ent[i], p=0.0, n=st['npay'], m=[0.0, 0.0, 0.0])
            _k = int((ent[i] - _w['t']) / np.timedelta64(30, 'D'))
            if _k >= 3:
                if _w['p'] >= _t * size and st['npay'] - _w['n'] >= _np and sum(x > 0 for x in _w['m']) >= _gm:
                    st['mult'] = min(st.get('mult', 1.0) + _s, 1.0 + _s * _mx)
                    NS[0] += 1
                _w = dict(t=ent[i], p=0.0, n=st['npay'], m=[0.0, 0.0, 0.0])
                _k = 0
            _w['p'] += nv
            _w['m'][_k] += nv
            st['win'] = _w
        if funded and fu.get("min_pd") and nv""")
    rep('pd=0, strikes=0, struck=False, paid=0.0)', 'pd=0, strikes=0, struck=False, paid=0.0, win=None, mult=1.0)')
    rep('(fu["strike"][2] if st.get("struck") else fu["split"]) * amt))', '(fu["strike"][2] if st.get("struck") else fu["split"]) * amt * st.get("mult", 1.0)))')
    rep("    st = {}\n", "    st = {}\n    NS = [0]\n")
    G["sim"] = L.build_sim(s)
    old = '            ev.append((ex[i], -F["fee"]))\n            buys += 1\n            new_account()\n            continue\n'
    assert s.count(old) == 1                                   # one account's life: stops at its loss (as cfdladder.life_src)
    s = s.replace(old, "            return ev, ent[i]\n")
    G["life"] = L.build_sim(s[:s.index("    yrs = (hi - lo).days / 365.25")] + "    return ev, None\n")


def pro_src():
    s = inspect.getsource(FP.replay)
    a = '        if not terms and a["nz"][i] and net > 0:'
    assert s.count(a) == 1
    s = s.replace(a, """        if tlock and not funded:
            tg0, nd0 = P["ev"][s["ph"]]
            need0 = (tg0 + .0005) * SIZE - s["bal"]
            if s["pd"] + 1 < nd0 or need0 <= 0:
                need0 = max(need0, .0055 * SIZE)
            if q * a["mfe"][i] >= need0 + q * (FRAC * a["px"][i] + extra + lot):
                net = need0
""" + a)
    return s.replace("events=False):", "events=False, tlock=True):", 1)


def pro_engine():
    ns = dict(FP.__dict__)
    exec(compile(pro_src(), "proT", "exec"), ns)
    return ns


def runs(key, pool, er, rf, extra, n, opt):
    lev = C.ACC[key][3][0]
    if key != "finpro":
        base = C.rules_of(key)
        R = {**base, **({"tlock": True} if "T" in opt else {}), **({"scale": SCALE[key]} if "S" in opt else {})}
        G["rules"][key] = R
        o = C.runs(key, pool, er, rf, lev, extra, n)
        G["rules"][key] = base
        return np.array(o)
    d, o, ns = G["real"], [], G["pro"]
    ns["LEV"] = FP.LEV = lev[1]
    a = {**FP.arr(d), "mfe": d.mfe.to_numpy()}
    for i, sh in G["paths"][pool][:n]:
        b = {k: a[k][i] for k in ("S", "px", "pts", "mae", "nz", "mfe")}
        b["day"] = np.array([x + dt.timedelta(int(s)) for x, s in zip(a["day"][i], sh)], dtype=object)
        o.append(ns["replay"](b, "1-Step Pro", C.LO, C.HI, ("risk", er, rf), extra=extra, tlock="T" in opt)[:2])
    return np.array(o)


def job(j):
    return j, runs(*j)


FIN = {"fxify": ((0.0, .0125, .025, .04, .06), (.005, .0075)), "blue": ((0.0, .01, .02), (.0075, .01125))}


def druns(key, pool, er, rf, X, fr, extra, n, T):
    lev = C.ACC[key][3][0]
    R = {**C.rules_of(key), "tlock": T}
    te, tf = C.frame(R, lev[0], er, extra), C.frame(R, lev[1], rf, extra)
    tg = None if X is None else C.frame(R, lev[1], fr, extra)
    sk, o = (G["skip"] if key == "blue" else None), []
    for p in G["paths"][pool][:n]:
        if X is not None:
            g = C.lay(tg, p, sk)
            R["fin"] = (X, {c: g[c].to_numpy() for c in ("mae_usd", "mfe_usd", "net_pnl", "gross_pnl", "fl_usd")})
        o.append(G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2])
    return np.array(o)


def djob(j):
    return j, druns(*j)


def partd(key, er, T):
    rf = C.ACC[key][1][1]
    with mp.get_context("fork").Pool(4) as p:
        cells = [(X, fr) for X in FIN[key][0] for fr in FIN[key][1]]
        g = dict(p.imap_unordered(djob, [(key, "16-23", er, rf, *c, 1.0, 60, T) for c in cells]))
        top = sorted(cells, key=lambda c: g[(key, "16-23", er, rf, *c, 1.0, 60, T)][:, 0].mean(), reverse=True)[:3]
        full = [(None, 0.0), *top]
        r = dict(p.imap_unordered(djob, [(key, q, er, rf, *c, e, 200, T) for c in full for q in C.POOLS for e in (0.0, 1.0)]))
    print(f"== D {key}  challenge {er:.2%} funded {rf:.3%} lock {T}; finisher: from balance X, risk; 60-history scores " +
          " ".join(f"{c[0]:.2%}/{c[1]:.2%}:{g[(key, '16-23', er, rf, *c, 1.0, 60, T)][:, 0].mean():,.0f}" for c in cells))
    for q in C.POOLS:
        for e in (0.0, 1.0):
            b = C.stat(r[(key, q, er, rf, None, 0.0, e, 200, T)])
            for c in full:
                s = C.stat(r[(key, q, er, rf, *c, e, 200, T)])
                print(f"   {q} +{e:.0f}  {'no finisher' if c[0] is None else f'X {c[0]:.2%} risk {c[1]:.3%}':22s} {s[0]:>8,.0f} ({s[0] / b[0]:.2f}x)  5% {s[1]:>7,.0f}  lose {s[2]:>5.1%}  cash {s[3]:>6,.0f}/{s[4]:>6,.0f}")


FINAL = {"fpips": [(.015, "T"), (.01, "T")], "fxify": [(.0075, "T"), (.015, "T")], "venus": [(.01, "T"), (.01, "TS")], "fin1": [(.01, "T"), (.02, "T")],
         "blue": [(.0075, "T")], "finpro": [(.02, "T")]}


def final():
    """strict best price, price must go 1 point beyond the order (mfe reduced by 1 point)."""
    d = G["real"]
    G["real"] = d.assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, d.pts))
    cells = [(k, er, o) for k, v in FINAL.items() for er, o in [(C.ACC[k][1][0], "")] + v]
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(k, q, er, C.ACC[k][1][1], e, 200, o) for k, er, o in cells for q in C.POOLS for e in (0.0, 1.0)]))
    print("Final Part A: 200 histories, strict best price, 1 point beyond the order. mean $/yr (vs current), 5%, losing, cash 50%/90%")
    for q in C.POOLS:
        for e in (0.0, 1.0):
            for k, er, o in cells:
                b, s = (C.stat(r[(k, q, x, C.ACC[k][1][1], e, 200, y)]) for x, y in ((C.ACC[k][1][0], ""), (er, o)))
                print(f"  {q} +{e:.0f} {k:7s} {er:.2%} {o or 'current':8s} {s[0]:>8,.0f} ({s[0] / b[0]:.2f}x)  5% {s[1]:>7,.0f}  lose {s[2]:>5.1%}  cash {s[3]:>6,.0f}/{s[4]:>6,.0f}")


def main():
    C.setup()
    engine()
    G["pro"] = pro_engine()
    if os.environ.get("BIG") == "final":
        return final()
    key = os.environ["BIG"]
    if os.environ.get("BIG_D"):                       # e.g. BIG_D=0.0075 (challenge risk from Part A)
        return partd(key, float(os.environ["BIG_D"]), True)
    er0, rf = C.ACC[key][1]
    opts = ["", "T"] + (["S", "TS"] if key in SCALE else [])
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(job, [(key, "16-23", er, rf, 1.0, 60, "T") for er in C.ER]))
        top = sorted(C.ER, key=lambda er: g[(key, "16-23", er, rf, 1.0, 60, "T")][:, 0].mean(), reverse=True)[:3]
        cells = [(er0, o) for o in opts] + [(er, "T") for er in top if er != er0]
        r = dict(p.imap_unordered(job, [(key, q, er, rf, e, 200, o) for er, o in cells for q in C.POOLS for e in (0.0, 1.0)]))
    pick = max([(er, "T") for er in {er0, *top}], key=lambda c: r[(key, "16-23", c[0], rf, 1.0, 200, "T")][:, 0].mean())
    print(f"== {key}  challenge {er0:.2%} funded {rf:.3%}   T = close at the target, S = scaling plan; A2 choice {pick[0]:.2%}")
    for q in C.POOLS:
        for e in (0.0, 1.0):
            b = C.stat(r[(key, q, er0, rf, e, 200, "")])
            for er, o in cells:
                s = C.stat(r[(key, q, er, rf, e, 200, o)])
                print(f"   {q} +{e:.0f}  {er:.2%} {o or 'current':8s} {s[0]:>8,.0f} ({s[0] / b[0]:.2f}x)  5% {s[1]:>7,.0f}  lose {s[2]:>5.1%}  cash {s[3]:>6,.0f}/{s[4]:>6,.0f}")


if __name__ == "__main__":
    main()
