"""Win rate and result per year, every morning's trade: our price data to 28 October 2026, then FundingPips' own prices (PAST_PRICES.txt, never committed), then the trial.
uv run python -W ignore -m scripts.years_20261229 <PAST_PRICES.txt>"""
import sys

FILE = sys.argv[1]                                                          # before the imports: they change sys.argv
import numpy as np
import pandas as pd

import scripts.cfdrelay_20261226 as C

C.R.load()
P = C.N._P
T = P["t"]["full"]
f = pd.DataFrame({"m": np.array(P["ent"], float), "pts": np.array(T["pts"], float), "S": np.array(T["S"], float), "px": np.array(T["px"], float)}).dropna()
f["d"] = pd.to_datetime(f.m.astype("int64"), unit="m")
f["R"] = f.pts / f.S
f["net"] = f.R - P["FRAC"] * f.px / f.S                                     # the backtest's cost: spread and slippage
p = pd.read_csv(FILE, skiprows=1)
p = p[pd.to_numeric(p.R, errors="coerce").notna() & p.day.astype(str).str.match(r"^\d{4}\.")]
p = p[p.dir.astype(float) != 0]
p["d"] = pd.to_datetime(p.day, format="%Y.%m.%d")
p["R"] = p["net"] = p.R.astype(float)                                       # already after the real spread
x = pd.concat([f[["d", "R", "net"]], p[p.d > f.d.max().normalize()][["d", "R", "net"]], pd.DataFrame({"d": [pd.Timestamp("2026-12-28")], "R": [-1.], "net": [-1.]})]).sort_values("d")


def run(v):
    m = k = 0
    for i in v:
        k = 0 if i > 0 else k + 1
        m = max(m, k)
    return m


print("cost share of the price", P["FRAC"], "| first day", x.d.min().date())
for y, g in x.groupby(x.d.dt.year):
    q = g.groupby(g.d.dt.month).net.sum()
    print(f"{y} | {len(g):3d} trades | {(g.R > 0).sum():3d} win {np.mean(g.R > 0):5.1%} | before costs {g.R.sum():+6.1f} | after costs {g.net.sum():+6.1f} stops | months that lost {(q < 0).sum():2d} of {len(q)} | longest losing run {run(g.R)}")
print(f"all  | {len(x)} trades | win {np.mean(x.R > 0):.1%} | after costs {x.net.sum():+.1f} stops")
