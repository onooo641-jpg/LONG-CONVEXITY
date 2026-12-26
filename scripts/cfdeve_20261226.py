"""CFDEVE (docs/PREREG_CFDEVE_20261226.md): COSTLIM=1 uv run python -u -m scripts.cfdeve_20261226 s0"""
import sys

ARGS = sys.argv[1:]

import numpy as np

import scripts.cfdrelay_20261226 as C

N, SLIP = C.N, .09


def holds():
    """per trade still open at 15:55: (row, profit at 15:55 in stops, direction, {y: extra stops before swap}, price / stop)"""
    from ict import data as D
    b = D.load("1m", False)[["ts", "open", "high", "low", "close"]]
    tz = b.ts.dt.tz_convert("America/New_York")
    ts = b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[m]").astype("int64")
    nm = (tz.dt.hour * 60 + tz.dt.minute).to_numpy()
    op, hi, lo, cl = (b[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    r = N._P["real"]
    ent, ex = (r[c].to_numpy().astype("datetime64[m]").astype("int64") for c in ("ent", "ex"))
    S, pts, fv, ad = (r[c].to_numpy(float) for c in ("S", "pts", "mfe", "mae"))
    out, seen = [], 0
    for i in range(len(r)):
        z = np.searchsorted(ts, ex[i])
        if z >= len(ts) or not 950 <= nm[z] <= 956:
            continue
        a = np.searchsorted(ts, ent[i] + 1)
        o = op[a]
        seg = slice(a, max(z, a + 1))
        up, dn = hi[seg].max() - o, o - lo[seg].min()
        d = 1 if abs(up - fv[i]) + abs(dn - ad[i]) <= abs(dn - fv[i]) + abs(up - ad[i]) else -1
        seen += 1
        px = cl[z]
        e = np.searchsorted(ts, ts[z] + 17 * 60 + 30)                        # next morning 09:25
        if e >= len(ts) or ts[e] - ts[z] > 17 * 60 + 35 or tz.iloc[z].weekday() == 4:
            continue
        w = slice(z + 1, e)
        if e - z < 300:
            continue
        g = (px - o) * d / S[i]
        o_, a_, f_ = (op[w] - px) * d / S[i], ((lo if d > 0 else hi)[w] - px) * d / S[i], ((hi if d > 0 else lo)[w] - px) * d / S[i]
        res = {}
        for y in (1, 2):
            stop = max(-y, -1 - g)
            h = np.flatnonzero(a_ <= stop)
            t = np.flatnonzero(f_ >= 8 - g)
            jh, jt = (h[0] if len(h) else 10**9), (t[0] if len(t) else 10**9)
            res[y] = min(stop, o_[jh]) - SLIP if jh <= jt and len(h) else 8 - g if len(t) else (op[e] - px) * d / S[i]
        out.append((i, g, d, res, px / S[i]))
    return out, seen


if __name__ == "__main__":
    C.R.load()
    h, seen = holds()
    yr = np.array([int(str(x)[:4]) for x in N._P["real"].day])
    use = [x for x in h if 2016 <= yr[x[0]] <= 2023]
    print(f"trades {np.sum((yr >= 2016) & (yr <= 2023))} in 2016-23, still open at 15:55 all years {seen}, can be held in 2016-23 {len(use)}")
    chk = np.array([abs(x[1] - N._P['real'].pts.iat[x[0]] / N._P['real'].S.iat[x[0]]) for x in use])
    print(f"check: profit at 15:55 against the trade list, median gap {np.median(chk):.3f} stops, 95% {np.quantile(chk, .95):.3f}")
    if ARGS[:1] == ["s0"]:
        for y in (1, 2):
            for nm_, m in (("all", -9), ("in profit", 0), ("2+ stops up", 2)):
                k = [x for x in use if x[1] > m]
                raw, q = np.array([x[3][y] for x in k]), np.array([x[4] for x in k])
                line = []
                for bp in (0, 2, 3):
                    v = raw - bp * 1e-4 * q
                    line.append(f"{bp} bp {v.mean():+.3f} (t {v.mean() / v.std() * len(v) ** .5:+.2f})")
                lg = np.array([x[2] for x in k]) > 0
                print(f"y {y} {nm_:12s} n {len(k):4d} | " + " | ".join(line) + f" | long {raw[lg].mean():+.3f} short {raw[~lg].mean():+.3f} | cut {np.mean(raw < -.9):.0%}")
