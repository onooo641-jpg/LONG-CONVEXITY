"""MIRROR (docs/PREREG_MIRROR_20261230.md): the opposite side of the bot's trade, and FundingPips first with another firm second
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.mirror_20261230 trade | account | order"""
import datetime as dt
import multiprocessing as mp
import sys

ARGS = sys.argv[1:]

import numpy as np

FULL, SPREAD = .00011, .000075                                              # cost of a trade as a share of the price
SHAPES = ((1, 1), (1, 2), (2, 1), (2, 2), (2, 4), (4, 2), (4, 4))


def run(x, side, stop, tgt):
    """a trade entered at 09:36 on the bot's side (side 1) or the other one (-1) -> result, best open profit before the exit, in units of S; None = no trade that day"""
    _, S, m, O, H, L, C = x
    j = int(np.searchsorted(m, 576))
    if j >= len(m) or m[j] > 579 or not (m == 955).any() or C[j - 1] == O[0]:
        return None
    d = side * np.sign(C[j - 1] - O[0])
    e, z = O[j], int(np.searchsorted(m, 955, "right"))
    up, dn = ((H[j:z] - e, e - L[j:z]) if d > 0 else (e - L[j:z], H[j:z] - e))
    up, dn = up / S, dn / S
    a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (dn >= stop, up >= tgt))
    if a <= q and a < 10**6:
        return -float(stop), max(0., up[:a].max()) if a else 0.
    if q < 10**6:
        return float(tgt), float(tgt)
    return d * (C[z - 1] - e) / S, max(0., up.max())


def table():
    from scripts.runner_20261230 import sessions
    out = []
    for x in sessions():
        w = run(x, 1, 1, 8)
        if w is None:
            continue
        _, S, m, O, H, L, C = x
        j = int(np.searchsorted(m, 576))
        clean = abs(C[j - 1] - O[0]) / max(H[:j].max() - L[:j].min(), .01) >= .5
        out.append((x[0], clean, O[j] / S, w, run(x, -1, 8, 1), run(x, -1, 1, 8), [run(x, -1, a, b) for a, b in SHAPES]))
    return out


tv = lambda v: v.mean() / (v.std(ddof=1) / len(v) ** .5) if len(v) > 1 and v.std() else 0.


def trade():
    T = table()
    y, clean, px = np.array([t[0].year for t in T]), np.array([t[1] for t in T]), np.array([t[2] for t in T])
    P = {"2010-15": (2010, 2015), "2016-19": (2016, 2019), "2020-23": (2020, 2023), "2016-23": (2016, 2023), "2024-26": (2024, 2026)}
    arms = [("the bot, every morning", 3, None, None), ("the bot, clean mornings", 3, None, True), ("the bot, messy mornings", 3, None, False), ("1 exact mirror (target 1, stop 8), every morning", 4, None, None),
            ("2 exact mirror, messy mornings", 4, None, False), ("  exact mirror, clean mornings (for the picture)", 4, None, True), ("3 other side, stop 1 target 8, messy", 5, None, False)]
    arms += [(f"4 other side, stop {a} target {b}, messy", 6, k, False) for k, (a, b) in enumerate(SHAPES)]
    print(f"{len(T)} mornings; result in S per trade after full cost (0.011% of the price), t value; then the same after the spread only")
    for n, c, k, on in arms:
        r = np.array([(t[c] if k is None else t[c][k])[0] for t in T])
        ok = np.ones(len(T), bool) if on is None else clean == on
        s = []
        for p, (a, b) in P.items():
            i = ok & (y >= a) & (y <= b)
            v, g = r[i] - FULL * px[i], r[i] - SPREAD * px[i]
            s.append(f"{p} {v.mean():+.3f} (t {tv(v):+.1f}) / {g.mean():+.3f}")
        i = ok & (y >= 2016)
        print(f"{n:52s} wins {np.mean(r[i] > 0):4.0%} | before costs {r[i].mean():+.3f} | " + " | ".join(s))
        if n[0] in "1234":
            v = {p: r[ok & (y >= a) & (y <= b)] - FULL * px[ok & (y >= a) & (y <= b)] for p, (a, b) in P.items()}
            good = v["2016-23"].mean() > 0 and tv(v["2016-23"]) >= 2.5 and min(v[p].mean() for p in ("2010-15", "2016-19", "2020-23")) > 0
            print(f"RESULT|{n.strip()}|{'goes on' if good else 'FAIL'}")


def account():
    T = table()
    pools = {"16-23": (dt.date(2016, 1, 1), dt.date(2024, 1, 1)), "24-26": (dt.date(2024, 1, 1), dt.date(2100, 1, 1))}
    print("one $77 try at FundingPips $10K: +12% to pass, -12% is the end, first payout from +1% on day 14 after the first funded trade")
    for q, (lo, hi) in pools.items():
        t = [x for x in T if lo <= x[0] < hi]
        wk = {}
        for i, x in enumerate(t):
            wk.setdefault(x[0] - dt.timedelta(x[0].weekday()), []).append((i, x[0].weekday()))
        w = sorted(wk)
        bot, cost = np.array([x[3][0] for x in t]), FULL * np.array([x[2] for x in t])
        f0 = -bot[bot < 0].sum() / bot[bot > 0].sum()                       # the winners' factor that takes the bot's whole edge away
        cl = np.array([x[1] for x in t])
        for name, c, on, risk, stop, zero in (("the bot, clean mornings, 1.4%", 3, True, .014, 1, False), ("exact mirror, every morning", 4, None, .019, 8, False), ("exact mirror, every morning, bot's edge gone", 4, None, .019, 8, True),
                                              ("exact mirror, messy mornings", 4, False, .019, 8, False)):
            r, best = (np.array([x[c][k] for x in t]) for k in (0, 1))
            if zero:
                r, best = np.where(r < 0, r * f0, r), best
            u = risk / (stop + (cost if c == 4 else 0.))                    # the mirror's loss incl. cost stays under the 2% daily limit
            ok = np.ones(len(t), bool) if on is None else cl == on
            res = []
            for sd in (2841, 2842):
                rng = np.random.default_rng(sd)
                for _ in range(1000):
                    seq = [(7 * k + d, i) for k, a in enumerate([(j + s) % len(w) for j in rng.integers(0, len(w), 27) for s in range(4)][:105]) for i, d in wk[w[a]]]
                    bal, fund, first, day, passed, opens = 0., False, None, None, None, 0
                    for d, i in seq:
                        if d < opens:
                            continue
                        if fund and first is not None and d - first >= 14 and bal >= .01:
                            day = d
                            break
                        if fund and bal >= .03 or not ok[i]:
                            continue
                        first = d if fund and first is None else first
                        ui = u[i] if np.ndim(u) else u
                        if not fund and bal + (best[i] - cost[i]) * ui >= .12:
                            bal = .12
                        else:
                            bal += (r[i] - cost[i]) * ui
                        if bal <= -.12 + 1e-9:
                            break
                        if not fund and bal >= .12 - 1e-9:
                            fund, passed, opens, bal = True, d, d + 6, 0.
                    res.append((passed is not None, day if day is not None else 9999, bal <= -.12 + 1e-9))
            z = np.array(res, float)
            i = ok
            print(f"{q} {name:46s} wins {np.mean(r[i] > 0):4.0%} of its evenings | passes {z[:, 0].mean():5.1%} | paid within a year {np.mean(z[:, 1] < 365):5.1%}, within two {np.mean(z[:, 1] < 735):5.1%} | "
                  f"typical payout day {np.median(z[z[:, 1] < 9999, 1]) if (z[:, 1] < 9999).any() else float('nan'):4.0f} | lost {z[:, 2].mean():5.1%}")


def order_job(j):
    x, q, sd = j
    out = []
    for p in B.T.paths_y(q, sd, 500, A.WEEKS):
        if x is None:
            ev, lo = B.life(B.FP, None, p)
            out.append(A.totals(ev, lo, 1.025 * (77 + 67.76) + 10.5))
        else:
            ev, lo = B.life(B.FP, x, p)
            out.append(A.totals(ev, lo, 1.025 * (77 + FEE[x]) + 10.5))
    return j, np.array(out, float)


def order():
    global A, B, FEE
    import scripts.nexttry2_20261230 as B
    B.ready()
    A = B.A
    names = [n for n in B.G.W if n != B.FP]
    FEE = {n: 84. if "FXIFY" in n else B.G.W[n][0].fee for n in names}
    N = B.N
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(order_job, [(n, q, s) for n in [None, *names] for q in N.POOLS for s in range(2843, 2847)], chunksize=1))
    f = lambda n, g: " / ".join(g(np.concatenate([r[n, q, s] for s in range(2843, 2847)])) for q in N.POOLS)
    al = lambda n, q: np.concatenate([r[n, q, s] for s in range(2843, 2847)])
    for n in [None, *names]:
        own = 1.025 * (77 + (67.76 if n is None else FEE[n])) + 10
        bad = []
        if n is not None:
            for q in N.POOLS:
                o, v = al(None, q), al(n, q)
                bad += [k for k, b in (("money", v[:, 0].mean() < o[:, 0].mean()), *((f"day {m}", np.mean(v[:, 1] <= m) < np.mean(o[:, 1] <= m) - .01) for m in (45, 90, 364))) if b]
            bad += ["own money"] if own > 1.025 * 144.76 + 10 else []
        print(f"FundingPips, then {n or 'FundingPips (your plan)':26s} own money ${own:3.0f} | first year {f(n, lambda v: f'{v[:, 0].mean():6,.0f}')} | paid by day 45 {f(n, lambda v: f'{np.mean(v[:, 1] <= 45):.0%}')} | by day 90 "
              f"{f(n, lambda v: f'{np.mean(v[:, 1] <= 90):.0%}')} | within a year {f(n, lambda v: f'{np.mean(v[:, 1] < 365):.0%}')} | below zero {f(n, lambda v: f'{np.mean(v[:, 0] < 0):.0%}')}{' | worse: ' + ', '.join(dict.fromkeys(bad)) if bad else ''}")


if __name__ == "__main__":
    dict(trade=trade, account=account, order=order)[ARGS[0]]()
