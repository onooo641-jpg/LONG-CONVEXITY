"""First payout of one FundingPips $10K: size, days, with and without the 1% minimum request (CFDONE correction, 25 Dec).
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -m scripts.cfdfirstpay10k_20261225"""
import multiprocessing as mp, numpy as np, scripts.cfdone_20261225 as S
X=S.X; R=S.R
def j(a):
    R.BK[R.N][0]["funded"]["min_pay"]=a[0]
    return X.job((10,X.CAP[10],.008,"66",False,*a[1:],1,.05,0))[1]
X.setup()
print({n:(v[0]["funded"].get("min_pay"),v[0]["funded"].get("mode")) for n,v in R.BK.items() if v})
with mp.get_context("fork").Pool(4) as p:
    for q in ("16-23","24-26"):
        for m in (0.,.01):
            o=np.concatenate(p.map(j,[(m,q,s) for s in range(181,187)]))
            d,f,pay=o[:,2],o[:,1],o[:,6]; k=lambda a,x: np.sort(a)[int(np.ceil(x*len(a)))-1]; g=np.isfinite(d)
            print(q,"min",m,"profit",round(o[:,0].mean()),"days 10/25/50/75/90",[k(d,x) for x in (.1,.25,.5,.75,.9)],"within 30/60/90/180",[f"{np.mean(d<=x):.0%}" for x in (30,60,90,180)],"first payout 10/25/50/75/90",np.nanpercentile(pay,[10,25,50,75,90]).round(),"covers fees",f"{np.mean(pay[g]>=f[g]):.0%}","own cash",np.median(o[:,3]),np.percentile(o[:,3],95).round(),"y1",np.median(o[:,4]).round(),"red",f"{np.mean(o[:,4]<0):.1%}")
