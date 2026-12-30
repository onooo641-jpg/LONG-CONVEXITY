"""RUNNER (docs/PREREG_RUNNER_20261230.md): what happens to a trade that is already winning.
uv run python -W ignore -m scripts.runner_20261230 minute"""
import bisect
import glob
import multiprocessing as mp
import sys
from dataclasses import dataclass, fields, replace

ARGS = sys.argv[1:]

import numpy as np
import pandas as pd


def sessions(first="2010-01-01", root="NQ"):
    """day -> (stop, minutes, open, high, low, close) from 09:30 to 16:59 New York; stop = 0.125 x median 09:30-15:55 range of the 20 sessions before"""
    f = sorted(glob.glob(f"data/raw/{root}_v_0_1m_*.parquet"))
    b = pd.concat([pd.read_parquet(x)[["ts", "open", "high", "low", "close"]] for x in f]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= first]
    t = b.ts.dt.tz_convert("America/New_York")
    b["m"], b["day"] = t.dt.hour * 60 + t.dt.minute, t.dt.date
    b = b[(b.m >= 570) & (b.m < 1020)]
    h = b[b.m <= 955].groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
    h = h[h.n >= 200]
    med = (h.h - h.l).rolling(20).median().shift(1)
    out = []
    for d, z in b.groupby("day"):
        m, s = z.m.to_numpy(), med.get(d, np.nan)
        if s == s and m[0] == 570:
            out.append((d, .125 * s, m, *(z[c].to_numpy(float) for c in ("open", "high", "low", "close"))))
    return out


def walk(x, last):
    """the bot's trade held to the close of bar `last` -> (result in stops, direction, clean, still open after 15:55); None = no trade or a day that ends early"""
    _, S, m, O, H, L, C = x
    j = int(np.searchsorted(m, 576))
    if j >= len(m) or m[j] > 579 or not (m == 955).any() or m[-1] < max(last, 959) or C[j - 1] == O[0]:
        return None
    d = np.sign(C[j - 1] - O[0])
    clean = abs(C[j - 1] - O[0]) / max(H[:j].max() - L[:j].min(), .01) >= .5
    e, z = O[j], int(np.searchsorted(m, last, "right"))
    up, dn = (H[j:z] - e, e - L[j:z]) if d > 0 else (e - L[j:z], H[j:z] - e)
    a, q = dn >= S, up >= 8 * S
    a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (a, q))
    k = min(a, q)
    r = -1. if a <= q and a < 10**6 else 8. if q < 10**6 else d * (C[z - 1] - e) / S
    return r, d, clean, k == 10**6 or m[j + k] > 955


def minute():
    P = {"2010-15": (2010, 2015), "2016-23": (2016, 2023), "2024-26": (2024, 2026)}
    t = lambda v: v.mean() / (v.std(ddof=1) / len(v) ** .5) if len(v) > 1 and v.std() else 0.
    for root in ("NQ", "ES", "YM", "RTY"):
        D = sessions(root=root)
        B = [(x, w) for x in D if (w := walk(x, 955))]
        y = np.array([x[0].year for x, _ in B])
        now, clean, opn = (np.array([w[k] for _, w in B]) for k in (0, 2, 3))
        print(f"\n{root}: {len(B)} trades, {opn.sum()} still open at 15:55 ({opn.mean():.1%}), now {now.mean():+.3f} stops a trade before costs")
        for last in ((959,) if root != "NQ" else (959, 957, 964, 969, 974, 989, 1004)):
            g = np.array([(walk(x, last) or (np.nan,))[0] for x, _ in B]) - now
            ok = opn & np.isfinite(g)
            s = " | ".join(f"{k} {g[ok & (y >= a) & (y <= c)].mean():+.3f} ({(ok & (y >= a) & (y <= c)).sum()})" for k, (a, c) in P.items())
            print(f"  close {(last + 1) // 60}:{(last + 1) % 60:02d}: extra per open trade {g[ok].mean():+.3f} stops, t {t(g[ok]):+.2f} | {s} | clean {g[ok & clean].mean():+.3f}, messy {g[ok & ~clean].mean():+.3f} | winners at 15:55 {g[ok & (now > 0)].mean():+.3f} | per trade of all {np.where(ok, g, 0).mean():+.4f}")
        for a in range(2010, 2027):
            if root == "NQ" and ((k := opn & (y == a)).any()):
                g9 = np.array([(walk(x, 959) or (np.nan,))[0] for (x, _), v in zip(B, k) if v]) - now[k]
                print(f"     {a}: {np.nansum(g9):+6.1f} stops on {k.sum()} trades")


# ---------------------------------------------------------------- parts B to E: the simulators behind the tables, with a hook for the running trade
class Hook:
    """cap = challenge target in stops (0 = as now, 99 = none); up = (trigger, floor) as shares of the account on the funded account until the first payout;
    chal = (trigger, floor) as shares of the challenge target; near = messy challenge mornings count as clean when at most this share is missing; pz = pause until the first payout"""

    def __init__(s, cap=0, up=(), chal=(), near=0., pz=0.):
        s.cap, s.up, s.chal, s.near, s.pz, s.log, s.flip = cap, up, chal, near, pz, None, False

    def __call__(s, i, edge, u, cost, net, mae, need, bal, K, funded, ever, tg, news):
        if funded:
            if not s.up or ever:
                return net, mae
            tr, fl, goal, cap = s.up[0] * K - bal, s.up[1] * K - bal, 0., 0
        else:
            if need <= 0 or not (s.cap or s.chal):
                return net, mae
            tr, fl = (s.chal[0] * tg * K - bal, s.chal[1] * tg * K - bal) if s.chal else (0., 0.)
            goal, cap = need, s.cap
        P = (MIRROR if s.flip else PATH)[i]
        k = P.sc[edge][funded]
        if k <= 0:
            return net, mae
        cm, end, term = P.cm, P.k, None
        if cap and P.hit:
            end, term = P.ext(cap, edge)
        last = cm[end] * k * u - cost                                       # best profit of the trade
        kg = bisect.bisect_left(cm, (goal + cost) / u / k, 0, end + 1) if goal and last >= goal else 10**9
        kt = bisect.bisect_left(cm, (tr + cost) / u / k, 0, end + 1) if tr > 0 and last >= tr else 10**9 if tr > 0 else -1
        if s.up or s.chal:
            b = (fl + cost) / u                                             # the new stop in points
            if kt < kg and kt < 10**9 and b > -P.S:
                for m in range(max(kt, 0), end + 1):
                    if (P.fc[m] if m == kt else P.lo[m]) * k <= b:
                        x = (b if m == kt else min(b, P.op[m] * k)) - 1.
                        v = u * x - cost
                        if funded and news and v > 0 and P.window(m):
                            v = 0.
                        if s.log is not None:
                            s.log.append((i, funded, "floor", round(bal), round(net), round(v), P.nm[m]))
                        return v, min(mae, u * max(0., -P.wl[m]) + cost)
                    if m >= kg:
                        break
        if kg < 10**9:
            if s.log is not None and term is not None and net < goal:
                s.log.append((i, funded, "pass", round(bal), round(net), round(goal), 0))
            return goal, mae
        if term is None:
            return net, mae
        if s.log is not None:
            s.log.append((i, funded, "ran on", round(bal), round(net), round(u * term - cost), 0))
        return u * term - cost, mae


class Path:
    """one trade minute by minute, in points in its direction from the entry; k = the minute it ended in"""

    def __init__(s, i, p, b, fed, flip=False):
        r = p["real"]
        a, z = b["at"](p["ent"][i] + 1), b["at"](p["ex"][i] + 1)
        z = max(z, a + 1)
        o, op, hi, lo, cl, nm = b["op"][a], b["op"], b["hi"], b["lo"], b["cl"], b["nm"]
        fv, ad = r.mfe.iloc[i], r.mae.iloc[i]
        up, dn = hi[a:z].max() - o, o - lo[a:z].min()
        d = 1. if abs(up - fv) + abs(dn - ad) <= abs(dn - fv) + abs(up - ad) else -1.
        q = a + int(np.searchsorted(nm[a:a + 400], 955, "right")) if (nm[a:a + 400] >= 955).any() else z
        q = max(q, z)
        f = (lambda x, y: ((x - o), (y - o))) if d > 0 else (lambda x, y: ((o - y), (o - x)))
        h, l = f(hi[a:q], lo[a:q])
        s.op, s.fc = d * (op[a:q] - o), d * (cl[a:q] - o)
        s.nm, s.k, s.S = nm[a:q].tolist(), z - a - 1, float(r.S.iloc[i])
        full = p["TR"]["full"]
        s.hit = full.pts.iloc[i] > 7 * s.S and s.nm[s.k] < 955
        top = max(float(h[:s.k + 1].max()), 0.)
        if flip and s.hit:                                                  # after the 8-stop minute every gain becomes the same loss
            j, m = s.k + 1, 16 * s.S
            h, l, s.op, s.fc = h.copy(), l.copy(), s.op.copy(), s.fc.copy()
            h[j:], l[j:], s.op[j:], s.fc[j:] = m - l[j:], m - h[j:], m - s.op[j:], m - s.fc[j:]
            h[s.k] = min(h[s.k], 8 * s.S)
            s.fc[s.k] = min(s.fc[s.k], 8 * s.S)
        s.lo, s.wl, s.cm = l, np.minimum.accumulate(l), np.maximum.accumulate(h).clip(0).tolist()
        s.sc, s.pts = {}, {}
        for e, t in p["TR"].items():
            m, loser = t.mfe.iloc[i], t.pts.iloc[i] <= 0
            c = m / top if top > 0 and m > 0 else 0.
            s.sc[e] = (c, c * p["cut"][e][i] if loser else c)
            s.pts[e] = (float(t.pts.iloc[i]), float(t.pts.iloc[i] / full.pts.iloc[i]) if full.pts.iloc[i] > 0 else 1.)
        s.fed, s.memo = fed, {}

    def ext(s, cap, edge):
        """a winner that is not closed at 8 stops: (last minute, points) with the original stop and the target at `cap` stops"""
        if (cap, edge) not in s.memo:
            pts, c = s.pts[edge]
            for m in range(s.k, len(s.nm)):
                if m > s.k and s.lo[m] <= -s.S:
                    out = m, -s.S - 1.
                    break
                if s.cm[m] >= cap * s.S:
                    out = m, pts * cap / 8.
                    break
            else:
                out = len(s.nm) - 1, c * float(s.fc[-1])
            s.memo[cap, edge] = out
        return s.memo[cap, edge]

    def window(s, m):
        n = s.nm[m]
        return 580 <= n <= 590 or 595 <= n <= 605 or s.fed and (835 <= n <= 845 or 865 <= n <= 935)


PATH, MIRROR = [], []
FIRST = False                                                               # True: only the first programme gets the change, the later one (Blueberry Flex -> Prime) keeps its files


def prepare():
    """simulators with the hook, the trades' paths and every account's present setup"""
    global X, E, T, N, R, C, W, L, ONE
    import scripts.sparedays_20261229 as X
    E, N, R = X.E, X.N, X.R
    T = E.T
    C = T.C
    W, L = E.setup()
    E.W, E.L = W, L
    X.W, X.L = W, L
    p = N.load()
    from ict import data as D
    b = D.load("1m", False)[["ts", "open", "high", "low", "close"]]
    ts = b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    ny = b.ts.dt.tz_convert("America/New_York")
    bars = dict(at=lambda v: int(np.searchsorted(ts, v)), nm=(ny.dt.hour * 60 + ny.dt.minute).to_numpy(), op=b.open.to_numpy(float), hi=b.high.to_numpy(float), lo=b.low.to_numpy(float), cl=b.close.to_numpy(float))
    fomc = N._fomc()
    PATH[:] = [Path(i, p, bars, d in fomc) for i, d in enumerate(p["real"].day)]
    MIRROR[:] = [Path(i, p, bars, d in fomc, True) if x.hit else x for i, (d, x) in enumerate(zip(p["real"].day, PATH))]
    # FundingPips
    x = E.sub(T.x, "        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n",
              "        if W.hk:\n            net, mae = W.hk(i, edge, u, cost, net, mae, .1205 * K - bal if not funded else 0., bal, K, funded, W.paid < np.inf, .12, True)\n        limit = (.03 if three else .02) * (K + bal if a.daybal else K)\n")
    x = E.sub(x, "p[\"eff\"][i] < (a.cf if funded else W.cc(a, t0))):\n", "p[\"eff\"][i] < (a.cf if funded else W.cc(a, t0)) and not (W.near and not funded and .12 * K - bal <= W.near * K)):\n")
    exec(x, N.__dict__)
    C.World.hk, C.World.near = None, 0.
    # the ten others
    s = E.sub(X.s, "def run_w(", "def run_r(")
    s = E.sub(s, "        base = K + bal if daybal else K\n", "        if F.hk:\n            net, mae = F.hk(i, edge, q, cost, net, mae, need if not funded else 0., bal - (F.buffer * K if funded else 0.), K, funded, ever, F.evals[ph][0] if not funded else 0., F.news in (\"5\", \"2\"))\n        base = K + bal if daybal else K\n")
    s = E.sub(s, "(0 if p.get(\"eff2\", p[\"eff\"])[i] >= .5 else 4)]", "(0 if p.get(\"eff2\", p[\"eff\"])[i] >= .5 or F.hk and F.hk.near and F.evals[ph][0] * K - bal <= F.hk.near * K else 4)]")
    old = "if lk and not ever else a.pause)"
    assert s.count(old) == 2
    s = s.replace(old, "if lk and not ever else min(a.pause, F.hk.pz) if F.hk and F.hk.pz and not ever and (ready() or not F.pdays and not F.days) else a.pause)")
    exec(s, R.__dict__)


def firm(F, hk):
    f = {x.name: getattr(F, x.name) for x in fields(F)}
    if f["up"]:
        f["up"] = (f["up"][0], firm(f["up"][1], hk))
    return HFirm(**{**f, "hk": hk})


def run(n, p, hk=None, e="66", z=False, log=None):
    if n == E.FP:
        b = replace(T.V[C.FP][1], er=.014, rf00=.014, cc=.5)
        if hk and hk.pz:
            b = replace(b, pause=hk.pz, p2=.03)
        if z:
            b = replace(b, **N.QUICK)
        w = C.World(p, None, b, e, None)
        w.first, w.rule, w.ea, w.hk, w.near = True, None, None, hk, hk.near if hk else 0.
        return w.run()
    F, a, kw, plan, mid = W[n]
    l, c = E.PASS.get(n, (None, 0.))
    q = (lambda x: replace(x, end=1)) if z else (lambda x: x)
    t = lambda v: v and (firm(v[0], None if FIRST else hk), q(v[1]), v[2])
    return R.run_r(p, firm(F, hk), q(a), e, G=plan, log=log, later=t(L[n][l]) if l else None, cushion=c, mid=t(mid), **kw)


def least(n):
    F, a = W[n][:2] if n != E.FP else (None, None)
    return .01 if n == E.FP else max(a.m, F.minpay, F.thr)


def arms(n):
    """part -> {name: Hook}"""
    b1 = max(round(least(n) + .002, 5), .012)
    up = {f"C {T_:.0%} to {b:.1%}{', then wait' if w else ''}": Hook(up=(T_, b), pz=b if w else 0.) for T_ in (.02, .03, .04) for b in sorted({b1, .02}) if T_ - b >= .008 - 1e-9 for w in (0, 1)}
    messy = n == E.FP or W[n][1].tab and any(x[k] > x[k + 4] for x in W[n][1].tab for k in range(4))
    return {"B": {f"B target {'none' if c == 99 else c}": Hook(cap=c) for c in (10, 12, 99)}, "C": up,
            "D": {f"D {a:.0%} to {b:.0%} of the target": Hook(chal=(a, b)) for a, b in ((1 / 2, 1 / 6), (2 / 3, 1 / 3), (5 / 6, 1 / 2))},
            "E": {f"E messy if {x:.1%} missing": Hook(near=x) for x in (.015, .03, .045)} if messy else {}}


DT = (60, 90, 120, 180, 270, 365)


def budget(n):
    return 154.5 if n == E.FP else 2 * 84. + .5 if "FXIFY" in n else 2 * W[n][0].fee + .5


def year(j):
    """1,000 one-year histories with money for two tries: first payout day, its size, money by each date, paid in before it"""
    n, arm, q, z, sd, e = j
    hk = ARM[n].get(arm)
    out = []
    for p in T.paths_y(q, sd, 1000):
        v, d, g = T.money(run(n, p, hk, e, z), budget(n))
        out.append((d[g[0]] if len(g) else np.inf, v[g[0]] if len(g) else np.nan, *(v[d <= t].sum() for t in DT), -v[:g[0] if len(g) else None].sum()))
    return j, np.array(out, float)


def long(j):
    n, arm, q, z, sd, e = j
    hk = ARM[n].get(arm)
    return j, np.array([N.stats(run(n, p, hk, e, z)) for p in N.paths(q, sd)])


def pool(f, J, k=4):
    with mp.get_context("fork").Pool(k) as P:
        return dict(P.imap_unordered(f, J, chunksize=1))


def show(y, l):
    d = y[:, 0]
    paid = d[np.isfinite(d)]
    return (f"paid in a year {np.mean(d <= 365):5.1%}, day {np.median(paid):3.0f}, first ${np.nanmedian(y[:, 1]):4.0f}, year 1 {y[:, 7].mean():6,.0f} | paid by {'/'.join(f'{np.mean(d <= t):.0%}' for t in DT[:4])}"
            f" | paid in before {y[:, 8].mean():4.0f} | long run {l[:, 0].mean():6,.0f}, own cash {l[:, 3].mean():4.0f}")


def worse(y0, l0, y, l, year1=False):
    bad = [f"money by {t}" for k, t in enumerate(DT) if y[:, 2 + k].mean() < y0[:, 2 + k].mean() - 10]
    bad += [f"paid by {t}" for t in DT if np.mean(y[:, 0] <= t) < np.mean(y0[:, 0] <= t) - .01]
    bad += ["long run"] if l[:, 0].mean() < .995 * l0[:, 0].mean() else []
    return bad + (["year 1"] if year1 and y[:, 7].mean() < y0[:, 7].mean() else [])


def gains(y0, l0, y, l):
    """year 1 in %, typical day, share paid in a year, long run in %"""
    f = lambda v: np.median(v[np.isfinite(v)])
    return y[:, 7].mean() / y0[:, 7].mean() - 1, f(y[:, 0]) - f(y0[:, 0]), np.mean(y[:, 0] <= 365) - np.mean(y0[:, 0] <= 365), l[:, 0].mean() / l0[:, 0].mean() - 1


def stage1(names, parts):
    sd = range(2601, 2605)
    J = [(n, a, "16-23", False, y, "66") for n in names for a in ("now", *(k for v in parts for k in arms(n)[v])) for y in sd]
    ry, rl = pool(year, J), pool(long, J)
    for n in names:
        al = lambda r, a: np.concatenate([r[n, a, "16-23", False, y, "66"] for y in sd])
        y0, l0 = al(ry, "now"), al(rl, "now")
        print(f"\n## {n}\n   {'now':32s} {show(y0, l0)}")
        for v in parts:
            best = None
            for a in arms(n)[v]:
                y, l = al(ry, a), al(rl, a)
                g, bad = gains(y0, l0, y, l), worse(y0, l0, y, l)
                ok = not bad and (g[0] >= .03 or g[1] <= -5 or g[2] >= .03)
                print(f"   {a:32s} {show(y, l)} | year 1 {g[0]:+.1%}, day {g[1]:+.0f}, paid {100 * g[2]:+.1f}, long run {g[3]:+.1%} | {'OK' if ok else '-'} {', '.join(bad)}", flush=True)
                if ok and (best is None or g[0] > best[1]):
                    best = a, g[0]
            print(f"PICK|{n}|{v}|{best[0] if best else 'none'}", flush=True)


def checkone(n):
    f = lambda a, b: a[0] == b[0] and a[1] == b[1]
    ps = [p for q in N.POOLS for p in N.paths(q, 2600, 25)]
    old = [X.run(n, p) for p in ps]
    off = sum(not f(o, run(n, p)) for o, p in zip(old, ps))
    nil = sum(not f(o, run(n, p, Hook(up=(9., 8.), chal=(50., 40.)))) for o, p in zip(old, ps))
    here = sum(not f(o, run(n, p, Hook(chal=(-90., -90.)))) for o, p in zip(old, ps))
    res = {v: "/".join(str(sum(not f(o, run(n, p, h)) for o, p in zip(old, ps))) for h in d.values()) for v, d in arms(n).items()}
    return n, f"{n:26s} off {off}, never reached {nil}, new stop below the old one {here} of {len(ps)} histories differ | switched on, histories that change: {res}"


def mirrored(h):
    x = Hook(h.cap, h.up, h.chal, h.near, h.pz)
    x.flip = True
    return x


def judge(n, a, sd, ry, rl, flip=None):
    """stage 2 for one arm against today: all four 57% cells, full and bad edge; prints and returns the verdict"""
    al = lambda r, x, q, z, e="66": np.concatenate([r[n, x, q, z, y, e] for y in sd])
    G, bad = [], []
    for q in N.POOLS:
        for z in (False, True):
            y0, l0, y, l = (al(r, x, q, z) for x in ("now", a) for r in (ry, rl))
            g, w = gains(y0, l0, y, l), worse(y0, l0, y, l, True)
            G.append(g)
            bad += [f"{q} {'quick' if z else 'slow'}: {k}" for k in w]
            print(f"   {q} {'quick' if z else 'slow '} now  {show(y0, l0)}\n   {'':11s} new  {show(y, l)}\n   {'':16s} year 1 {g[0]:+.1%}, day {g[1]:+.0f}, paid {100 * g[2]:+.1f}, long run {g[3]:+.1%} {', '.join(w)}")
        for e in ("full", "bad"):
            u, v = al(ry, "now", q, False, e)[:, 7].mean(), al(ry, a, q, False, e)[:, 7].mean()
            print(f"   {q} {e} edge, slow: year 1 {u:,.0f} -> {v:,.0f} ({v / u - 1:+.1%})")
            bad += [f"{q} {e} edge"] if v < u - .01 * abs(u) else []
        if flip:
            u, v, m = (al(ry, x, q, False)[:, 7].mean() for x in ("now", a, flip))
            print(f"   {q} if the market turns after 8 stops: year 1 {m / u - 1:+.1%}; both together {(v + m) / 2 / u - 1:+.1%}")
            bad += [f"{q} mirrored"] if (v + m) / 2 < u else []
    g = np.mean(G, 0)
    ok = not bad and (g[0] >= .04 or g[1] <= -5 or g[2] >= .04)
    print(f"RESULT|{n}|{a}|{'PASS' if ok else 'FAIL'}| average: year 1 {g[0]:+.1%}, day {g[1]:+.1f}, paid {100 * g[2]:+.1f}, long run {g[3]:+.1%} | {'; '.join(bad)}", flush=True)
    return ok


def stage2(P, sd):
    """P = [(account, arm)]"""
    for n, a in P:
        if ARM[n][a].cap and "+" not in a:
            ARM[n][a + " mirrored"] = mirrored(ARM[n][a])
    X_ = [(n, x) for n in dict.fromkeys(n for n, _ in P) for x in ("now", *(a for m, a in P if m == n))]
    cells = [(q, z) for q in N.POOLS for z in (False, True)]
    J = [(n, x, q, z, y, "66") for n, x in X_ for q, z in cells for y in sd]
    M = [(n, a + " mirrored", q, False, y, "66") for n, a in P if a + " mirrored" in ARM[n] for q in N.POOLS for y in sd]
    ry = pool(year, J + M + [(n, x, q, False, y, e) for n, x in X_ for q in N.POOLS for y in sd for e in ("full", "bad")])
    rl = pool(long, J)
    for n, a in P:
        print(f"\n## {n}: {a}")
        judge(n, a, sd, ry, rl, a + " mirrored" if a + " mirrored" in ARM[n] else None)


def check():
    """off = today's figures; a level that is never reached, or below the stop there is = no change; switches change something; examples by hand"""
    with mp.get_context("fork").Pool(4) as P:
        r = dict(P.imap_unordered(checkone, list(W), chunksize=1))
    print("\n".join(r[n] for n in W), flush=True)
    for a, h in (("B", Hook(cap=99)), ("C", Hook(up=(.03, .012))), ("D", Hook(chal=(2 / 3, 1 / 3)))):
        h.log = []
        for p in N.paths("16-23", 2600, 40):
            run(E.FP, p, h)
        k = {}
        for x in h.log:
            k.setdefault(x[2], []).append(x)
        print(f"\n{a} at FundingPips: " + ", ".join(f"{u} {len(v)}" for u, v in k.items()))
        for u, v in k.items():
            for x in v[:4]:
                r = N._P["real"].iloc[x[0]]
                print(f"   {r.day} {u}: balance before {x[3]:+d}, today's result {x[4]:+d} -> {x[5]:+d}" + (f" at {x[6] // 60}:{x[6] % 60:02d}" if x[6] else "") + f" (best {r.mfe / r.S:.1f} stops, table result {r.pts / r.S:+.1f})")


if __name__ == "__main__":
    if ARGS[0] == "minute":
        minute()
        sys.exit()
    sys.argv = ["x"]
    prepare()

    @dataclass(frozen=True)
    class HFirm(X.Firm):
        hk: object = None

    ARM = {n: {a: h for d in arms(n).values() for a, h in d.items()} for n in W}
    pick = lambda k: [n for n in W if not k or any(x in n for x in k)]
    if ARGS[0] == "check":
        check()
    if ARGS[0] == "s1":
        stage1(pick(ARGS[2:]), ARGS[1])
    if ARGS[0] == "file":                                                   # the settings file has a target of 50 stops
        BF, f = E.BF, lambda x, y: x[1] == y[1] and x[0] == y[0]
        ps = [p for q in N.POOLS for p in N.paths(q, 2680, 60)]
        a, b, c = ([run(BF, p, h) for p in ps] for h in (Hook(cap=99), Hook(cap=50), None))
        print(f"target 50 against none: {sum(not f(x, y) for x, y in zip(a, b))} of {len(ps)} histories differ; target 8 against none: {sum(not f(x, y) for x, y in zip(a, c))} differ")
    if ARGS[0] in ("s2first", "table"):                                     # as adopted: Blueberry Flex's own challenge has no 8-stop target, the later Prime account keeps its files
        FIRST = True
    if ARGS[0] == "table":                                                  # the rows on the owner's pages, draws and cost lines as in extras_20261229
        BF, h = E.BF, ARM[E.BF]["B target none"]

        def tab(j):
            q, z, sd, on = j
            R.XFER = N.XFER = (10., .02) if on else ()
            out = []
            for p in N.paths(q, sd):
                e = run(BF, p, h, z=z)
                out.append(N.stats(([(t, v * (1.025 if on and v < 0 else 1.)) for t, v in e[0]], *e[1:])))
            return j, np.array(out)

        def same(j):
            q, sd = j
            out = []
            for p in N.paths(q, sd):
                v, d, k = T.money(run(BF, p, h), 158.5)
                out.append((len(k) > 0, d[k[0]] if len(k) else np.nan, v[k[0]] if len(k) else np.nan, v[d <= 365].sum()))
            return j, np.array(out, float)

        r = pool(tab, [(q, z, sd, on) for q in N.POOLS for z, on in ((False, 0), (True, 0), (False, 1)) for sd in range(311, 315)])
        r2 = pool(same, [(q, sd) for q in N.POOLS for sd in range(2231, 2235)])
        al = lambda *k: np.concatenate([r[(*k[:2], sd, k[2])] for sd in range(311, 315)])
        for z in (False, True):
            for q in N.POOLS:
                print(E.K10.line(BF, q, z, "now", al(q, z, 0)))
        for q in N.POOLS:
            a, b, x = al(q, False, 0), al(q, False, 1), np.concatenate([r2[q, sd] for sd in range(2231, 2235)])
            print(f"after card and payout costs {q}: {a[:, 0].mean():,.0f} -> {b[:, 0].mean():,.0f} a year ({b[:, 0].mean() / a[:, 0].mean() - 1:+.1%}), own cash {N.med(a[:, 3]):.0f} -> {N.med(b[:, 3]):.0f}")
            print(f"with $158 {q}: payout {x[:, 0].mean():.1%}, day {np.nanmedian(x[:, 1]):.0f}, first payout {np.nanmedian(x[:, 2]):.0f}, first year {x[:, 3].mean():,.0f}")
    if ARGS[0] in ("s2", "s2first"):
        P = [x.strip().split("|")[1:] for x in open("docs/jx_runs/runner_s1_20261230.txt") if x.startswith("PICK|") and not x.strip().endswith("|none")]
        stage2([(n, a) for n, _, a in P if n in pick(ARGS[1:])], range(2671, 2677) if FIRST else range(2611, 2617))
