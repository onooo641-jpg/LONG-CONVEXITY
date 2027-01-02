"""GUARDTEN (docs/PREREG_GUARDTEN_20270102.md): the moved stop until the first payout at the ten other $10K accounts, with GUARD's correct model.
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.guardten_20270102 check | s1 a|b | s2 ACCOUNT=ARM,.. main|stress      ARM = e.g. 1.8w (floor + 1.8 points, then wait) or 2.8"""
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.afterpay_20270101 as P
import scripts.guard_20270102 as U

F, Q, K = U.F, U.Q, U.K
ARMS = ("1.8", "1.8w", "2.8", "2.8w")
TEN = ["Finotive", "Blueberry Prime", "Blueberry Flex", "WSFunded", "BrightFunded", "FXIFY", "FTMO", "AIFO", "CMC", "Audacity"]


class Guard(U.Guard):
    """GUARD's moved stop with the firm's own floor and news rule"""

    def __init__(s, T, floor, wait, news, e):
        super().__init__(T, e)
        s.floor, s.wait, s.news = floor, wait, news
        none = np.zeros(len(s.fed), bool)
        if news != "windows":
            s.speech = none
        if news == "none":
            s.fed = none

    def __call__(s, *a):
        U.FLOOR, U.NEWSMIN = s.floor, WINDOWS if s.news == "windows" else set()
        return super().__call__(*a)


WINDOWS = U.NEWSMIN


def full(n):
    return next(x for x in Q.G.W if x.startswith(n))


def least(n):
    F_, a = Q.G.W[full(n)][:2]
    return max(a.m, F_.minpay, F_.thr)


def hook(n, arm, e):
    """the general simulator with the moved stop for the first account, until the first payout was asked for"""
    x = Q.G.E.sub(Q.G.s, "        base = K + bal if daybal else K\n", "        if GT and funded and not ever and F is plain:\n            net, mae = GT(i, q, cost, net, mae, bal - F.buffer * K, K)\n        base = K + bal if daybal else K\n")
    x = Q.G.E.sub(x, "lk, rx, pz, rs1 = F.lk, 1., None, False", "lk, rx, pz, rs1 = (0. if GT else F.lk), 1., None, False")
    old = "if lk and not ever else a.pause)"
    assert x.count(old) == 2
    x = x.replace(old, "if lk and not ever else min(a.pause, GT.wait) if GT and GT.wait and not ever and (ready() or not F.pdays and not F.days and not F.qdays) else a.pause)")
    if arm is None:
        g = None
    else:
        fl = max(round(least(n) + .002, 5), .012)
        f = Q.G.W[full(n)][0].news
        g = Guard(9. if arm == "never" else fl + float(arm.rstrip("w")) / 100, fl, least(n) if arm.endswith("w") else 0., "windows" if f in ("5", "2") else "fed" if f == "fomc" else "none", e)
    Q.G.R.__dict__["GT"] = g
    exec(x, Q.G.R.__dict__)


def job(j):
    n, arm, q, z, e, s, k = j
    Q.use(*F.TAB["now", e])
    m = full(n)
    if arm == "plain":
        exec(Q.G.s, Q.G.R.__dict__)
    else:
        hook(n, arm, e)
    return j, np.array([Q.A.totals(*Q.A.life(m, "B", p, "66", z), Q.BUDGET[m]) for p in Q.G.T.paths_y(q, s, k, Q.A.WEEKS)], float)


def many(J):
    with mp.get_context("fork").Pool(4) as p:
        return dict(p.imap_unordered(job, list(dict.fromkeys(J)), chunksize=1))


def line(y, o=None):
    v = K.key(y)
    w = o and K.key(o[0])
    return (f"first year {v['avg']:5,.0f} (typical {v['typ']:5,.0f}) | two years {v['two']:6,.0f} | paid {v['paid']:.1%} | typical day {v['tday']:3.0f}, average with the unpaid {y[:, 1].mean():5.1f} | own cash {v['cash']:5.1f} | below zero {v['loss']:.1%}"
            + (f" | average {v['avg'] / w['avg'] - 1:+.1%}, typical {v['typ'] / w['typ'] - 1:+.1%}, paid {100 * (v['paid'] - w['paid']):+.1f}, day {y[:, 1].mean() - o[0][:, 1].mean():+.0f}, cash {v['cash'] / w['cash'] - 1:+.1%}" if o else ""))


if __name__ == "__main__":
    U.setup()
    PO = tuple(Q.N.POOLS)
    if ARGS[0] == "check":
        r = many([(n, a, q, False, "66", 3300, 30) for n in TEN for a in ("plain", None, "never", "1.8", "1.8w") for q in PO])
        for n in TEN:
            y = {a: np.concatenate([r[n, a, q, False, "66", 3300, 30] for q in PO]) for a in ("plain", None, "never", "1.8", "1.8w")}
            d = lambda a: int((abs(y[a] - y["plain"]) > 1e-6).any(1).sum())
            print(f"{n:16s} smallest payout {least(n):.2%}, histories of 60 that differ from today: switched off {d(None)} | level never reached {d('never')} | moved stop {d('1.8')}, with waiting {d('1.8w')}")
    if ARGS[0] == "s1":
        names, go = TEN[:5] if ARGS[1] == "a" else TEN[5:] if ARGS[1] == "b" else [ARGS[1]], []
        sd = (3301, 3302)
        r = many([(n, a, q, False, "66", s, 500) for n in names for a in (None, *ARMS) for q in PO for s in sd])
        for n in names:
            y = {(a, q): np.concatenate([r[n, a, q, False, "66", s, 500] for s in sd]) for a in (None, *ARMS) for q in PO}
            print(f"## {n}")
            ok = {}
            for a in (None, *ARMS):
                for q in PO:
                    print(f"   {str(a or 'today'):6s} {q} {line(y[a, q], None if a is None else (y[None, q],))}")
                if a:
                    m = lambda f: np.mean([f(y[a, q], y[None, q]) for q in PO])
                    g = m(lambda v, o: v[:, 0].mean() / o[:, 0].mean() - 1)
                    c, d, h = m(lambda v, o: np.mean(v[:, 1] < 366) - np.mean(o[:, 1] < 366)), m(lambda v, o: v[:, 1].mean() - o[:, 1].mean()), m(lambda v, o: v[:, 2].mean() / o[:, 2].mean() - 1)
                    good = g >= -.01 and (c >= .01 or d <= -5) and h <= .005
                    print(f"          both markets: average {g:+.1%}, paid {100 * c:+.1f}, day {d:+.0f}, cash {h:+.1%} -> {'goes on' if good else 'out'}")
                    ok |= {a: g} if good else {}
            go += [f"{n}={max(ok, key=ok.get)}"] if ok else []
        print("GOES ON:", ",".join(go) or "none", flush=True)
    if ARGS[0] == "s2":
        P.stress()
        main = ARGS[2] == "main"
        cells = [(q, z, "66") for q in PO for z in (False, True)] if main else [(q, False, e) for q in PO for e in ("full", "weak", "stops")]
        pick = [x.split("=") for x in ARGS[1].split(",")]
        sd = range(3303, 3309) if main else range(3303, 3306)
        r = many([(n, x, *c, s, 1000) for n, a in pick for x in (None, a) for c in cells for s in sd])
        for n, a in pick:
            print(f"## {n}, {a}")
            G, C, fail = [], [], []
            for c in cells:
                o, v = (np.concatenate([r[n, x, *c, s, 1000] for s in sd]) for x in (None, a))
                u, w = K.key(o), K.key(v)
                G.append(w["avg"] / u["avg"] - 1), C.append(w["paid"] - u["paid"])
                bad = [t for t, x in ((("average", G[-1] < -.005), ("two years", w["two"] < .995 * u["two"]), ("typical", w["typ"] < .99 * u["typ"]), ("paid", C[-1] < .01), ("typical day", w["tday"] > u["tday"]), ("below zero", w["loss"] > u["loss"] + .002),
                                       ("cash", w["cash"] > 1.002 * u["cash"])) if main else (("average", G[-1] < -.01), ("paid", C[-1] < 0))) if x]
                print(f"   {c[0]} {'quick' if c[1] else 'slow '} {c[2]:5s} today {line(o)}\n{'':21s} new   {line(v, (o,))} | {', '.join(bad) or 'ok'}")
                fail += bad
            if main:
                fail += ["average over cells"] * int(np.mean(G) < 0) + ["paid over cells"] * int(np.mean(C) < .02)
            print(f"{n}: average {np.mean(G):+.1%}, paid {100 * np.mean(C):+.1f} ->", "PASS" if not fail else "FAIL: " + ", ".join(sorted(set(fail))), flush=True)
