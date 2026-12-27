"""How often the first minute after entry loses more than WSFunded's 2.5% (docs/NOTES_JX.md, FIRMCHECK2). uv run python -m scripts.wsf_firstminute_20261227"""
import sys
import numpy as np, pandas as pd
from ict import data as D
from scripts import forward_cfd as F
b=D.load("1m"); b=D.add_time_columns(b[b.ts>=pd.Timestamp("2015-10-01",tz="UTC")].reset_index(drop=True))
M=F.prior_median(F.rth_ranges(b)); st,(h,l,c,ts)=F.od_setups(b)
x=[]
for s in st[("OD",575)]:
    m=M.get(pd.Timestamp(s["day"]),np.nan)
    if not np.isfinite(m) or m<=0 or s["e"]+1>s["last"]: continue
    S=.125*m; j=s["e"]+1; d=s["drive"]
    worst=((s["px"]-l[j]) if d>0 else (h[j]-s["px"]))/S
    x.append((pd.Timestamp(s["day"]).year,s["clean"],worst,-(c[j]-s["px"])*d/S))
f=pd.DataFrame(x,columns="y clean worst close".split()); f=f[(f.y>=2016)]
for n,g in (("all",f),("clean 0.5+",f[f.clean>=.5]),("clean, 2024-26",f[(f.clean>=.5)&(f.y>=2024)])):
    print(n,len(g),"days; loss beyond 2.5%% of the account inside the first minute at 1.875%% risk (1.33 stops): touched %.2f%%, still there at the end %.2f%%; worst %.1f stops"%(100*(g.worst>1.3333).mean(),100*(g.close>1.3333).mean(),g.worst.max()))
