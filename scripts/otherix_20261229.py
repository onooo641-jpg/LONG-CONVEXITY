"""OTHERIX (docs/PREREG_OTHERIX_20261229.md): uv run python -u -W ignore -m scripts.otherix_20261229"""
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.cfdpool_20261226 as P

E = P.E


def one(mk):
    _, _, b, d, eff = P.one(mk)
    if mk == "RTY":                                                         # three times the cost: take off two more
        days, a, *_ = E.tables(mk)
        o, h, l, c, _ = a
        R = pd.Series(np.nanmax(h, 1) - np.nanmin(l, 1))
        base = R.rolling(20, min_periods=20).median().shift(1).to_numpy()
        b = b - 2 * E.FRAC * o[:, 6] / (E.F * base)
    return mk, pd.DataFrame(dict(b=b, eff=eff, d=d))


if __name__ == "__main__":
    with mp.Pool(4) as p:
        T = dict(p.map(one, P.MK))
    nq = T["NQ"].dropna()
    day = nq.index
    yr = pd.DatetimeIndex(day).year.to_numpy()
    X = {m: T[m].reindex(day) for m in ("ES", "YM", "RTY")}
    e = np.column_stack([np.where(np.isfinite(X[m].b), X[m].eff.fillna(-1), -1) for m in X])
    r = np.column_stack([X[m].b for m in X])
    messy = (nq.eff < .5).to_numpy()
    best = e.argmax(1)
    arms = {"A cleanest of the three": (e.max(1) >= .5, r[np.arange(len(r)), best]), "B S&P": (e[:, 0] >= .5, r[:, 0]), "C Dow": (e[:, 1] >= .5, r[:, 1]), "D Russell": (e[:, 2] >= .5, r[:, 2])}
    b = nq.b.to_numpy()

    def st(x):
        return f"{len(x):4d} trades {x.mean():+.3f} t {x.mean() / x.std(ddof=1) * len(x) ** .5:+.2f} wins {np.mean(x > 0):.0%}" if len(x) > 2 else "none"
    W = {"2016-23": (yr >= 2016) & (yr < 2024), "2016-19": (yr >= 2016) & (yr < 2020), "2020-23": (yr >= 2020) & (yr < 2024)}
    for w, k in W.items():
        print(f"{w}: Nasdaq clean {st(b[k & ~messy])} | messy {st(b[k & messy])} | messy share {messy[k].mean():.0%}")
    go = []
    for n, (ok, x) in arms.items():
        z = {w: x[k & messy & ok] for w, k in W.items()}
        a = z["2016-23"]
        t = a.mean() / a.std(ddof=1) * len(a) ** .5
        good = a.mean() >= .10 and t >= 2. and z["2016-19"].mean() > 0 and z["2020-23"].mean() > 0
        go += [n] if good else []
        print(f"{n:24s} " + " | ".join(f"{w} {st(v)}" for w, v in z.items()) + f" -> {'goes on' if good else 'KILLED'}")
    if go:
        L = {"2010-15": yr < 2016, "2024-26": yr >= 2024}
        for n in go:
            ok, x = arms[n]
            z = {w: x[k & messy & ok] for w, k in L.items()}
            a = np.concatenate(list(z.values()))
            t = a.mean() / a.std(ddof=1) * len(a) ** .5
            print(f"stage 2 {n}: " + " | ".join(f"{w} {st(v)}" for w, v in z.items()) + f" | together t {t:+.2f} -> {'goes on to the account test' if t >= 1.5 and min(v.mean() for v in z.values()) > 0 else 'FAIL'}")
    else:
        print("KILLED at stage 1")
