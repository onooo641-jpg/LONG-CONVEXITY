"""Win rate per month, May to December 2026: our price data to 28 October, then FundingPips' own prices (the owner's PAST_PRICES.txt, never committed), then the trial.
uv run python -W ignore -m scripts.months_20261229 <PAST_PRICES.txt> [first day, 2026-05-01]"""
import sys

FILE, FIRST = sys.argv[1], (sys.argv[2:] or ["2026-05-01"])[0]
import numpy as np, pandas as pd
import scripts.cfdrelay_20261226 as C
C.R.load(); P=C.N._P
f=pd.DataFrame({"m":np.array(P["ent"],float),"R":np.array(P["t"]["full"]["pts"],float)/np.array(P["t"]["full"]["S"],float)}).dropna()
f["d"]=pd.to_datetime(f.m.astype("int64"),unit="m"); f=f.sort_values("d")
p=pd.read_csv(FILE,skiprows=1); p=p[pd.to_numeric(p.R,errors="coerce").notna()&p.day.astype(str).str.match(r"^\d{4}\.")]
p["d"]=pd.to_datetime(p.day,format="%Y.%m.%d"); p["R"]=p.R.astype(float); p=p[p.dir.astype(float)!=0]
a=f[(f.d>=FIRST)][["d","R"]].copy(); a["s"]="ours"
b=p[p.d>f.d.max().normalize()][["d","R"]].copy(); b["s"]="fp"
x=pd.concat([a,b,pd.DataFrame({"d":[pd.Timestamp("2026-12-28")],"R":[-1.],"s":["trial"]})])
g=x.groupby(x.d.dt.to_period("M")).R
t=pd.DataFrame({"n":g.size(),"win":g.apply(lambda v:(v>0).sum()),"R":g.sum().round(1),"best":g.max().round(1)}); t["pct"]=(t.win/t.n*100).round(1); print(t)
print("all",len(x),(x.R>0).sum(),(x.R>0).mean().round(4),x.R.sum().round(1)); print(x.groupby("s").R.agg(["size","sum",lambda v:(v>0).mean()])); print(b.d.min(),b.d.max())
c=(x.sort_values("d").R<=0).astype(int).tolist(); m=k=0
for i in c: k=k+1 if i else 0; m=max(m,k)
print("longest losing run",m)
