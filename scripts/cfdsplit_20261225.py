"""CFDSPLIT (docs/PREREG_CFDSPLIT_20261225.md): several FundingPips $10K accounts against one bigger one for the same money.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdsplit_20261225"""
import multiprocessing as mp

import numpy as np

import scripts.cfdfrisk_20261225 as X

R, T = X.R, X.T
X.AHEAD = 4
PAIRS = {25: 3, 50: 4, 100: 8}
Q = ("16-23", "24-26")


def key(k, end, pause, e, q, s):
    """end: '' today's file, 'A' files 1-3, 'B' files 1-4"""
    if k in (50, 100):
        return (k, 5., .009, e, False, q, s, 0, {50: .03, 100: None}[k], 0)
    return (k, X.CAP[k], .008, e, False, q, s, 1, pause, 0, *((.014,) if end == "B" else ()))


def row(o, b):
    p = lambda x: np.percentile(x[:, 3], 95)
    m = lambda c: f"{np.median(b[:, c]):,.0f} -> {np.median(o[:, c]):,.0f}"
    return (f"{b[:, 0].mean():7,.0f} -> {o[:, 0].mean():7,.0f} ({o[:, 0].mean() / b[:, 0].mean() - 1:+.0%}) | days {m(2)} | own cash typical {m(3)}, bad {p(b):,.0f} -> {p(o):,.0f}"
            f" | year 1 {m(4)} | red {np.mean(b[:, 4] < 0):.1%} -> {np.mean(o[:, 4] < 0):.1%} | fees/yr {b[:, 5].mean():,.0f} -> {o[:, 5].mean():,.0f} | first payout {np.nanmedian(b[:, 6]):,.0f} -> {np.nanmedian(o[:, 6]):,.0f}")


def times(o, n):
    o = o.copy()
    o[:, [0, 1, 3, 4, 5, 6]] *= n                                            # money columns; days stay
    return o


def main():
    X.PZ.update({50: .03, 100: .03})
    X.setup()
    print("funded size cap, times the account: " + ", ".join(f"${k}K {v:.1f}" for k, v in X.CAP.items()))
    with mp.get_context("fork").Pool(4) as p:
        r = X.run(p, [key(10, "A", z, "66", Q[0], s) for z in (.05, .03) for s in (71, 72)] + [key(k, "", .03, "66", Q[0], s) for k in PAIRS for s in (71, 72)])
        g = lambda *a: np.concatenate([r[key(*a, "66", Q[0], s)] for s in (71, 72)])
        d = {z: np.median(g(10, "A", z)[:, 2]) for z in (.05, .03)}
        lim = min(np.median(g(k, "", .03)[:, 2]) for k in (25, 50))
        for z in d:
            print(f"STAGE 1 $10K, pause {z:.0%}: profit {g(10, 'A', z)[:, 0].mean():,.0f}, days {d[z]:.0f} (bigger accounts {lim:.0f})")
        ok = [z for z in d if d[z] <= lim]
        pz = max(ok, key=lambda z: g(10, "A", z)[:, 0].mean()) if ok else min(d, key=d.get)
        print(f"chosen pause {pz:.0%}", flush=True)
        S2 = range(73, 79)
        E = ("66", "full", "half", "bad")
        r = X.run(p, [key(k, end, pz if k == 10 else .03, e, q, s) for k, end in ((10, "A"), (10, "B"), *((k, "") for k in PAIRS)) for e in E for q in Q for s in S2])
    g = lambda k, end, e, q: np.concatenate([r[key(k, end, pz if k == 10 else .03, e, q, s)] for s in S2])
    print("STAGE 2, seeds 73-78: one bigger account -> several $10K")
    for k, n in PAIRS.items():
        for end in "AB":
            bad, st = [], []
            for e in E:
                for q in Q:
                    o, b = times(g(10, end, e, q), n), g(k, "", e, q)
                    print(f"  ${k}K -> {n} x $10K, {end} | {T.LAB if e == '66' else e:4s} | {q} | {row(o, b)}")
                    if e == "66":
                        bad += [f"{q} {w}" for w, c in (("profit < +10%", o[:, 0].mean() < 1.1 * b[:, 0].mean()), ("days", np.median(o[:, 2]) > np.median(b[:, 2])),
                                ("own cash", np.median(o[:, 3]) > np.median(b[:, 3])), ("bad own cash", np.percentile(o[:, 3], 95) > np.percentile(b[:, 3], 95)),
                                ("year 1", np.median(o[:, 4]) < np.median(b[:, 4])), ("red", np.mean(o[:, 4] < 0) > np.mean(b[:, 4] < 0) + .01)) if c]
                    elif e == "bad":
                        st.append((b[:, 0].mean(), o[:, 0].mean()))
                    elif o[:, 0].mean() < b[:, 0].mean():
                        bad.append(f"{q} {e} edge")
            if sum(v for _, v in st) < sum(v for v, _ in st):
                bad.append("bad stops")
            print(f"RESULT ${k}K -> {n} x $10K, {end}:", "PASS" if not bad else "FAIL: " + "; ".join(bad))


if __name__ == "__main__":
    main()
