"""CFDPOOL stage 1 (docs/PREREG_CFDPOOL_20261226.md): uv run python -u -m scripts.cfdpool_20261226"""
import multiprocessing as mp
import warnings

import numpy as np
import pandas as pd

import scripts.cfdedge_20261226 as E

warnings.filterwarnings("ignore")
MK = ("NQ", "ES", "YM", "RTY")


def one(mk):
    days, a, night, pre = E.tables(mk)
    o, h, l, c, v = a
    sr = pd.Series
    past = lambda x: x.shift(1).to_numpy()
    R = sr(np.nanmax(h, 1) - np.nanmin(l, 1))
    base = past(R.rolling(20, min_periods=20).median())
    cl = pd.DataFrame(c).ffill(axis=1).to_numpy()
    pc = np.r_[np.nan, cl[:-1, 385]]
    mv = c[:, 5] - o[:, 0]
    d = np.sign(mv)
    eff = np.abs(mv) / (np.nanmax(h[:, :6], 1) - np.nanmin(l[:, :6], 1))
    vo = np.nansum(v[:, :6], 1)
    wd = (days.astype(int) + 3) % 7
    ok = np.isfinite(base + o[:, 6] + mv + c[:, 385]) & (d != 0)
    b = np.full(len(days), np.nan)
    for i in np.flatnonzero(ok):
        S = E.F * base[i]
        b[i] = (E.go(a, i, 6, d[i], S)[0] - E.FRAC * o[i, 6]) / S
    big = np.abs(mv) / base
    X = np.c_[eff, big, (o[:, 0] - pc) * d / base, (o[:, 0] - pre) * d / base, np.abs(o[:, 0] - pc) / base, past(R.rolling(5).median()) / base,
              past(sr(np.abs(cl[:, 385] - o[:, 0]) / R.to_numpy())), np.log(vo / past(sr(vo).rolling(20).median())), wd == 0, wd == 4, eff * big, eff >= .5]
    return mk, pd.DataFrame(X, days), sr(b, days), sr(d, days), sr(eff, days)


def main():
    with mp.Pool(4) as p:
        T = {r[0]: r[1:] for r in p.map(one, MK)}
    rows = {}
    for mk in MK:
        X, b, d, eff = T[mk]
        k = [m for m in ("ES", "YM", "NQ") if m != mk][:2]                      # the two other large indices
        X = X.copy()
        for j, m in enumerate(k):
            X[f"o{j}"] = T[m][2].reindex(X.index).to_numpy() * d.to_numpy()
        rows[mk] = (X.to_numpy(float), b.to_numpy(), X.index.year.to_numpy() if hasattr(X.index, "year") else pd.DatetimeIndex(X.index).year.to_numpy(), eff.to_numpy())
    X, b, yr, eff = rows["NQ"]
    clean = eff >= .5
    good = lambda r: np.isfinite(r[0]).all(1) & np.isfinite(r[1])
    pred, lo, hi = (np.full(len(b), np.nan) for _ in range(3))
    for Y in range(2016, 2024):
        Z, y, e = [], [], []
        for mk in MK:
            r = rows[mk]
            k = good(r) & (r[2] >= 2011) & (r[2] < Y)
            if k.sum() < 200:
                continue
            mu, sd = r[0][k].mean(0), r[0][k].std(0) + 1e-9
            if mk == "NQ":
                M = mu, sd
            Z.append((r[0][k] - mu) / sd)
            y.append(np.clip(r[1][k], -1.2, 8))
            y[-1] = y[-1] - y[-1].mean()
            e.append(r[3][k] >= .5)
        nqn = len(Z[0])
        Z, y = np.vstack(Z), np.concatenate(y)
        w = np.linalg.solve(Z.T @ Z + len(y) / 10 * np.eye(Z.shape[1]), Z.T @ y)
        te = good(rows["NQ"]) & (yr == Y)
        pred[te] = (X[te] - M[0]) / M[1] @ w
        s, q = Z[:nqn] @ w, e[0]
        lo[te], hi[te] = np.quantile(s[q], 1 / 3), np.quantile(s[~q], 2 / 3)
        print(Y, "rows", len(y), "of them NQ", nqn)
    f = np.isfinite(pred)
    ts = lambda x: x.mean() / x.std(ddof=1) * len(x) ** .5
    H = (f & (yr < 2020), f & (yr >= 2020))
    print(f"\nthe bot 2016-23: {f.sum()} trades {b[f].mean():+.3f}; clean {b[f & clean].mean():+.3f}, messy {b[f & ~clean].mean():+.3f}")
    print(f"rank correlation score/result {pd.Series(pred[f]).corr(pd.Series(b[f]), method='spearman') if False else np.corrcoef(np.argsort(np.argsort(pred[f])), np.argsort(np.argsort(b[f])))[0, 1]:+.3f}")
    u, s = f & clean & (pred >= lo), f & clean & (pred < lo)
    t = (b[u].mean() - b[s].mean()) / np.hypot(b[u].std() / u.sum() ** .5, b[s].std() / s.sum() ** .5)
    hv = [b[u & k].mean() - b[s & k].mean() for k in H]
    print(f"(a) clean: taken {b[u].mean():+.3f} ({u.sum()}), skipped {b[s].mean():+.3f} ({s.sum()}), t {t:+.2f}, halves {hv[0]:+.3f} {hv[1]:+.3f} -> {'STAGE 2' if t >= 2.5 and min(hv) > 0 else 'out'}")
    u = f & ~clean & (pred >= hi)
    hv = [b[u & k].mean() for k in H]
    print(f"(b) messy, top third: {b[u].mean():+.3f} ({u.sum()}), t {ts(b[u]):+.2f}, halves {hv[0]:+.3f} {hv[1]:+.3f} -> {'STAGE 2' if ts(b[u]) >= 2.5 and min(hv) > 0 and b[u].mean() >= .2 else 'out'}")


if __name__ == "__main__":
    main()
