"""When TTP 5-account Z $1,300 needs its cash (docs/PREREG_TTPREOPEN_20261209.md addendum A). Same model as ttp_reopen_20261209."""
import multiprocessing as mp, numpy as np
import scripts.ttp_reopen_20261209 as T
FF, M, C892, PF = T.FF, T.M, T.C892, T.PF
specs=[("friend","Z",(1300,lt)) for lt in (False,True)]
with mp.get_context("fork").Pool(2) as pool:
    for (k,a,b),v in pool.map(FF.build,specs,chunksize=1): FF._B[(a,b[0],b[1])]=v
T.MODE["dll"]=True
for lt in (False,True):
  for w in T.WINS:
    PF.DAYS=C892.DEFAULT_DAYS; s=None
    for t in T.books("Z",1300,lt,5):
        if len(M.window(t,w))<2: continue
        x=M.series(T.cost(t),T.RULES,None,w); s=x if s is None else s.add(x,fill_value=0.0)
    s=s.ffill().fillna(0.0); d=np.asarray((s.index-s.index[0]).days,float); s=s-T.FEES_YR/365.25*d
    pk=s.cummax().clip(lower=0); dd=s-pk; i=dd.idxmin(); j=s.loc[:i].idxmax()
    print(f"late={lt} {w}: worst dip ${-dd.min():,.0f} from {j.date()} (+${s.loc[j]:,.0f}) to {i.date()} (${s.loc[i]:,.0f}); "
          f"lowest below start ${-min(0,s.min()):,.0f} on {s.idxmin().date()}; end ${s.iloc[-1]:,.0f}")
