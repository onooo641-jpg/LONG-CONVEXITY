"""GROWNEXT (docs/PREREG_GROWNEXT_20261230.md): one account; after one year it grows from its payouts, at which firm and when?
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.grownext_20261230 check | s1 | s2 ARM | rest ARM"""
import datetime as dt
import multiprocessing as mp
import sys
from dataclasses import replace

ARGS = sys.argv[1:]
sys.argv = ["x"]

import numpy as np

import scripts.cfdstep3_20261227 as G3
import scripts.sparedays_20261229 as X

E, N, R, T, C = X.E, X.N, X.R, X.E.T, X.E.T.C
FP, CMC, FT, BF = E.FP, E.CMC, E.FT, E.BF
AUD, AI, FI, BP, WS, BR = "Audacity 2-Step 10K", "AIFO 2-Step 10K", "Finotive 1-Phase 10K", "Blueberry Prime 10K", "WSFunded Ultra 10K", "BrightFunded 10K"
DAY, WEEKS, ENDS = 1440, 158, (365, 731, 1096)
PRICES = {"CMC Classic": (199, 299, 499), "Audacity 2-Step": (195, 329, 549), "AIFO at $5 a lot": (169, 259, 449), "Finotive": (250, 450, 650), "Blueberry Prime": (206, 406, 812),
          "WSFunded": (189, 299, 529), "BrightFunded": (187 * 1.1, 277 * 1.1, 477 * 1.1), "FTMO Standard": (250 * 1.1, 345 * 1.1, 540 * 1.1)}
OWN = {CMC: "CMC Classic", AUD: "Audacity 2-Step", AI: "AIFO at $5 a lot", FI: "Finotive", BP: "Blueberry Prime", BF: "Blueberry Prime", WS: "WSFunded", BR: "BrightFunded", FT: "FTMO Standard"}

# the general simulator with two additions: payouts may already have been made (ever0), and it stops when quit() says that the account is left
s = E.sub(X.s, "def run_w(", "def run_q(")
s = E.sub(s, "cushion=0., mid=None):", "cushion=0., mid=None, ever0=False, quit=None):")
s = E.sub(s, "struck, due, start, ever = False, None, -1, False", "gone, struck, due, start, ever = [], False, None, -1, ever0")
s = E.sub(s, "        pt.append(t)\n", "        pt.append(t)\n        if quit and not gone and quit(t, ev, False):\n            gone.append((t, False))\n")
s = E.sub(s, "        if F.brk and ever:\n", "        if gone:\n            break\n        if F.brk and ever:\n")
s = E.sub(s, "        if lost:\n            if F.reset and", "        if lost and quit and quit(t1, ev, True):\n            gone.append((t1, True))\n            break\n        if lost:\n            if F.reset and")
s = E.sub(s, "    return ev, reqs, lo", "    return ev, gone[0] if gone else None, lo")
exec(s, R.__dict__)


class Leave(C.World):
    """plan C, stopped when quit() says that the account is left"""
    quit, gone = None, None

    def failed(self, t, fee):
        if self.gone is None and self.quit(t, self.ev, True):
            self.gone = (t, True)
        else:
            super().failed(t, fee)

    def run(self):
        ent, lo, hi = N._P["ent"], *(int(np.datetime64(N._P[k], "m").astype("int64")) for k in ("LO", "HI"))
        self.acc, self.bought = {0: self.mk(False)}, {0: 0}
        next(self.acc[0])
        for i, sh in self.path:
            t0 = ent[i] + sh * DAY
            if self.gone or t0 >= hi:
                break
            if t0 < lo:
                continue
            self.t, k = t0, len(self.req)
            self.acc[0].send((i, sh, True))
            if len(self.req) > k and self.gone is None and self.quit(self.req[-1], self.ev, False):
                self.gone = (self.req[-1], False)
        self.ev.sort(key=lambda x: x[0])
        return self.ev, self.gone, lo


def first(n, p, e, z, quit):
    """today's plan until quit() -> events, when and why it was left, start"""
    if n == FP:
        b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5)
        w = Leave(p, None, replace(b, **N.QUICK) if z else b, e, None)
        w.first, w.rule, w.ea, w.quit = True, None, None, quit
        return w.run()
    F, a, kw, plan, mid = W[n]
    l, c = E.PASS.get(n, (None, 0.))
    k = dict(size=12770., lk=.03) if n == FT else {}                        # FTMO: the pound account that closes at +3% until the first payout
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    f = lambda v: X.firm(v, wk=0, brk=False, lo=.002, **{"size": v.size, "lk": 0., **k})
    t = lambda v: v and (f(v[0]), q(v[1]), v[2])
    return R.run_q(p, f(F), q(a), e, G=plan, later=t(L[n][l]) if l else None, cushion=c, mid=t(mid), quit=quit, **kw)


def specs():
    """firm -> [$10K, 25K, 50K, 100K] with the settings of its later accounts"""
    now = {"CMC Classic": W[CMC][4], "FTMO Standard": L[FT][E.PASS[FT][0]], **{OWN[n]: (W[n][0], W[n][1]) for n in (AUD, AI, FI, BP, WS, BR)}}
    out = {}
    for m, v in now.items():
        F, a = v[0], replace(v[1], g2=(), rs="", **({"com": 5.} if m.startswith("AIFO") else {}))
        out[m] = [(X.firm(F, size=z, fee=float(p), up=(), reset=0., back=0., wk=0, brk=False, lk=0.), a) for z, p in zip((1e4, 2.5e4, 5e4, 1e5), (F.fee, *PRICES[m]))]
    f, a = G3.T.B[C.FP][2]                                                    # amendment 1: FundingPips' bigger accounts, today's settings under the lot tiers
    a = replace(a, er=1., rf0=1., rf=1., rf2=1.)
    out["FundingPips"] = [(X.firm(f, size=z, fee=float(p), risk=(.024, .024), lev=(40 / 3, v), wk=0, brk=False, lk=0.), a) for z, p, v in zip((1e4, 2.5e4, 5e4, 1e5), (111, 255, 353, 666), (15., 10., 6.9, 5.1))]
    return out


def plan(n, p, e="66", z=False, m=None, soon=False, cut=1., luck=None, info=None, M=8, day=365):
    """today's plan at n; from day 365 on the account is replaced by the largest one at m that payouts allow (soon = also right after a payout)"""
    ent = N._P["ent"]
    lo = int(np.datetime64(N._P["LO"], "m").astype("int64"))
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    S = SPEC.get(m)
    have = lambda ev, t: sum(v * (1.025 if v < 0 else 1.) for w, v in ev if w <= t)     # fees with the card fee (amendment 1)
    best = lambda x: max((k for k in (1, 2, 3) if x - S[k][0].fee >= M * S[k][0].fee), default=None)
    ev, gone, _ = first(n, p, e, z, lambda t, v, fail: bool(m) and (t - lo) // DAY >= day and (fail or soon) and best(have(v, t)) is not None)
    ev = list(ev)
    while gone:
        t, x = gone[0], have(ev, gone[0])
        k = best(x)
        if k is None:
            if x < S[0][0].fee * 1.025:
                break
            k = 0
        F, a = S[k]
        if cut != 1.:
            F = replace(F, split=F.split * cut, hi=(F.hi[0], F.hi[1] * cut) if F.hi else ())
        if luck:
            a = replace(a, cut=luck)
        quit = lambda t2, v, fail: fail or soon and (best(have(ev, t2) + have(v, t2)) or 0) > k
        if info is not None:
            info.append((round((t - lo) / DAY), "failed" if gone[1] else "payout", round(x), F.size, F.fee))
        w, gone, _ = R.run_q([(i, sh) for i, sh in p if ent[i] + sh * DAY > t], F, q(a), e, ever0=True, quit=quit)
        j = next(j for j, y in enumerate(w) if y[0] == lo and y[1] == -F.fee)
        w[j] = (t, -F.fee)
        ev += w
        ev.sort(key=lambda y: y[0])
    return ev, [], lo


def grow(p, z=False, e="66", M=8):
    """the agreed growth at FundingPips (scripts/project_20261229.py)"""
    b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5)
    f = lambda v: (v[0], C.ends(*v, 1)) if z else v
    w = G3.Late(p, [(BIG0[0], replace(b, **N.QUICK) if z else b), *map(f, G3.T.B[C.FP])], e, M)
    w.after, w.first, w.rule, w.ea = 365, True, None, None
    return w.run()


def paths(q, sd, n=250):
    return T.paths_y(q, sd, n, WEEKS)


def totals(e, budget):
    v, d, g = T.money(([(t, x * (1.025 if x < 0 else 1.)) for t, x in e[0]], *e[1:]), budget)
    return (*(v[d < y].sum() for y in ENDS), d[g[0]] if len(g) else np.nan)


def job(j):
    """(account, arm, period, quick, seed, edge, stress) -> totals after one, two and three years"""
    n, arm, q, z, sd, e, st = j
    arm, _, t = arm.partition("@")                                          # GROWSOON: "Audacity 2-Step F@0x8" = from day 0, 8 x the price left
    day, M = map(int, t.split("x")) if t else (365, 8)
    m, soon = (None, False) if arm in ("10K", "own") else (arm[:-2], arm[-1] == "S")
    kw = {"x0.7": dict(cut=.7), "1 in 4": dict(luck=(.25, .1))}.get(st, {})
    b = 154.5 if n == FP else 2.05 * (84. if "FXIFY" in n else W[n][0].fee) + .5
    return j, np.array([totals(grow(p, z, e) if arm == "own" else plan(n, p, e, z, m, soon, M=M, day=day, **kw), b) for p in paths(q, sd, 200 if sd < 2300 else 250)], float)


def pool(f, J):
    with mp.get_context("fork").Pool(4) as P:
        return dict(P.imap_unordered(f, J, chunksize=1))


def show(x):
    b = np.percentile(x[:, 2], (10, 25, 75, 90))
    return (f"after 1 / 2 / 3 years: average {x[:, 0].mean():7,.0f} {x[:, 1].mean():7,.0f} {x[:, 2].mean():7,.0f} | middle {np.median(x[:, 0]):7,.0f} {np.median(x[:, 1]):7,.0f} {np.median(x[:, 2]):7,.0f}"
            f" | 3 years, bad 10% {b[0]:7,.0f}, weak {b[1]:7,.0f}, good {b[2]:7,.0f}, very good {b[3]:7,.0f} | below zero {np.mean(x[:, 2] < 0):.1%}")


def worse(o, x):
    """limits against the baseline o"""
    bad = [f"average {y}" for k, y in ((1, "2 years"), (2, "3 years")) if x[:, k].mean() < o[:, k].mean()]
    bad += [f"middle {y}" for k, y in ((1, "2 years"), (2, "3 years")) if np.median(x[:, k]) < np.median(o[:, k])]
    return bad + (["below zero"] if np.mean(x[:, 2] < 0) > np.mean(o[:, 2] < 0) + 1e-9 else [])


def chk(n):
    f = lambda a, b: len(a[0]) == len(b[0]) and all(x[0] == y[0] and abs(x[1] - y[1]) < 1e-6 for x, y in zip(sorted(a[0], key=lambda v: (v[0], v[1])), sorted(b[0], key=lambda v: (v[0], v[1]))))
    ps = [p for q in N.POOLS for p in paths(q, 2640, 20)]
    k = dict(size=1.277, lk=.03) if n == FT else {}
    off = sum(not f(X.run(n, p, **k), plan(n, p)) for p in ps)
    early = 0
    for p in ps:
        a, b = X.run(n, p, **k), plan(n, p, m="Audacity 2-Step", soon=True)
        c = lambda e: [(t, v) for t, v in e[0] if t < e[2] + 365 * DAY]
        early += c(a) != c(b) and sorted(c(a)) != sorted(c(b))
    return n, f"{n:26s} never leaving: {off} of {len(ps)} histories differ | growing: {early} differ before day 365"


def check():
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(chk, list(W), chunksize=1))
    print("\n".join(r[n] for n in W))
    # the hand-over against the simulator's own change of firm: AIFO, then always Audacity's $10K once a payout was asked for
    F, a, kw, _, _ = W[AI]
    A, b = SPEC["Audacity 2-Step"][0]
    bad = 0
    for p in [p for q in N.POOLS for p in paths(q, 2640, 60)]:
        old = R.run_w(p, X.firm(F, wk=0, brk=False, lk=0.), a, "66", later=(A, b, None), cushion=-1e9, **kw)
        ev0, st = [], []

        def quit(t, v, fail):
            if not fail:
                st.append(1)
            return fail and bool(st)
        ev, gone, lo = R.run_q(p, X.firm(F, wk=0, brk=False, lk=0.), a, "66", quit=quit, **kw)
        ev = list(ev)
        while gone:
            t = gone[0]
            w, gone, _ = R.run_q([(i, sh) for i, sh in p if N._P["ent"][i] + sh * DAY > t], A, b, "66", ever0=True, quit=lambda t, v, fail: fail)
            w[next(j for j, y in enumerate(w) if y[0] == lo and y[1] == -A.fee)] = (t, -A.fee)
            ev += w
        x, y = sorted((t, round(float(v), 6)) for t, v in ev), sorted((t, round(float(v), 6)) for t, v in old[0])
        bad += x != y
    print(f"hand-over AIFO then Audacity against the simulator's own change of firm: {bad} of 120 histories differ")
    for q in N.POOLS:
        a = np.array([totals(grow(p, M=None), 154.5) for p in paths(q, 2640, 60)])
        b = np.array([totals(plan(FP, p), 154.5) for p in paths(q, 2640, 60)])
        print(f"{q}: baseline with growth off against plan C, largest difference ${np.nanmax(np.abs(a - b)):.2f}")
    p = paths("16-23", 2640, 3)[1]
    for soon in (False, True):
        info = []
        e = plan(FP, p, m="Audacity 2-Step", soon=soon, info=info)
        print(f"example ({'S' if soon else 'F'}): " + "; ".join(f"day {d} {w}, ${x:,} ahead -> ${z:,.0f} for ${f:.0f}" for d, w, x, z, f in info))
    print("   money per half year:", [round(sum(v for t, v in e[0] if h * 182 <= (t - e[2]) // DAY < (h + 1) * 182)) for h in range(6)])


if __name__ == "__main__":
    W, L = E.setup()
    E.W, E.L = W, L
    X.W, X.L = W, L
    G3.T.V = G3.C.arms()
    G3.T.B = G3.T.big()
    SPEC = specs()
    BIG0 = G3.T.V[C.FP]
    C.World.first = True
    p0 = N.load()
    p0["HI"] = (dt.date.fromisoformat(str(p0["LO"])[:10]) + dt.timedelta(1100)).isoformat()
    R.XFER = N.XFER = (10., .02)
    if ARGS[0] == "check":
        check()
    if ARGS[0] == "s1":
        A = ["own", "10K"] + [f"{m} {t}" for m in ("FundingPips", *PRICES) for t in "FS"]
        r = pool(job, [(FP, a, "16-23", False, y, "66", "") for a in A for y in range(2641, 2645)])
        x = {a: np.concatenate([r[FP, a, "16-23", False, y, "66", ""] for y in range(2641, 2645)]) for a in A}
        best = None
        for a in A:
            bad = worse(x["own"], x[a]) + [f"{w} ($10K only)" for w in worse(x["10K"], x[a])] if a not in ("own", "10K") else []
            g = x[a][:, 2].mean() / x["own"][:, 2].mean() - 1
            print(f"{ {'own': 'FundingPips growth (agreed)', '10K': '$10K only'}.get(a, a):28s} {show(x[a])}" + (f" | {g:+.0%} {', '.join(bad) or 'not worse'}" if a not in ("own", "10K") else ""), flush=True)
            if a not in ("own", "10K") and not bad and g >= .2 and (best is None or g > best[0]):
                best = g, a
        print("PICK|" + (best[1] if best else "none"))

    def verdict(n, base, arm, sd, r):
        """stage 2 of one arm at one account; base = what it is compared with (always also $10K only)"""
        al = lambda a, q, z, e="66", st="": np.concatenate([r[n, a, q, z, y, e, st] for y in sd])
        bad, G = [], []
        for q in N.POOLS:
            for z in (False, True):
                x = al(arm, q, z)
                for b in dict.fromkeys((base, "10K")):
                    o = al(b, q, z)
                    w = worse(o, x)
                    bad += [f"{q} {'quick' if z else 'slow'} {k} ({'$10K only' if b == '10K' else 'agreed growth'})" for k in w]
                    print(f"   {q} {'quick' if z else 'slow '} {'$10K only' if b == '10K' else 'agreed growth':14s} {show(o)}")
                g = x[:, 2].mean() / al(base, q, z)[:, 2].mean() - 1
                G.append(g)
                print(f"   {'':11s} {arm:14s} {show(x)} | {g:+.0%}")
            for e in ("full", "bad"):
                u, v = al(base, q, False, e)[:, 2].mean(), al(arm, q, False, e)[:, 2].mean()
                bad += [f"{q} {e} edge"] if v < u else []
                print(f"   {q} {e} edge, slow, average after 3 years: {u:,.0f} -> {v:,.0f} ({v / u - 1:+.0%})")
            for st in ("x0.7", "1 in 4"):
                if (n, arm, q, False, sd[0], "66", st) in r:
                    u, v = al(base, q, False), al(arm, q, False, "66", st)
                    bad += [f"{q} stress {st}"] if v[:, 2].mean() < u[:, 2].mean() else []
                    print(f"   {q} stress {st}: average after 2 / 3 years {v[:, 1].mean():,.0f} / {v[:, 2].mean():,.0f}, middle {np.median(v[:, 1]):,.0f} / {np.median(v[:, 2]):,.0f} (without growth abroad {u[:, 1].mean():,.0f} / {u[:, 2].mean():,.0f})")
        bad += ["gain under 20%"] if min(G) < .2 else []
        print(f"RESULT|{n}|{arm}|{'FAIL' if bad else 'PASS'}|{', '.join(f'{g:+.0%}' for g in G)}|{'; '.join(dict.fromkeys(bad))}", flush=True)

    def cells(n, base, arm, sd, stress):
        J = [(n, a, q, z, y, "66", "") for a in dict.fromkeys((base, "10K", arm)) for q in N.POOLS for z in (False, True) for y in sd]
        J += [(n, a, q, False, y, e, "") for a in (base, arm) for q in N.POOLS for y in sd for e in ("full", "bad")]
        return J + [(n, arm, q, False, y, "66", st) for q in N.POOLS for y in sd for st in stress]

    SD = range(2661, 2665)
    if ARGS[0] == "s2":
        arms = " ".join(ARGS[1:]).split(", ")
        r = pool(job, list(dict.fromkeys(c for a in arms for c in cells(FP, "own", a, SD, ("x0.7", "1 in 4")))))
        for a in arms:
            print(f"\n## {FP}: {a}")
            verdict(FP, "own", a, SD, r)
    if ARGS[0] == "rest":
        arm = " ".join(ARGS[1:])
        P_ = [(n, a) for n in W if n != FP for a in dict.fromkeys(([OWN[n] + arm[-2:]] if n in OWN else []) + [arm])]
        r = pool(job, list(dict.fromkeys(c for n, a in P_ for c in cells(n, "10K", a, SD, ("x0.7",)))))
        for n, a in P_:
            print(f"\n## {n}: {a}")
            verdict(n, "10K", a, SD, r)
    if ARGS[0] in ("table", "half"):                                        # description only: the owner's projection (draws of project_20261229) | Audacity with half the trade size
        SPEC["Audacity half size"] = [(F, replace(a, tab=((.012,) * 8,) * 2, rf=1.2)) for F, a in SPEC["Audacity 2-Step"]]
        A, sd = (("10K", "own", "Audacity 2-Step F", "CMC Classic S"), range(2241, 2241 + int(ARGS[1] if len(ARGS) > 1 else 4))) if ARGS[0] == "table" else (("own", "Audacity 2-Step F", "Audacity half size F"), SD)
        r = pool(job, [(FP, a, q, False, y, "66", "") for a in A for q in N.POOLS for y in sd])
        for q in N.POOLS:
            for a in A:
                x = np.concatenate([r[FP, a, q, False, y, "66", ""] for y in sd])
                print(f"{q} {'FundingPips growth' if a == 'own' else a:22s} {show(x)} | 3 years, with a payout: average {x[np.isfinite(x[:, 3]), 2].mean():,.0f}")
    if ARGS[0].startswith("soon"):                                          # docs/PREREG_GROWSOON_20261230.md
        AF = "Audacity 2-Step F"

        def lower(o, x, base=True):
            bad = [f"average {k + 1}y" for k in range(3) if x[:, k].mean() < o[:, k].mean()]
            if base:
                bad += [f"middle {k + 1}y" for k in range(3) if np.median(x[:, k]) < np.median(o[:, k])]
                bad += [f"below zero {k + 1}y" for k in (0, 2) if np.mean(x[:, k] < 0) > np.mean(o[:, k] < 0) + 1e-9]
            return bad
        if ARGS[0] == "soon1":
            sd, A = range(2691, 2695), ["10K", AF] + [f"{AF}@{d}x{m}" for d in (0, 120, 240) for m in (8, 16)]
            r = pool(job, [(FP, a, "16-23", False, y, "66", "") for a in A for y in sd])
            x, best = {a: np.concatenate([r[FP, a, "16-23", False, y, "66", ""] for y in sd]) for a in A}, None
            for a in A:
                bad, g = lower(x[AF], x[a]), x[a][:, 1].mean() / x[AF][:, 1].mean() - 1
                print(f"{a:26s} {show(x[a])}" + (f" | after 2 years {g:+.0%} {', '.join(bad) or 'not worse'}" if "@" in a else ""))
                if "@" in a and not bad and g >= .05 and (best is None or g > best[0]):
                    best = g, a
            print("PICK|" + (best[1] if best else "none"))
        else:
            sd, arm = range(2701, 2705), " ".join(ARGS[1:])
            names = [FP] if ARGS[0] == "soon2" else [n for n in W if n in (AUD, AI, CMC, BP, BR)]
            r = pool(job, [(n, a, q, z, y, e, st) for n in names for a in ("10K", AF, arm) for q in N.POOLS for y in sd
                           for z, e, st in [(False, "66", ""), (True, "66", ""), (False, "full", ""), (False, "bad", "")] + ([(False, "66", "x0.7")] if a == arm else [])])
            for n in names:
                al = lambda a, q, z, e="66", st="": np.concatenate([r[n, a, q, z, y, e, st] for y in sd])
                bad, G = [], []
                print(f"\n## {n}: {arm}")
                for q in N.POOLS:
                    for z in (False, True):
                        o, x = al(AF, q, z), al(arm, q, z)
                        w = lower(o, x) + [f"{k} ($10K only)" for k in lower(al("10K", q, z), x)] + (["gain after 2 years under 5%"] if x[:, 1].mean() < 1.05 * o[:, 1].mean() else [])
                        bad += [f"{q} {'quick' if z else 'slow'} {k}" for k in w]
                        G.append([x[:, k].mean() / o[:, k].mean() - 1 for k in range(3)])
                        for lab, v in (("$10K only", al("10K", q, z)), ("from day 365", o), ("new", x)):
                            print(f"   {q} {'quick' if z else 'slow '} {lab:13s} {show(v)}, after 1 year {np.mean(v[:, 0] < 0):.1%}")
                    for e in ("full", "bad"):
                        o, x = al(AF, q, False, e), al(arm, q, False, e)
                        bad += [f"{q} {e} edge {k}" for k in lower(o, x, False)]
                        print(f"   {q} {e} edge, slow, average after 1 / 2 / 3 years: " + ", ".join(f"{o[:, k].mean():,.0f} -> {x[:, k].mean():,.0f}" for k in range(3)))
                    o, x = al("10K", q, False), al(arm, q, False, "66", "x0.7")
                    bad += [f"{q} payouts x0.7 {k}" for k in lower(o, x, False)]
                    print(f"   {q} payouts of bigger accounts x0.7, average after 1 / 2 / 3 years: " + ", ".join(f"{o[:, k].mean():,.0f} -> {x[:, k].mean():,.0f}" for k in range(3)))
                g = np.mean(G, 0)
                print(f"RESULT|{n}|{arm}|{'FAIL' if bad else 'PASS'}| average after 1 / 2 / 3 years {g[0]:+.1%} / {g[1]:+.1%} / {g[2]:+.1%} | {'; '.join(bad)}", flush=True)
