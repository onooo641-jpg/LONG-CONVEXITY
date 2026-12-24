"""CFDFIVE (docs/PREREG_CFDFIVE_20261224.md): a FundingPips 5K as the first step of the whole plan.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv LEAN_SEED=1 FIVE_POOL=16-23 uv run python -u -m scripts.cfdfive_20261224   (then FIVE=report)
FIVE_FEE = other price of the 5K; FIVE_X = spread points
"""
import multiprocessing as mp
import os

import numpy as np

import scripts.cfdspeed_20261224 as X

M, W, C, G, A, PR = X.M, X.W, X.C, X.G, X.A, X.PR
STARTS = (150., 200., 250., 350., 500., 750.)
PLAN = ("T3", 2000., (2e4, True))
RULES = (None, 1e9, 222., 333., 444.)                                      # 5K while cash is below this; None = reference
UP = {150.: 250., 200.: 250., 250.: 350., 350.: 500., 500.: 750.}
FEE, XP = float(os.environ.get("FIVE_FEE", "66")), float(os.environ.get("FIVE_X", "1"))
TAG = ("" if FEE == 66 else f"f{FEE:.0f}") + ("" if XP == 1 else f"x{XP:.0f}")
FILE = "data/cache/cfdfive{}_{}_{}.npy"
S10 = dict(W.F["fpips"][1])
S5 = {5: (FEE, 0), **S10}


def book(five):
    W.F["fpips"] = (W.F["fpips"][0], S5 if five else S10, W.F["fpips"][2])


def by(x):
    return lambda c: 5 if FEE <= c < x or FEE <= c < S10[10][0] else 10 if c >= S10[10][0] else None


def job(j):
    q, h = j
    book(True)
    lv, lu = X.Lives(q, h, XP, {5: (.01, .03), 10: (.01, .03)}), PR.Lucid(G["paths"][q][h])
    o = []
    for x in RULES:
        book(x is not None)
        o.append([M.grow(lv, lu, c, PLAN, None, None if x is None else by(x), True) for c in STARTS])
    return j, o


def figs(q, seeds, tag=TAG):
    """rule, start -> $10K share, big loss share, median year 1, median two years, mean two years, unlucky two years"""
    a = np.concatenate([np.load(FILE.format(tag, q, s)) for s in seeds])
    y1, y2 = a[..., 0], a[..., 1]
    return np.array([(y2 >= 1e4).mean(0) * 100, (y2 < -.5 * np.array(STARTS)).mean(0) * 100, np.median(y1, 0), np.median(y2, 0), y2.mean(0), np.percentile(y2, 20, axis=0)])


def fmt(v):
    return "$10K+ {:3.0f}% | big loss {:4.1f}% | year 1 {:>7,.0f} | two years {:>8,.0f} | mean {:>8,.0f} | unlucky {:>7,.0f}".format(*v)


def report():
    f = figs("16-23", (1, 2))
    cells = [("2024-26 seeds 1-2", "24-26", (1, 2)), ("2016-23 fresh", "16-23", (5, 6)), ("2024-26 fresh", "24-26", (5, 6))]
    cells = [c for c in cells if all(os.path.exists(FILE.format(TAG, c[1], s)) for s in c[2])]
    for i, c in enumerate(STARTS):
        print(f"\n${c:,.0f}")
        for r, x in enumerate(RULES):
            print(f"  2016-23 {'10K first' if x is None else 'always 5K' if x > 1e6 else f'5K < ${x:.0f}':12s} {fmt(f[:, r, i])}")
        ok = [r for r in range(1, len(RULES)) if f[1, r, i] <= f[1, 0, i] + 1e-9 and f[0, r, i] >= f[0, 0, i] - 1e-9]
        if not ok:
            print("  nothing qualifies")
            continue
        r = max(ok, key=lambda r: (f[0, r, i], -f[1, r, i]))
        print("  CHOSEN", RULES[r])
        q1 = q2 = True
        for n, q, ss in cells:
            g = figs(q, ss)
            a, b = g[:, 0, i], g[:, r, i]
            k1 = (b[[0, 2, 3]] >= a[[0, 2, 3]] - 1e-9).all() and b[1] <= a[1] + 1e-9
            q1 &= k1
            print(f"    {n:18s} 10K {fmt(a)}\n{'':>23s}new {fmt(b)} {'ok' if k1 else 'NOT ok'}")
            if c in UP:
                u = g[:, 0, STARTS.index(UP[c])]
                k2 = (b[[0, 2, 3]] >= u[[0, 2, 3]] - 1e-9).all() and b[1] <= u[1] + 1e-9
                q2 &= k2
                print(f"{'':>17s}ref ${UP[c]:.0f} {fmt(u)} {'ok' if k2 else 'NOT ok'}")
        print(f"  -> Q1 {'PASS' if q1 else 'FAIL'}" + (f", Q2 (${c:.0f} instead of ${UP[c]:.0f}) {'PASS' if q2 else 'FAIL'}" if c in UP else ""))


RST = (150., 200., 250., 350., 500., 750., 1000., 1500., 3000.)
RTR = (None, *((w, {z: S5[z][0] for z in zs}) for w in ("none", "fp") for zs in ((10,), (10, 5))))


def rjob(j):
    """CFDRETRY: buy again when the cash / 3 step has left nothing open"""
    q, h = j
    book(True)
    lv, lu = X.Lives(q, h, XP, {5: (.01, .03), 10: (.01, .03)}), PR.Lucid(G["paths"][q][h])
    lv.get("fpips", 5, lv.days[0])                                        # rules of the 5K are read while the book holds it
    o = []
    for v in RTR:
        o.append([])
        for c in RST:
            low = c < 222
            book(low)                                                     # elsewhere the 5K exists only as a retry, never in the cash / 3 step
            o[-1].append(M.grow(lv, lu, c, PLAN, None, by(1e9) if low else None, True, v))
    return j, o


def retry():
    ld = lambda q, ss: np.concatenate([np.load(FILE.format("R" + TAG, q, s)) for s in ss if os.path.exists(FILE.format("R" + TAG, q, s))])

    def fg(a):
        y1, y2 = a[..., 0], a[..., 1]
        return np.array([(y2 >= 1e4).mean(0) * 100, (y2 < -.5 * np.array(RST)).mean(0) * 100, np.median(y1, 0), np.median(y2, 0), y2.mean(0), np.percentile(y2, 20, axis=0)])
    f = fg(ld("16-23", (1, 2)))
    for v, x in enumerate(RTR):
        print(f"{str(x):22s} 2016-23 $10K+ share by start " + " ".join(f"{a:3.0f}" for a in f[0, v]) + " | big loss " + " ".join(f"{a:3.0f}" for a in f[1, v]) + f" | mean share $200-750 {f[0, v, 1:6].mean():.1f}")
    r = int(np.argmax(f[0, :, 1:6].mean(1)))
    r = int(os.environ.get("FIVE_RULE", r))
    print("CHOSEN", RTR[r])
    cells = [("2016-23", fg(ld("16-23", (5, 6, 7, 8)))), ("2024-26", fg(ld("24-26", (1, 2, 5, 6, 7, 8))))]
    for i, c in enumerate(RST):
        ok = ok2 = True
        print(f"\n${c:,.0f}")
        for n, g in cells:
            a, b = g[:, 0, i], g[:, r, i]
            k = (b[[0, 2, 3, 4]] >= a[[0, 2, 3, 4]] - 1e-9).all() and b[1] <= a[1] + 1.
            ok &= k
            print(f"  {n} now {fmt(a)}\n          new {fmt(b)} {'ok' if k else 'NOT ok'}")
            if c in UP:
                u = g[:, 0, RST.index(UP[c])]
                k = (b[[0, 2, 3]] >= u[[0, 2, 3]] - 1e-9).all() and b[1] <= u[1] + 1e-9
                ok2 &= k
        print("  ->", "PASS" if ok else "FAIL", f"| in place of ${UP[c]:.0f}: {'PASS' if ok2 else 'FAIL'}" if c in UP else "")


GST = (350., 500., 750., 1000., 1500., 3000.)
GUP = ((), ("add",), ("swap",), ("add", "swap"), ("add", "swap", "size"), ("add", "swap", "size", "wsf"))
if os.environ.get("FIVE_ADD"):
    GUP = GUP[:2]                                                          # Amendment 1
RE = ("fp", {10: 111, 5: 66.})


def ggjob(j):
    """CFDGROW: small early accounts must not block bigger ones"""
    q, h = j
    book(True)
    lv, lu = X.Lives(q, h, XP, {5: (.01, .03), 10: (.01, .03)}), PR.Lucid(G["paths"][q][h])
    lv.get("fpips", 5, lv.days[0])
    book(False)
    return j, [[M.grow(lv, lu, c, PLAN, None, None, True, RE, u) for c in GST] for u in GUP]


def growrep():
    ld = lambda q, ss: np.concatenate([np.load(FILE.format("G" + TAG, q, s)) for s in ss])

    def fg(a):
        y1, y2 = a[..., 0], a[..., 1]
        return np.array([(y2 >= 1e4).mean(0) * 100, (y2 < -.5 * np.array(GST)).mean(0) * 100, np.median(y1, 0), np.median(y2, 0), y2.mean(0), np.percentile(y2, 20, axis=0)])
    if TAG:
        cells = [(q, fg(ld(q, (5,)))) for q in ("16-23", "24-26")]
        r = int(os.environ["FIVE_RULE"])
    else:
        f = fg(ld("16-23", (1, 2)))
        gain = [(f[3, v, 1:] / f[3, 0, 1:]).mean() for v in range(len(GUP))]
        for v, x in enumerate(GUP):
            print(f"{'+'.join(x) or 'reference':20s} 2016-23 two years " + " ".join(f"{a:8,.0f}" for a in f[3, v]) + " | big loss " + " ".join(f"{a:4.1f}" for a in f[1, v]) + f" (mean {f[1, v].mean():.1f}) | gain {gain[v]:.3f}")
        r = max((v for v in range(len(GUP)) if f[1, v].mean() <= f[1, 0].mean() + 1e-9), key=lambda v: gain[v])
        cells = [("2016-23", fg(ld("16-23", (5, 6, 7, 8)))), ("2024-26", fg(ld("24-26", (1, 2, 5, 6, 7, 8))))]
    print("CHOSEN", GUP[r])
    for i, c in enumerate(GST):
        ok = ok2 = True
        print(f"\n${c:,.0f}")
        for n, g in cells:
            a, b = g[:, 0, i], g[:, r, i]
            k = (b[[0, 2, 3, 4]] >= a[[0, 2, 3, 4]] - 1e-9).all() and b[1] <= a[1] + 1.
            ok &= k
            print(f"  {n} now {fmt(a)}\n          new {fmt(b)} {'ok' if k else 'NOT ok'}")
            if c in (500., 750., 1000.):
                u = g[:, 0, i + 1]
                ok2 &= (b[[0, 2, 3]] >= u[[0, 2, 3]] - 1e-9).all() and b[1] <= u[1] + 1e-9
        print("  ->", "PASS" if ok else "FAIL", f"| in place of ${GST[i + 1]:,.0f}: {'PASS' if ok2 else 'FAIL'}" if c in (500., 750., 1000.) else "")


def addrep():
    """CFDGROW Amendment 1: ADD against the reference, paired"""
    for i, c in enumerate(GST):
        ok = True
        print(f"\n${c:,.0f}")
        for q, n in (("16-23", "2016-23"), ("24-26", "2024-26")):
            a = np.concatenate([np.load(FILE.format("G" + TAG, q, s)) for s in ((9,) if TAG else (9, 10, 11))])[:, :2, i]
            f = lambda v: ((a[:, v, 1] >= 1e4).mean() * 100, (a[:, v, 1] < -.5 * c).mean() * 100, np.median(a[:, v, 0]), np.median(a[:, v, 1]), a[:, v, 1].mean(), np.percentile(a[:, v, 1], 20))
            x, y, d = f(0), f(1), a[:, 1, 1] - a[:, 0, 1]
            m, e = d.mean(), d.std() / len(d) ** .5
            k = m > 2 * e and y[3] >= x[3] and y[2] >= x[2] - .02 * abs(x[2]) and y[0] >= x[0] - 1 and y[1] <= x[1] + 1
            ok &= k
            print(f"  {n} now {fmt(x)}\n          add {fmt(y)} | mean gain {m:,.0f} (se {e:,.0f}) {'ok' if k else 'NOT ok'}")
        print("  ->", "PASS" if ok else "FAIL")


def main():
    C.setup()
    W.NZ = A.NZ = G["nz"]
    X.engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    W.BK = A.book()
    PR.zbook()
    seed, q = int(os.environ["LEAN_SEED"]), os.environ["FIVE_POOL"]
    old = np.random.default_rng
    np.random.default_rng = lambda s=None: old(seed)
    C.lay_paths()
    np.random.default_rng = old
    n = int(os.environ.get("FIVE_N", "200"))
    with mp.get_context("fork").Pool(4) as p:
        r = np.array([v for _, v in sorted(p.imap_unordered({"R": rjob, "G": ggjob}.get(os.environ.get("FIVE"), job), [(q, h) for h in range(n)], chunksize=2), key=lambda t: t[0][1])], float)
    if n == 200:
        np.save(FILE.format((os.environ.get("FIVE") or "") + TAG, q, seed), r)
    print("saved", r.shape)


if __name__ == "__main__":
    {"report": report, "retry": retry, "grow": growrep, "add": addrep}.get(os.environ.get("FIVE"), main)()
