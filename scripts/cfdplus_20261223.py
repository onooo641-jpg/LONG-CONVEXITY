"""CFDPLUS (docs/PREREG_CFDPLUS_20261223.md): challenge-only stop/target, Blueberry paid resets, untried account types.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdplus_20261223 <data|A|BC>
"""
import copy
import inspect
import multiprocessing as mp
import pickle
import sys
from pathlib import Path

import numpy as np

MODE = sys.argv[1] if len(sys.argv) > 1 else ""               # read before the imports below, which change sys.argv

import scripts.cfdfour_20261223 as X
import scripts.cfdverify_20261223 as V

L, C, G = X.L, X.L.C, X.L.G
FS, KS, BARS = (.0625, .09, .125, .175, .25, .35), (3, 5, 8, 12, 99), Path("data/cache/cfdplus_bars.pkl")
BASE, ERS = (.125, 8), (.005, .0075, .01, .015, .02)


def data():
    """One bar record per day for each stop/target pair; best price before the exit is strict (the stop's own minute is not counted)."""
    import scripts.cfdaudit_20261218 as A
    import scripts.finpro_20261223 as FP
    import scripts.cfdscale_20261217 as SC
    s = inspect.getsource(A.leg_audit)
    a = 'mfe=max(best, fav, 0.0), kind="stop"'
    assert s.count(a) == 1
    exec(compile(s.replace(a, 'mfe=max(best, 0.0), kind="stop"'), "strict", "exec"), A.__dict__)
    s = inspect.getsource(FP.load)
    for a, b in (('("OD", 575), 0.125, 8 ', '("OD", 575), *FK '), ("return recs(True), recs(False), recs(False, -1)", "return recs"),
                 ("CI.days(c, (fam, f, k)", "CI.days(c, (fam, *FK)")):
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    ns = dict(FP.__dict__, FK=BASE)
    exec(compile(s, "loadfk", "exec"), ns)
    recs = ns["load"]()
    C.setup()
    old, out = G["real"], {}
    nd = SC.NEWS_DAYS if SC.NEWS else set()
    for f in FS:
        for k in KS:
            ns["FK"] = (f, k)
            d = recs(False)
            assert (d.ent.to_numpy() == old.ent.to_numpy()).all()
            d["mfe"] = np.maximum(d.mfe - 1.0, d.pts)
            m = d.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
            m = m.dt.hour * 60 + m.dt.minute
            nz = (m.between(595, 605) & (d.pts > 0) & np.array([SC.NEWS and (nd is None or q in nd) for q in d.day])).to_numpy()
            out[(f, k)] = (d, nz)
    pickle.dump(out, open(BARS, "wb"))
    y = np.array([q.year >= 2024 for q in old.day])
    t = old.pts / old.S
    print(f"adopted setting, average result per trade in stops: ticks/bars mix {t[y].mean():.3f} (24-26); bars {(out[BASE][0].pts / out[BASE][0].S)[y].mean():.3f}")
    print("stop | target | 16-23 and 24-26: average result per day in % of price before costs, share of winning days")
    for (f, k), (d, _) in out.items():
        r = (d.pts / d.px * 100).to_numpy()
        print(f"  {f:.4f} x{k:<3d} {r[~y].mean():.4f} {np.mean(r[~y] > 0):.0%}   {r[y].mean():.4f} {np.mean(r[y] > 0):.0%}")


def accounts():
    """name: rules, (challenge sizing, funded sizing), present challenge risk = cap, funded risk, skip news days."""
    p = lambda k: C.rules_of(k)
    f = X.table()
    return {"Venus": (p("venus"), (20, 20), .01, .01, False), "Finotive 1-Phase": (p("fin1"), (10, 10), .02, .01, False),
            "FundingPips Flex": (p("fpips"), (20, 5), .015, .01, False), "FXIFY Pay Later 200K": (p("fxify"), (4, 4), .015, .005, False),
            "Blueberry Flex": (V.flex(835., 8)[0], (8, 8), .0075, .0075, True), "FTMO Swing": (f["FTMO 2-Step 100K low leverage"][0], (6, 6), .0075, .0075, False),
            "BrightFunded": (f["BrightFunded 2-Step Bright 100K"][0], (8, 8), .015, .0125, False), "WSFunded Ultra": (V.W["WSFunded Ultra 100K"][0], (8, 8), .02, .0125, False)}


def jobA(j):
    n, q, fk, er, x, nh = j
    R, lev, _, rf, skip = copy.deepcopy(ACC[n])
    R["tlock"] = True
    sk = G["skip"] if skip else None
    G["real"], G["nz"] = Q[fk]
    te = C.frame(R, lev[0], er, x)
    G["real"], G["nz"] = Q[BASE]
    tf = C.frame(R, lev[1], rf, x)
    return j, np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q][:nh]])


def partA():
    global ACC, Q
    Q = pickle.load(open(BARS, "rb"))
    ACC = accounts()
    ers = {n: [e for e in ERS if e <= a[2] + 1e-9] for n, a in ACC.items()}
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(jobA, [(n, "16-23", fk, e, 1., 60) for n in ACC for fk in Q for e in ers[n]], chunksize=4))
        m = {(n, fk): max((g[(n, "16-23", fk, e, 1., 60)][:, 0].mean(), e) for e in ers[n]) for n in ACC for fk in Q}
        tot = {fk: sum(m[(n, fk)][0] for n in ACC) for fk in Q}
        print("16-23, +1 point, 60 histories: total over 8 accounts, challenge setting (rows stop, columns target " + "/".join(map(str, KS)) + ")")
        for f in FS:
            print(f"  {f:.4f} " + " ".join(f"{tot[(f, k)]:>9,.0f}" for k in KS))
        top = max(tot, key=tot.get)
        print("chosen:", top, "| best per account:", {n: max(Q, key=lambda fk: m[(n, fk)][0]) for n in ACC}, flush=True)
        r = dict(p.imap_unordered(jobA, [(n, q, fk, m[(n, fk)][1], x, 200) for n in ACC for fk in {top, BASE} for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
    s = lambda n, q, fk, x: C.stat(r[(n, q, fk, m[(n, fk)][1], x, 200)])
    print("account | risk now/new | 16-23 +1 now -> new | 24-26 +0, +1, +2 now -> new | cash now -> new (24-26, +1)")
    for n in ACC:
        print(f"  {n:22s} {m[(n, BASE)][1]:.2%}/{m[(n, top)][1]:.2%} | {s(n, '16-23', BASE, 1.)[0]:,.0f} -> {s(n, '16-23', top, 1.)[0]:,.0f} | "
              + ", ".join(f"{s(n, '24-26', BASE, x)[0]:,.0f} -> {s(n, '24-26', top, x)[0]:,.0f}" for x in (0., 1., 2.))
              + f" | {s(n, '24-26', BASE, 1.)[3]:,.0f} -> {s(n, '24-26', top, 1.)[3]:,.0f}")
    for q in ("16-23", "24-26"):
        for x in (0., 1., 2.):
            a, b = (sum(s(n, q, fk, x)[0] for n in ACC) for fk in (BASE, top))
            print(f"  TOTAL {q} +{x:.0f}: {a:,.0f} -> {b:,.0f} ({b / a - 1:+.1%})")


def reset_engine():
    old = '            ev.append((ex[i], -F["fee"]))\n            buys += 1\n            new_account()\n            continue\n'
    new = ("            _k = 'fund' if funded else 'p' + str(st['phase'])\n"
           "            if _k in F.get('reset', {}) and not st.get('rst'):\n"
           "                _ph = st['phase']\n                ev.append((ex[i], -F['reset'][_k]))\n                buys += 1\n                new_account()\n"
           "                st['phase'] = _ph\n                st['rst'] = True\n                continue\n"
           + old.replace("            continue\n", "            st['rst'] = False\n            continue\n"))
    b0 = L.L.build_sim if hasattr(L, "L") else C.L.build_sim

    cyc = '            st["rev"] = st["rev"] + np.timedelta64(int(fu["mode"][1]), "D")\n'

    def bs(s=None):
        assert s is None or s.count(cyc) == 1
        if s is not None:                                      # Addendum 2: profitable days do not carry over to the next cycle
            s = s.replace(cyc, "            if fu.get('min_pd'):\n                st['fpd'] = 0\n" + cyc)
        if s is not None and s.count(old) == 1:
            s = s.replace(old, new)
        return b0(s)
    keep = C.L.build_sim
    C.L.build_sim = bs
    try:                                                       # B.engine also builds "life" from the unpatched text; both stay valid
        L.B.engine()
    finally:
        C.L.build_sim = keep


FLEX = {"none": {}, "challenge": {"p0": 585.}, "funded": {"fund": 1670.}, "both": {"p0": 585., "fund": 1670.}}
PRIME = {"none": {}, "challenge": {"p0": 568., "p1": 812.}, "funded": {"fund": 1624.}, "both": {"p0": 568., "p1": 812., "fund": 1624.}}


def programs():
    ev, fu = X.ev, X.fu
    o = {}
    for k, v in FLEX.items():
        R, lev = V.flex(835., 8)
        o[f"Blueberry Flex 100K, reset {k}"] = ({**R, "reset": v}, lev, [(.0075, .0075)], True)
    for lev in (8, 4):
        for k, v in PRIME.items():
            f = {**fu(.04, .10, ("every", 14), split=.8), "min_pd": 3}
            o[f"Blueberry Prime 100K s{lev}, reset {k}"] = (dict(size=1e5, fee=812., evals=[ev(.08, .04, .10), ev(.06, .04, .10)], funded=f, reset=v), lev, V.WR, True)
    for k, v in {"none": {}, "funded": {"fund": 2924.}}.items():
        f = {**fu(.04, .10, ("every", 14), split=.8), "min_pd": 3}
        o[f"Blueberry Prime 200K s8, reset {k}"] = (dict(size=2e5, fee=1462., evals=[ev(.08, .04, .10), ev(.06, .04, .10)], funded=f, reset=v), 8, V.WR, True)
    for lev in (8, 20):
        e = {**ev(.10, .03, .10, trail=True, lock=1e9, basis="balance"), "cons": .5, "day_cap": .05}
        o[f"FTMO 1-Step 100K s{lev}"] = (dict(size=1e5, fee=549., evals=[e], funded={**fu(.03, .10, ("every", 14), split=.9, trail=True, lock=1e9, basis="balance", cons=.5), "after": "reset"}),
                                        lev, V.WR + [(.0075, .0075)], False)
        for b in (0., .05, .10):
            o[f"FTMO Instant 100K s{lev} buffer {b:.0%}"] = (dict(size=1e5, fee=3352., evals=[], funded=fu(.03, .10, ("every", 14), split=.9, trail=True, lock=1e9, basis="balance", cons=.3, buffer=b)),
                                                          lev, [(.01, r) for r in (.005, .0075, .01, .0125)], False)
    if MODE == "EC":                                           # Addendum 4 D: Eightcap Two Phase
        def ec(lev):
            e = [{**ev(t, .05, .10, min_days=3), "day_cap": t / 2} for t in (.09, .05)]
            f = {**fu(.05, .10, ("every", 14), split=.8, min_days=5, cons=.5, caps=[1e4] * 600), "after": "reset"}
            return dict(size=1e5, fee=599., evals=e, funded=f), lev, V.WR + [(.01, .0075), (.01, .005)], False
        return {"Eightcap 2P 100K, no commission": ec(12), "Eightcap 2P 100K, $10/pt lot +0.5pt": ec(12), "Eightcap 2P 100K, $1/pt lot +5pt": ec(4.5)}
    if MODE == "D":                                            # Addendum 3: Prime trading every day (only opening near news is banned)
        o = {n + ", every day": (*v[:3], False) for n, v in o.items() if "Prime" in n and "s8" in n and ("none" in n or "funded" in n)}
    return o


def second(j):
    """Blueberry Prime 100K, funded reset, written from the help pages without the shared engine. -> $/yr after the same currency cost."""
    import scripts.cfddeep_firm_20261217 as FM
    q, er, rf, x, nh = j
    d, S0 = G["real"], 1e5
    a = {k: d[k].to_numpy() for k in ("S", "px", "pts", "mae", "mfe")}
    ent = d.ent.to_numpy()
    out = []
    for i, sh in G["paths"][q][:nh]:
        ph = bal = cash = 0.0
        cash, used, start, wins = -812.0, False, None, 0       # phase 0 = 8%, 1 = 6%, 2 = funded
        for t, sft in zip(i, sh):
            if MODE != "D" and G["skip"][t]:
                continue
            now = ent[t] + np.timedelta64(int(sft), "D")
            if ph == 2:
                if start is None:
                    start = now
                while now >= start + np.timedelta64(14, "D"):
                    if wins >= 3 and bal > 0:
                        cash, bal = cash + .8 * bal, 0.0
                    wins, start = 0, start + np.timedelta64(14, "D")
            n = min((rf if ph == 2 else er) * S0 / a["S"][t], 8 * S0 / a["px"][t])
            c = n * (7.5e-5 * a["px"][t] + x)
            if n * a["mae"][t] >= .04 * S0 or bal - n * a["mae"][t] <= -.10 * S0:
                if ph == 2 and not used:
                    cash, used = cash - 1624.0, True
                else:
                    cash, used, ph = cash - 812.0, False, 0
                bal, start, wins = 0.0, None, 0
                continue
            pnl = 0.0 if G["nz"][t] and n * a["pts"][t] - c > 0 else n * a["pts"][t] - c
            if ph < 2:
                need = (.0805 if ph == 0 else .0605) * S0 - bal
                bal += need if n * a["mfe"][t] >= need + c else pnl
                if bal >= (.08 if ph == 0 else .06) * S0:
                    ph, bal = ph + 1, 0.0
            else:
                bal += pnl
                wins += pnl >= .005 * S0
        end = np.datetime64(C.HI)
        while ph == 2 and start is not None and start + np.timedelta64(14, "D") <= end:
            if wins >= 3 and bal > 0:
                cash, bal = cash + .8 * bal, 0.0
            wins, start = 0, start + np.timedelta64(14, "D")
        y = cash / ((np.datetime64(C.HI) - np.datetime64(C.LO)) / np.timedelta64(1, "D") / 365.25)
        out.append(y * (1 - FM.FX) if y > 0 else y)
    return j, float(np.mean(out))


def jobB(j):
    n, q, er, rf, x, nh = j
    R, lev, _, skip = copy.deepcopy(PR[n])
    R["tlock"] = True
    sk = G["skip"] if skip else None
    y = x + (.5 if "+0.5pt" in n else 5. if "+5pt" in n else 0.)
    te, tf = C.frame(R, lev, er, y), C.frame(R, lev, rf, y)
    return j, np.array([G["sim"](C.lay(tf, p, sk), R, C.LO, C.HI, te=C.lay(te, p, sk))[:2] for p in G["paths"][q][:nh]])


def jobE(j):
    q, rf, strike, x = j
    R = C.rules_of("fpips")
    R["tlock"] = True
    if strike:
        R["funded"] = {**R["funded"], "strike": (.01, 3, .4)}
    te, tf = C.frame(R, 20, .015, x), C.frame(R, 5, rf, x)
    return j, np.array([G["sim"](C.lay(tf, p), R, C.LO, C.HI, te=C.lay(te, p))[:2] for p in G["paths"][q]]), float(np.mean(tf["fl_usd"] >= .01 * R["size"]))


def partE():
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    print("FundingPips rules:", C.rules_of("fpips"))
    J = [(q, rf, st, x) for q in ("16-23", "24-26") for rf in (.01, .009, .008, .007) for st in (False, True) for x in (0., 1.)]
    with mp.get_context("fork").Pool(4) as p:
        r = {j: (C.stat(v), h) for j, v, h in p.imap_unordered(jobE, J)}
    print("funded risk | trades with a live loss of 1% | no strikes: 16-23 +0/+1, 24-26 +0/+1, cash | strikes: same")
    for rf in (.01, .009, .008, .007):
        print(f"  {rf:.1%} | {r[('24-26', rf, False, 0.)][1]:.1%} | " + " | ".join(
            " / ".join(f"{r[(q, rf, st, x)][0][0]:,.0f}" for q in ("16-23", "24-26") for x in (0., 1.)) + f", cash {r[('24-26', rf, st, 1.)][0][3]:,.0f}" for st in (False, True)))


def partBC():
    global PR
    PR = programs()
    L.P.clear()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    with mp.get_context("fork").Pool(4) as p:
        g = dict(p.imap_unordered(jobB, [(n, "16-23", *c, 1., 60) for n in PR for c in PR[n][2]], chunksize=2))
        ch = {n: max(PR[n][2], key=lambda c: g[(n, "16-23", *c, 1., 60)][:, 0].mean()) for n in PR}
        r = dict(p.imap_unordered(jobB, [(n, q, *ch[n], x, 200) for n in PR for q in ("16-23", "24-26") for x in (0., 1., 2.)]))
    print("program | risk | 24-26 +0/+1/+2 | lose (+1) | cash 50%/90% | 16-23 +0/+1/+2 | verdict")
    for n in PR:
        s = lambda q, x: C.stat(r[(n, q, *ch[n], x, 200)])
        a, b = [s("24-26", x) for x in (0., 1., 2.)], [s("16-23", x) for x in (0., 1., 2.)]
        L.P[n] = PR[n][:2]
        ok = a[1][0] >= 1e4 and a[1][0] >= 2 * a[1][3] and a[1][2] <= .10 and b[1][0] >= 0 and a[2][0] > 0
        print(f"  {n:42s} {ch[n][0]:.2%}/{ch[n][1]:.2%} | " + " / ".join(f"{v[0]:,.0f}" for v in a) + f" | {a[1][2]:.0%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | "
              + " / ".join(f"{v[0]:,.0f}" for v in b) + f" | {'PASS' if ok else 'fail'}")
    V.B.update({n: 0 for n in PR if PR[n][3]})                   # so that tries() skips news days on these
    with mp.get_context("fork").Pool(4) as p:
        for x in p.imap(V.tries, [(n, *ch[n]) for n in PR if ("reset funded" in n and "s4" not in n) or "Eightcap" in n]):
            print(x)
        if MODE == "EC":
            return
        n = "Blueberry Prime 100K s8, reset funded" + (", every day" if MODE == "D" else "")
        for (q, _, _, x, _), v in p.imap(second, [(q, *ch[n], x, 200) for q in ("16-23", "24-26") for x in (0., 1., 2.)]):
            e = r[(n, q, *ch[n], x, 200)][:, 0].mean()
            print(f"  second replay, Prime 100K funded reset, {q} +{x:.0f}: {v:,.0f} against {e:,.0f} ({v / e - 1:+.1%})")


if __name__ == "__main__":
    if MODE == "data":
        data()
    else:
        C.setup()
        reset_engine()
        {"A": partA, "E": partE}.get(MODE, partBC)()
