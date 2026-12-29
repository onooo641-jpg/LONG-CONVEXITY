"""One row per trading day (the bot's trade and how clean the morning was) for days after the backtest's data ends: repo minute files, then Yahoo's free
minute bars (last 30 days). Prints derived rows only, stores no prices. python scripts/newdays_20261229.py <first day> <price to scale to, 0 = as traded> [local]"""
import glob
import json
import sys
import time
import urllib.request

import numpy as np
import pandas as pd


def table(b, lo, hi, today):
    """the bot's trade per day from futures bars, prices rescaled so that the last one is today's"""
    b = b[(b.ts >= f"{int(lo[:4]) - 1}-10-01") & (b.ts < hi)].copy()
    k = today / float(b.close.iloc[-1])
    b[["open", "high", "low", "close"]] *= k
    t = b.ts.dt.tz_convert("America/New_York")
    mn = (t.dt.hour * 60 + t.dt.minute).to_numpy()
    m = (mn >= 570) & (mn < 955)
    x = pd.DataFrame({c: b[c].to_numpy(float)[m] for c in ("open", "high", "low", "close")})
    x["m"], x["day"], x["ts"] = mn[m], t.dt.date.to_numpy()[m], b.ts.dt.tz_convert("UTC").dt.tz_localize(None).to_numpy()[m]
    g = x.groupby("day").agg(h=("high", "max"), l=("low", "min"), n=("m", "size"))
    g = g[g.n >= 200]
    med, out = (g.h - g.l).rolling(20).median().shift(1), []
    for day, z in x.groupby("day"):
        M, mi = med.get(day, np.nan), z.m.to_numpy()
        j = np.searchsorted(mi, 576)
        if str(day) < lo or not np.isfinite(M) or mi[0] != 570 or j >= len(mi):
            continue
        O, H, L, Z, T = (z[c].to_numpy() for c in ("open", "high", "low", "close", "ts"))
        mv, S = Z[j - 1] - O[0], .125 * M
        if not mv:
            continue
        d, e = np.sign(mv), O[j]
        up, dn = (H[j:] - e, e - L[j:]) if d > 0 else (e - L[j:], H[j:] - e)
        a, q = (int(np.argmax(v)) if v.any() else 10**6 for v in (dn >= S, up >= 8 * S))
        i = min(a, q, len(up) - 1)
        pts = -S if a <= q and a < 10**6 else 8 * S if q < 10**6 else d * (Z[-1] - e)
        out.append((T[j - 1], T[j + i], S, e, pts, max(dn[:i + 1].max(), 0) if a > q or a == 10**6 else S, max(up[:i + 1].max(), 0), day, abs(mv) / (H[:j].max() - L[:j].min())))
    r = pd.DataFrame(out, columns="ent ex S px pts mae mfe day eff".split())
    r["ent"], r["ex"] = r.ent.astype("datetime64[ns]"), r.ex.astype("datetime64[ns]")
    return b, r


def yahoo(p1, p2):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/NQ=F?interval=1m&period1={p1}&period2={p2}"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research script)"}), timeout=60))["chart"]["result"][0]
    f = pd.DataFrame({c: r["indicators"]["quote"][0][c] for c in ("open", "high", "low", "close")})
    f["ts"] = pd.to_datetime(r["timestamp"], unit="s", utc=True)
    return f.dropna()


if __name__ == "__main__":
    root = __file__.rsplit("/scripts/", 1)[0] if "/scripts/" in __file__ else ".."
    old = pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f"{root}/data/raw/NQ_v_0_1m_*2026*.parquet"))])[["ts", "open", "high", "low", "close"]].drop_duplicates("ts")
    parts, now = [old], int(time.time())
    if "local" not in sys.argv:
        for k in range(29, 0, -7):
            try:
                parts.append(yahoo(now - k * 86400, min(now, now - (k - 7) * 86400)))
            except Exception as e:  # noqa: BLE001
                print("# no data", k, repr(e))
    parts = [x.assign(ts=pd.to_datetime(x.ts, utc=True).astype("datetime64[ns, UTC]")) for x in parts]
    b = pd.concat(parts).drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    _, r = table(b, sys.argv[1], "2027-01-01", float(sys.argv[2]) or float(b.close.iloc[-1]))
    print("ROWS", len(r), "bars to", b.ts.iloc[-1])
    print(r.to_csv(index=False, float_format="%.5f"))
