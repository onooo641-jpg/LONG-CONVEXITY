"""How often and how much a $100K Audacity 2-Step account pays in the backtest (description only). COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.grownext_payouts_20261230"""
import datetime as dt, sys
sys.argv = ["x"]
import numpy as np
import scripts.grownext_20261230 as G
import scripts.grownext_mini_20261230 as M
G.E.setup()
p0 = G.N.load()
p0["HI"] = (dt.date.fromisoformat(str(p0["LO"])[:10]) + dt.timedelta(1100)).isoformat()
P = G.N._P
lo, hi = (int(np.datetime64(P[k], "m").astype("int64")) for k in ("LO", "HI"))
T = P["t"]["66"]
col = [np.asarray(T[c], float) for c in ("S", "px", "pts", "mae", "mfe")]
for q in G.N.POOLS:
    pay, fees, yrs = [], 0, 0
    for h in G.paths(q, 2690, 150):
        c = M.account([(int(P["ent"][i]) + sh * 1440, int(P["ex"][i]) + sh * 1440, *(x[i] for x in col), P["eff"][i] >= .5) for i, sh in h], lo, hi)
        pay += [v for t, v in c if v > 0 and v != 549.]
        fees += sum(v == -549. for _, v in c)
        yrs += (hi - lo) / 1440 / 365.25
    a = np.array(pay)
    print(f"{q}: payouts a year {len(a) / yrs:.1f}, middle ${np.median(a):,.0f}, average ${a.mean():,.0f}, 1 in 10 above ${np.percentile(a, 90):,.0f}, largest ${a.max():,.0f}; accounts bought a year {fees / yrs:.1f}")
