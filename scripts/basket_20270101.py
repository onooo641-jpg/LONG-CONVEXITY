"""Description, no test: the bot's risk shared across the indices that are clean on the same morning (docs/PREREG_CALM_20270101.md).
First: scripts/calm_20270101.py bars NQ (ES, YM, RTY). Then: OMP_NUM_THREADS=1 PYTHONPATH=. uv run python -W ignore scripts/basket_20270101.py"""
import numpy as np, pandas as pd, sys
C="/tmp/claude-0/s/310140017339/scratchpad"
R0,FLAT,R1=930,1315,1320
def trades(mk):
    z=np.load(f"{C}/calm_{mk}.npz"); d=z["days"]; o,h,l,c=z["a"][:,:,R0:FLAT+1].astype(float)
    M=pd.Series(np.nanmax(h[:,:-1],1)-np.nanmin(l[:,:-1],1)).rolling(20).median().shift(1).to_numpy()
    F=pd.DataFrame(c).ffill(axis=1).to_numpy()
    mv=F[:,5]-o[:,0]; k=np.abs(mv)/(np.nanmax(h[:,:6],1)-np.nanmin(l[:,:6],1)); w=np.sign(mv); px=o[:,6]; S=.125*M
    hi,lo=h[:,6:FLAT-R0],l[:,6:FLAT-R0]; op=o[:,6:FLAT-R0]
    adv=np.where(w[:,None]>0,px[:,None]-lo,hi-px[:,None]); fav=np.where(w[:,None]>0,hi-px[:,None],px[:,None]-lo)
    a=np.nan_to_num(adv,nan=-9e9)>=S[:,None]; f=np.nan_to_num(fav,nan=-9e9)>=8*S[:,None]
    ia=np.where(a.any(1),a.argmax(1),9999); jf=np.where(f.any(1),f.argmax(1),9999)
    last=F[:,FLAT-R0-1]
    gap=w*(op[np.arange(len(px)),np.minimum(ia,op.shape[1]-1)]-px)/S
    r=np.where((ia<=jf)&(ia<9999),np.minimum(-1,np.nan_to_num(gap,nan=-1)),np.where(jf<9999,8.,w*(last-px)/S))-1.1e-4*px/S
    return pd.DataFrame({"d":d,"w":w,"k":k,"r":r}).set_index("d")
T={m:trades(m) for m in ("NQ","ES","YM","RTY")}
J=T["NQ"].join(T["ES"],rsuffix="_ES").join(T["YM"],rsuffix="_YM").join(T["RTY"],rsuffix="_RTY")
y=J.index.year
for lab,p in (("2010-15",(y<=2015)),("2016-23",(y>=2016)&(y<=2023)),("2024-26",y>=2024)):
    n=J[p&(J.k>=.5)&J.r.notna()]
    print(f"\n{lab}: NQ clean mornings {len(n)}, NQ {n.r.mean():+.3f} sd {n.r.std():.2f}")
    for m in ("ES","YM","RTY"):
        q=n[(n["k_"+m]>=.5)&(n["w_"+m]==n.w)&n["r_"+m].notna()]
        u=J[p&(J["k_"+m]>=.5)&J["r_"+m].notna()]
        if len(q)>30: print(f"  {m}: also clean, same side on {len(q)/len(n):.0%}: NQ there {q.r.mean():+.3f}, {m} there {q['r_'+m].mean():+.3f}, correlation {np.corrcoef(q.r,q['r_'+m])[0,1]:.2f}; {m} on all its own clean mornings {u['r_'+m].mean():+.3f} ({len(u)})")
    parts=[n.r]+[n["r_"+m].where((n["k_"+m]>=.5)&(n["w_"+m]==n.w)) for m in ("ES","YM","RTY")]
    b=pd.concat(parts,axis=1).mean(axis=1)
    b2=pd.concat(parts[:2],axis=1).mean(axis=1)
    for t_,x in (("NQ alone",n.r),("NQ + every clean index",b),("NQ + S&P if clean",b2)):
        print(f"  {t_:24s} average {x.mean():+.3f}, sd {x.std():.2f}, 2 x average / variance {2*x.mean()/x.var():.3f}")
