"""CFDBIG2 Part 2 SECOND (docs/PREREG_CFDBIG2_20261223.md): same-direction second trade after a stop-out, kill stage on NQ bars.

uv run python -u -m scripts.cfdsecond_20261223
"""
import numpy as np
import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdboost_20261218 as BO
import scripts.cfdimprove_20261217 as CI

BO.setup()
A.DR.clear()
c = BO._G["NQ"]
arrs, M, mins = c["arrs"], c["M"], c["b"].minutes_from_midnight.to_numpy()
h, l, cl, ts = arrs
F, KT = .125, 8
rows = []
for s in c["st"].get(("OD", 575), []):
    m = M.get(pd.Timestamp(s["day"]), np.nan)
    if not np.isfinite(m) or m <= 0:
        continue
    S, d, px, last = F * m, s["drive"], s["px"], s["last"]
    a = CI.leg(arrs, s["e"], last, px, d, S, KT, False)
    y = pd.Timestamp(s["day"]).year
    rows.append(("first", 0, y, (a["pts"] - .000075 * px - 1) / S))
    if a["kind"] != "stop":
        continue
    for trig in ("entry", "extreme"):
        x = a["x"]
        lv = px
        if trig == "extreme":                                   # best price since 09:30 up to and including the stop bar (known at its close)
            o = s["e"] - 5
            lv = h[o:x + 1].max() if d > 0 else l[o:x + 1].min()
        for cut in (660, 720, 840):
            j = x + 1
            while j < last and mins[j] < cut and d * (cl[j] - lv) <= 0:
                j += 1
            if j < last and mins[j] < cut:
                b = CI.leg(arrs, j, last, cl[j], d, S, KT, False)
                rows.append((trig, cut, y, (b["pts"] - .000075 * cl[j] - 1) / S))
r = pd.DataFrame(rows, columns=["trig", "cut", "y", "R"])
r["w"] = np.where(r.y >= 2024, "24-26", np.where(r.y >= 2016, "16-23", "old"))
g = r[r.w != "old"].groupby(["trig", "cut", "w"]).R.agg(["count", "mean", "std"])
g["se"] = g["std"] / np.sqrt(g["count"])
print("mean R per trade after costs and 1 point (NQ bars); first = the bot's own trade")
print(g[["count", "mean", "se"]].round(3).to_string())
q = g.xs("16-23", level="w")["mean"].drop("first")
pick = q.idxmax()
v = [g.loc[(*pick, w), "mean"] for w in ("16-23", "24-26")]
print("chosen on 2016-23:", pick, [round(x, 3) for x in v], "ALIVE" if min(v) >= .10 else "DEAD (bar 0.10 R in both)")
