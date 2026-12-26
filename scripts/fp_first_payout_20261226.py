"""FundingPips $10K: day and size of the first payout. COSTLIM=1 uv run python -m scripts.fp_first_payout_20261226"""
import numpy as np, multiprocessing as mp
import scripts.cfdrelay_20261226 as C
R,N=C.R,C.N; R.load(); V=C.arms(); F,a=V[C.FP]
def job(j):
    q,z,s=j; aa=C.ends(F,a,z); o=[]
    for p in N.paths(q,s):
        ev,req,lo=C.World(p,F,aa,"66",None).run()
        d=[((t-lo)//N.DAY,v) for t,v in ev if v>0]
        c=np.array([sum(v for t,v in ev if (t-lo)//N.DAY<=x) for x in (90,180,365)])
        fees=-sum(v for t,v in ev if v<0 and (not d or (t-lo)//N.DAY<=d[0][0]))
        y1=[v for t,v in d if t<=365]
        o.append((d[0][0] if d else 9999,d[0][1] if d else np.nan,fees,len(y1),np.median(y1) if y1 else np.nan,max(y1) if y1 else np.nan,*c, (d[1][0]-d[0][0]) if len(d)>1 else np.nan))
    return j,np.array(o)
if __name__=="__main__":
    J=[(q,z,s) for q in N.POOLS for z in (0,1) for s in range(443,447)]
    with mp.Pool(4) as p: r=dict(p.map(job,J))
    for q in N.POOLS:
        for z in (0,1):
            x=np.concatenate([r[q,z,s] for s in range(443,447)]); d=x[:,0]
            print(q,"quick" if z else "slow","| first day 10/50/90%",np.percentile(d,[10,25,50,75,90]),"| by day 30/45/60/90/120/180",[f"{np.mean(d<=k):.0%}" for k in (30,45,60,90,120,180)])
            print("   first amount 10/25/50/75/90%",np.nanpercentile(x[:,1],[10,25,50,75,90]).round(),"mean",np.nanmean(x[:,1]).round(),"| fees before it median",np.median(x[:,2]).round(),"90%",np.percentile(x[:,2],90).round(),"| first payout above fees so far",f"{np.mean(x[:,1]>x[:,2]):.0%}")
            print("   payouts in year 1",np.percentile(x[:,3],[10,50,90]),"typical size",np.nanmedian(x[:,4]).round(),"| net after 90/180/365 days median",np.median(x[:,6:9],0).round(),"10%",np.percentile(x[:,6:9],10,axis=0).round(),"| gap to second",np.nanmedian(x[:,9]))
