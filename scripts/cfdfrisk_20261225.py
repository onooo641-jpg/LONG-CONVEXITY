"""CFDFRISK (docs/PREREG_CFDFRISK_20261225.md): FundingPips funded risk per trade after the first payout, with the real lot tiers.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdfrisk_20261225"""
import multiprocessing as mp

import numpy as np

import scripts.cfdtier_20261224 as R

T, F, K, A, C, G = R.T, R.F, R.K, R.A, R.C, R.G
PZ = {10: .05, 25: .03}
Q = ("16-23", "24-26")


def key(arm, k, tr, q, s, strike=False):
    rk, off = arm
    return (k, CAP[k], rk, tr, strike, q, s, 1, PZ[k], off)


def run(p, ks):
    return dict(p.imap_unordered(R.job, sorted(set(ks), key=str)))


def show(name, o, base):
    v, b = R.stat(o), R.stat(base)
    print(f"  {name} | {R.fmt(v)} | bad case out of pocket {np.percentile(o[:, 3], 95):,.0f} | {v[0] / b[0] - 1:+.0%}")


def main():
    global CAP
    t = K.trades()[0]
    yr = np.array([str(d)[:4] for d in t.day])
    px0 = float(t.px.iloc[-1])
    C.setup()
    R.engine()
    R.BK, R.SIM0, R.NEWS = A.book(), G["sim"], T.news(t)
    G["skip"] = np.zeros(len(t), bool)
    s = T.slip(t, yr)
    R.TR = {"full": F.worse(s, 1, px0), "66": F.worse(T.shrink(s, yr, T.SHARE), 1, px0), "half": F.worse(T.shrink(s, yr, .5), 1, px0)}
    so = np.flatnonzero(s.pts <= -.98 * s.S)
    b = R.TR["66"].copy()
    i = b.index[np.random.default_rng(7).choice(so, int(len(so) * .01), replace=False)]
    b.loc[i, "pts"] = -2.5 * b.S[i]
    b["mae"] = np.maximum(b.mae, -b.pts)
    R.TR["bad"] = b
    CAP = {k: R.cap(k, px0) for k in PZ}
    base = (.008, 0)
    arms = [(rk, off) for rk in (.010, .012, .014) for off in (0, 1)]
    nm = lambda a: f"{a[0]:.1%}, pause {'only until payout 1' if a[1] else 'kept'}"
    with mp.get_context("fork").Pool(3) as p:
        r = run(p, [key(a, k, e, q, x) for a in [base] + arms for k in PZ for e in ("66", "bad") for q in Q for x in (31, 32)])
        z = lambda a, k, e, q, ss: np.concatenate([r[key(a, k, e, q, x)] for x in ss])
        print("STAGE 1, seeds 31-32 | " + R.HEAD)
        for k in PZ:
            for e in ("66", "bad"):
                for q in Q:
                    for a in [base] + arms:
                        show(f"{k}K | {e if e == 'bad' else T.LAB} | {q} | {nm(a)}", z(a, k, e, q, (31, 32)), z(base, k, e, q, (31, 32)))
        rel = lambda a, e: np.mean([z(a, k, e, Q[0], (31, 32))[:, 0].mean() / z(base, k, e, Q[0], (31, 32))[:, 0].mean() for k in PZ])
        ok = [a for a in arms if rel(a, "bad") >= 1]
        if not ok:
            return print("RESULT: FAIL, no arm holds the bad-stops stress in 2016-23")
        best = max(ok, key=lambda a: rel(a, "66"))
        print("chosen on 2016-23:", nm(best))
        S2 = range(33, 39)
        r = run(p, [key(a, k, e, q, x) for a in (base, best) for k in PZ for e in ("66", "full", "half", "bad") for q in Q for x in S2]
                + [key(a, k, "66", q, x, True) for a in (base, best) for k in PZ for q in Q for x in S2])
    print("STAGE 2, seeds 33-38")
    for k in PZ:
        bad, st = [], []
        for e in ("66", "full", "half", "bad", "strikes"):
            for q in Q:
                f = (lambda a: np.concatenate([r[key(a, k, "66", q, x, True)] for x in S2])) if e == "strikes" else (lambda a: z(a, k, e, q, S2))
                o0, o1 = f(base), f(best)
                w = T.LAB if e == "66" else e
                show(f"{k}K | {w:7s} | {q} | {nm(base)}", o0, o0)
                show(f"{k}K | {w:7s} | {q} | {nm(best)}", o1, o0)
                a, b = R.stat(o0), R.stat(o1)
                if e == "66":
                    bad += [f"{q} {n}" for n, c in (("profit < +10%", b[0] < 1.1 * a[0]), ("days", b[1] > a[1]), ("fees 95%", b[2] > a[2]), ("out of pocket", b[4] > a[4]),
                            ("bad out of pocket", np.percentile(o1[:, 3], 95) > np.percentile(o0[:, 3], 95)), ("year 1", b[5] < a[5]), ("red", b[9] > a[9] + .01)) if c]
                elif e in ("full", "half") and (b[0] <= a[0] if e == "full" else b[0] < a[0]):
                    bad.append(f"{q} {e} edge")
                elif e == "bad":
                    st.append((a[0], b[0]))
        if sum(x[1] for x in st) < sum(x[0] for x in st):
            bad.append("bad stops")
        print(f"RESULT {k}K {nm(best)}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


if __name__ == "__main__":
    main()
