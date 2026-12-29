"""Description only: how trades ended that were still open at a given New York minute and stood at about the same distance from the entry (in stops), 2016 to 28 October 2026.
uv run python -W ignore scripts/stillopen_20261229.py <HHMM> <low> <high>"""
import glob
import sys

import numpy as np
import pandas as pd

T, LO, HI = int(sys.argv[1][:2]) * 60 + int(sys.argv[1][2:]), float(sys.argv[2]), float(sys.argv[3])
root = __file__.rsplit("/scripts/", 1)[0] if "/scripts/" in __file__ else ".."
b = pd.concat([pd.read_parquet(f, columns=["ts", "open", "high", "low", "close"]) for f in sorted(glob.glob(f"{root}/data/raw/NQ_v_0_1m_*.parquet"))]).drop_duplicates("ts").sort_values("ts")
b = b[b.ts >= "2015-11-01"]
t = b.ts.dt.tz_convert("America/New_York")
mn, day = (t.dt.hour * 60 + t.dt.minute).to_numpy(), t.dt.date.to_numpy()
k = (mn >= 570) & (mn < 955)
X, mn, day = b[["open", "high", "low", "close"]].to_numpy(float)[k], mn[k], day[k]
cut = np.r_[0, np.flatnonzero(day[1:] != day[:-1]) + 1, len(day)]
rg, out = [], []
for a, z in zip(cut[:-1], cut[1:]):
    if z - a < 200:
        continue
    med = np.median(rg[-20:]) if len(rg) >= 20 else np.nan
    rg.append(X[a:z, 1].max() - X[a:z, 2].min())
    if str(day[a]) < "2016" or not np.isfinite(med) or mn[a] != 570:
        continue
    O, H, L, C = X[a:z].T
    m = mn[a:z]
    j, n = np.searchsorted(m, 576), np.searchsorted(m, T, "right") - 1
    d, S, e = np.sign(C[j - 1] - O[0]), .125 * med, O[j]
    if not d:
        continue
    bad, good = ((e - L, H - e) if d > 0 else (H - e, e - L))
    s, g = (np.flatnonzero(v[j:] >= w) for v, w in ((bad, S), (good, 8 * S)))
    s, g = (j + v[0] if len(v) else 10**6 for v in (s, g))
    r = -1. if s <= g and s < 10**6 else 8. if g < 10**6 else d * (C[-1] - e) / S
    out.append((min(s, g) > n, d * (C[n] - e) / S, r))
o = pd.DataFrame(out, columns="open now R".split())
c = 2.97 / 59 / 1                                                           # cost at today's price, in stops
for name, q in (("all trades", o), (f"still open at {sys.argv[1]}", o[o.open]), (f"still open and {LO:+.2f} to {HI:+.2f} stops", o[o.open & o.now.between(LO, HI)])):
    print(f"{name}: {len(q)} trades | win {np.mean(q.R > c):.0%} | target {np.mean(q.R >= 8):.0%} | stopped {np.mean(q.R <= -1):.0%} | average {q.R.mean():+.2f} stops | average win {q.R[q.R > c].mean():.1f}")
