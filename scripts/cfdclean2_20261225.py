"""CFDCLEAN2 (docs/PREREG_CFDCLEAN2_20261225.md): what else a clean or messy opening allows.
uv run python -u -m scripts.cfdclean2_20261225 raw"""
import glob
import json
import sys

import numpy as np
import pandas as pd

COST = 1 / 44.
ARGS = sys.argv[1:]                                                        # the imports below change sys.argv


def days(mk):
    """per day: minute, open, high, low, close from 09:30 to 15:55, and the median range of the 20 days before"""
    from ict import data as D
    b = D.load("1m", False) if mk == "NQ" else pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"data/raw/{mk}_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts < "2024-01-01"] if not SEE else b
    t = b.ts.dt.tz_convert("America/New_York")
    mn = (t.dt.hour * 60 + t.dt.minute).to_numpy()
    k = (mn >= 570) & (mn < 955)
    X, mn, day = b[["open", "high", "low", "close"]].to_numpy(float)[k], mn[k], t.dt.date.to_numpy()[k]
    cut = np.r_[0, np.flatnonzero(day[1:] != day[:-1]) + 1, len(day)]
    out, rg = {}, []
    for a, z in zip(cut[:-1], cut[1:]):
        if z - a < 200:
            continue
        med = np.median(rg[-20:]) if len(rg) >= 20 else np.nan
        rg.append(X[a:z, 1].max() - X[a:z, 2].min())
        if mn[a] == 570 and np.isfinite(med):
            j = int(np.searchsorted(mn[a:z], 576))
            mv = X[a + j - 1, 3] - X[a, 0]
            out[day[a]] = dict(m=mn[a:z], X=X[a:z], med=med, j=j, d=np.sign(mv), eff=abs(mv) / max(np.ptp(X[a:a + j, 1:3]), 1e-9))
    return out


def trade(v, j, d, S, k=8.):
    """enter at the open of bar j; stop first inside a bar -> (result in stops after cost, bar of the exit, stopped)"""
    O, H, L, C = v["X"].T
    e = O[j]
    up, dn = (H[j:] - e, e - L[j:]) if d > 0 else (e - L[j:], H[j:] - e)
    a = np.argmax(dn >= S) if (dn >= S).any() else 10**6
    g = np.argmax(up >= k * S) if (up >= k * S).any() else 10**6
    if a <= g and a < 10**6:
        return -1 - COST * SC(v, S), j + a, True
    if g < 10**6:
        return k - COST * SC(v, S), j + g, False
    return d * (C[-1] - e) / S - COST * SC(v, S), len(O) - 1, False


SC = lambda v, S: .125 * v["med"] / S                                       # the point of cost weighs more on a smaller stop


def breakout(v, m0, m1, hi, lo):
    m, C = v["m"], v["X"][:, 3]
    k = np.flatnonzero((m >= m0) & (m < m1) & ((C > hi) | (C < lo)))
    return (int(k[0]) + 1, 1. if C[k[0]] > hi else -1.) if len(k) and k[0] + 1 < len(m) else None


def ideas(v, es):
    """the day's trade of every idea: name -> result in stops"""
    S, X, m, o = .125 * v["med"], v["X"], v["m"], {}
    if v["d"] == 0:
        return o
    r = trade(v, v["j"], v["d"], S)
    if v["eff"] >= .5:
        o["today, clean"] = r[0]
        if r[2]:
            C = X[:, 3] * v["d"]
            k = np.flatnonzero((m > m[r[1]]) & (m < 720) & (C > X[v["j"], 0] * v["d"]))
            if len(k) and k[0] + 1 < len(m):
                o["C1 enter again after a stop"] = trade(v, int(k[0]) + 1, v["d"], S)[0]
        for f in (.08, .1, .125, .15, .2):
            for t in (5, 8, 12, 99):
                o[f"C2 stop {f:<5g} target {t}"] = trade(v, v["j"], v["d"], f * v["med"], t)[0]
        return o
    o["today, messy"] = r[0]
    j = int(np.searchsorted(m, 606))
    b = breakout(v, 606, 720, X[:j, 1].max(), X[:j, 2].min())
    if b:
        o["M1 break of 09:30-10:06"] = trade(v, *b, S)[0]
    j = v["j"]
    b = breakout(v, 576, 630, X[:j, 1].max(), X[:j, 2].min())
    if b:
        o["M2 break of 09:30-09:36"] = trade(v, *b, S)[0]
    for n, at, need in (("M3 15:00 with the day", 900, 0.), ("M4 12:00 with a clean day", 720, .5)):
        j = int(np.searchsorted(m, at))
        if j < len(m):
            mv = X[j - 1, 3] - X[0, 0]
            if mv and abs(mv) / np.ptp(np.r_[X[:j, 1].max(), X[:j, 2].min()]) >= need:
                o[n] = trade(v, j, np.sign(mv), S)[0]
    if es and es["d"] and es["eff"] >= .5:
        o["M5 ES when ES is clean"] = trade(es, es["j"], es["d"], .125 * es["med"])[0]
    return o


def raw():
    nq, es = days("NQ"), days("ES")
    T = {}
    for d, v in nq.items():
        for n, x in ideas(v, es.get(d)).items():
            T.setdefault(n, []).append((d.year, x))
    T = {n: np.array(v) for n, v in T.items()}
    P = [("2016-23", 2016, 2023), ("2016-19", 2016, 2019), ("2020-23", 2020, 2023), ("2010-15", 2010, 2015)] + ([("2024-26", 2024, 2026)] if SEE else [])
    f = lambda v, a, b: v[(v[:, 0] >= a) & (v[:, 0] <= b), 1]
    ref = [f(T["C2 stop 0.125 target 8"], a, b).mean() for _, a, b in P]
    for n, v in sorted(T.items(), key=lambda x: (x[0][:2] == "C2", x[0])):
        x = [f(v, a, b) for _, a, b in P]
        t = x[0].mean() / x[0].std() * len(x[0]) ** .5
        ok = (x[0].mean() >= 1.15 * ref[0] and all(y.mean() > z for y, z in zip(x[1:4], ref[1:4]))) if n[:2] == "C2" else x[0].mean() >= .25 and t >= 2 and all(len(y) and y.mean() > 0 for y in x[1:4])
        print(f"{n:30s} trades {len(x[0]):5d} | " + " | ".join(f"{p[0]} {y.mean() if len(y) else np.nan:+.3f}" for p, y in zip(P, x)) + f" | t {t:+.1f}{' | ok' if ok else ''}")
    e = np.array([(d.year, v["eff"], trade(v, v["j"], v["d"], .125 * v["med"])[0]) for d, v in nq.items() if v["d"]])
    for q, a, b in P[:1] + P[3:]:
        k = (e[:, 0] >= a) & (e[:, 0] <= b)
        print(f"{q} by cleanness: " + ", ".join(f"{lo:.1f}-{lo + w:.1f} {e[k & (e[:, 1] >= lo) & (e[:, 1] < lo + w + (lo + w > .99)), 2].mean():+.2f} ({np.sum(k & (e[:, 1] >= lo) & (e[:, 1] < lo + w))})" for lo, w in ((0, .25), (.25, .25), (.5, .1), (.6, .1), (.7, .1), (.8, .1), (.9, .1))))


def account():
    """stage 1b: 2016-23, size by cleanness"""
    from dataclasses import replace
    from itertools import product

    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    B = replace(A.BASE, **A.VER["A"])
    G = [replace(B, mc=x) for x in (.5, .75)] + [replace(B, c2=c, xl=l, xh=h) for c, l, h in product((.7, .8), (.6, .8, 1.), (1., 1.2, 1.4)) if (l, h) != (1., 1.)]
    G += [replace(B, mc=.75, c2=.7, xl=l, xh=1.2) for l in (.6, .8)]
    SS = (801, 802)
    r = A.many([(None, a, "66", "16-23", s) for a in [B, *G] for s in SS])
    al = lambda a: np.concatenate([r[(None, a, "66", "16-23", s)] for s in SS])
    b = al(B)
    print("baseline", N.line(b))
    rows = []
    for a in G:
        w = al(a)
        g = w[:, 0].mean() / b[:, 0].mean() - 1
        bad = A.checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else []) + (["+5%"] if g < .05 else [])
        rows.append((len(bad), -g, f"{g:+6.1%} | messy in challenge x{a.mc:g} | from {a.c2:g}: x{a.xh:g}, below x{a.xl:g} | {N.line(w)} | {bad or 'ok'}"))
    print("\n".join(x[2] for x in sorted(rows)))


def funding():
    """amendment 1, part 1: FundingPips $10K settings again, 2016-23"""
    from dataclasses import replace
    from itertools import product

    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    B = replace(A.BASE, **A.VER["A"])
    G = [replace(B, pause=p, p2=q, m2=m, rf0=r, n1=n) for p, q, m, r, n in product((.02, .03, .04, .05), (.03, .05, .08, .12), (.01, .02, .03), (.011, .014), (2., 4., 8.)) if q >= m and not (r == .014 and n > 2)]
    SS = (803, 804)
    r = A.many([(None, a, "66", "16-23", s) for a in [B, *G] for s in SS])
    al = lambda a: np.concatenate([r[(None, a, "66", "16-23", s)] for s in SS])
    b = al(B)
    print("baseline", N.line(b), len(G))
    rows = []
    for a in G:
        w = al(a)
        g = w[:, 0].mean() / b[:, 0].mean() - 1
        bad = A.checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else []) + (["+5%"] if g < .05 else [])
        rows.append((len(bad), -g, f"{g:+6.1%} | pause {a.pause:.0%} then {a.p2:.0%}, later requests {a.m2:.0%}, second file {a.rf0:.1%}, third from {a.n1:g} fees | {N.line(w)} | {bad or 'ok'}"))
    print("\n".join(x[2] for x in sorted(rows)[:14]))
    print("most profit\n" + "\n".join(x[2] for x in sorted(rows, key=lambda x: x[1])[:8]))


def firms(stage):
    """amendment 1, parts 2 and 3"""
    from dataclasses import replace
    from itertools import product

    import scripts.firms_rules_20261225 as R
    N = R.N
    R.load()
    now = R.setup(True, late=False, fair=False)
    names = [n for n in now if not n.endswith(" 10K")]
    small = lambda n: n + " 10K" if n + " 10K" in now else n
    al = lambda r, n, a, e, q, SS: np.concatenate([r[(n, a, e, q, s)] for s in SS])

    def bad(o, b, need, cash=1.):
        x, y = R.key(o), R.key(b)
        return [w for w, no in (("profit", x[0] < (1 + need) * y[0]), ("days", x[1] > y[1]), ("own cash", x[2] > y[2] + .5), ("bad-case cash", x[3] > cash * y[3] + .5),
                                ("year 1", x[4] < y[4] - .01 * abs(y[4])), ("red", x[5] > y[5] + .01)) if no]

    if stage == 1:
        S1, arms = (821, 822), {}
        for n in names:
            F, b = R.FIRMS[n], now[small(n)]
            top = min(F.daily, F.strike[0] if F.strike else 1) / 1.2
            if b.cf:
                G = [replace(b, rf=x, pause=z, rf0=f) for x, z, f in product(sorted({b.rf, 1.75, 2., 2.5}), sorted({b.pause, .03, .05, .08}), sorted({.75 * b.rf0, b.rf0, 1.25 * b.rf0}))]
                arms[n] = [a for a in G if a != b and F.risk[1] * a.rf * max(1, a.rf0) < top + 1e-9]
            else:
                arms[n] = [replace(b, cf2=.5, rf2=x) for x in (1., 1.25, 1.5, 2.) if F.risk[1] * x < top + 1e-9]
        r = R.many([(small(n), a, "66", "16-23", s) for n in names for a in (now[small(n)], *arms[n]) for s in S1])
        for n in names:
            b = al(r, small(n), now[small(n)], "66", "16-23", S1)
            print(f"{small(n)}\n   today    {R.show(R.key(b))}")
            rows = []
            for a in arms[n]:
                o = al(r, small(n), a, "66", "16-23", S1)
                f = bad(o, b, .05)
                rows.append((len(f), -R.key(o)[0], f"   size x{a.rf * a.rf2:<5g} first x{a.rf0:<5g} pause {a.pause:.0%} | {R.show(R.key(o))} | {R.key(o)[0] / R.key(b)[0] - 1:+.0%} | {f or 'ok'}", a))
            rows.sort(key=lambda x: x[:2])
            print("\n".join(x[2] for x in rows[:4]))
            if rows and not rows[0][0]:
                a = rows[0][3]
                print("   PICK", n, "|", json.dumps({k: getattr(a, k) for k in ("rf", "rf0", "pause", "cf2", "rf2")}), flush=True)
        return
    pick = {x.split("|")[0].split("PICK")[1].strip(): json.loads(x.split("|")[1]) for x in open("docs/jx_runs/cfdclean2_firms1_20261225.txt") if " PICK " in x}
    pick.pop("WSFunded Ultra")                                              # amendment 2: the firms' own limits per trade
    pick["Blueberry Flex"]["rf2"] = 1.
    for n in ("Blueberry Prime", "FXIFY Pay Later 200K", "FundingPips Flex"):
        pick[n]["rf2"] = 1.5
    pick["FTMO Swing"].pop("pause")                                         # 3% is its $10K file only; there it is in use already
    if ARGS[0] == "clockfirms":                                             # amendment 3: the filter with a start trade against no filter
        pick = {n: {} for n in (*R.CLEAN, "Audacity Ability One", "Finotive 1-Phase Pro")}
        for n, x in (("Audacity Ability One", 1.25), ("Finotive 1-Phase Pro", 1.)):
            pick[n] = dict(cf=.5, rf=x)
    if ARGS[0] == "late2":                                                  # amendment 4
        pick = {"Audacity Ability One": dict(cf=0., rf=1., cf2=.5, rf2=1.25), "Finotive 1-Phase Pro": dict(cf=0., rf=1., cf2=.5, rf2=1.)}
    if len(ARGS) > 1:
        pick = {n: v for n, v in pick.items() if n in ARGS[1].split(",")}
    new = lambda m, v: replace(now[m], st=1, **v)
    old = {m: replace(a, cf=0., rf=1., st=0) if ARGS[0] in ("clockfirms", "late2") else replace(a, st=1) for m, a in now.items()}
    S2, E = range(871, 877) if ARGS[0] == "late2" else range(831, 837), ("66", "full", "bad")
    for n, v in pick.items():
        ms = sorted({n, small(n)})
        r = R.many([(m, replace(a, end=z), e, q, s) for m in ms for a in (old[m], new(m, v)) for z in (0, 1) for e in E for q in N.POOLS for s in S2])
        for m in ms:
            fail = []
            for z, t in enumerate(("slow", "quick")):
                for e in E:
                    for q in N.POOLS:
                        b, o = (al(r, m, replace(x, end=z), e, q, S2) for x in (old[m], new(m, v)))
                        g = o[:, 0].mean() / b[:, 0].mean() - 1
                        if e == "66":
                            print(f"  {t:5s} {q} today {R.show(R.key(b))}\n{'':>12s} new   {R.show(R.key(o))} | {g:+.0%}")
                            fail += [f"{t} {q} {x}" for x in bad(o, b, 0. if z else .05, 1.02)]
                        elif g < -.01:
                            fail.append(f"{t} {q} {e} profit")
            print(f"RESULT {m} {v}:", "PASS" if not fail else "FAIL: " + "; ".join(fail), flush=True)


def clock(quick):
    """amendment 3, FundingPips $10K: against the plan before the clean rule"""
    from dataclasses import replace

    import scripts.cfdagree_20261225 as A
    N = A.N
    A.rules()
    SS = range(711, 723)
    B = replace(A.BASE, **(N.QUICK if quick else {}))
    C = replace(B, **A.VER["A"])
    V = {"as published (clock without a trade)": C, "clock waits for a clean morning": replace(C, st=-1), "smallest trade on the first morning": replace(C, st=1)}
    r = A.many([(None, a, e, q, s) for a in (B, *V.values()) for e in ("66", "full", "bad") for q in N.POOLS for s in SS])
    al = lambda a, e, q: np.concatenate([r[(None, a, e, q, s)] for s in SS])
    for n, a in V.items():
        fail = []
        for e in ("66", "full", "bad"):
            for q in N.POOLS:
                b, w = al(B, e, q), al(a, e, q)
                g = w[:, 0].mean() / b[:, 0].mean() - 1
                bad = A.checks(w, b, None, None) + (["days"] if N.med(w[:, 2]) > N.med(b[:, 2]) else [])
                fail += [f"{e} {q} {x}" for x in (bad + (["+5%"] if g < (0. if quick else .05) else []) if e == "66" else ["profit"] if g < -.01 else [])]
                if e == "66":
                    print(f"{'quick' if quick else 'slow'} {q} | before {N.line(b)}\n{'new':>13s}    {N.line(w)} | {g:+.1%}")
        print(f"RESULT {'quick' if quick else 'slow'} {n}:", "PASS" if not fail else "FAIL: " + "; ".join(fail))


def placebo():
    """the clean label shuffled over the days, for the accounts that use it only after the first payout ($10K, FundingPips $100K)"""
    from dataclasses import replace

    import scripts.firms_rules_20261225 as R
    p = R.load()
    now = R.setup(True, late=False, fair=False)
    SS, real = (841, 842), np.array(p["eff"])
    y = np.array([str(x) >= "2024" for x in p["real"].day])
    A = {n: replace(now[n], cf=0., rf=1., cf2=.5, rf2=x, rf0=f, st=1) for n, x, f in (("Finotive 1-Phase 10K", 1.5, 1.), ("Blueberry Prime 10K", 1.5, 1.), ("FXIFY Pay Later 200K 10K", 1.5, 1.), ("CMC Direct 10K", 1.25, .75), ("FundingPips Flex", 1.5, 1.))}
    out = {}
    for k in range(21):
        e = real.copy()
        if k:
            g = np.random.default_rng(1000 + k)
            for m in (y, ~y):
                e[m] = g.permutation(e[m])
        p["eff"] = e.tolist()
        r = R.many([(n, a, "66", q, s) for n, a in A.items() for q in R.N.POOLS for s in SS])
        for n, a in A.items():
            for q in R.N.POOLS:
                out[k, n, q] = np.mean([r[(n, a, "66", q, s)][:, 0].mean() for s in SS])
    for n in A:
        for q in R.N.POOLS:
            v = [out[k, n, q] for k in range(1, 21)]
            print(f"{n:26s} {q}: real {out[0, n, q]:8,.0f}, shuffled average {np.mean(v):8,.0f}, best {max(v):8,.0f}; beaten {sum(x < out[0, n, q] for x in v)} of 20")


if __name__ == "__main__":
    SEE = "see" in ARGS
    {"raw": raw, "account": account, "funding": funding, "placebo": placebo, "clock": lambda: clock("quick" in ARGS), "firms1": lambda: firms(1), "firms2": lambda: firms(2), "clockfirms": lambda: firms(2), "late2": lambda: firms(2)}[ARGS[0]]()
