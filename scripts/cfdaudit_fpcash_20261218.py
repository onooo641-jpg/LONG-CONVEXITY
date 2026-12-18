import numpy as np, pandas as pd
import scripts.cfdaudit_20261218 as A, scripts.cfdimprove_20261217 as CI, scripts.cfdbest_20261217 as B, scripts.cfdfirms3_20261217 as F3
F3.setup(); CI.EMERG=float("inf"); CI.leg=A.leg_audit
c=B.mcache(B.bars("NQ","2015-01-01","2026-10-29")); c13=B.mcache(B.bars("NQ","2012-11-01","2016-01-01"))
for cc in (c,c13): A.OPEN[id(cc["arrs"][0])]=cc["b"]["open"].to_numpy(float)
A.AUD.update(gap=False,ss=0.0,th=0.0,es=0.0,spike=False)
W={"16-20":("2016-01-01","2021-01-01"),"21-23":("2021-01-01","2024-01-01"),"24-26":("2024-01-01","2026-10-29")}
print("program | per window: $/yr, cash hole, accounts bought/yr | avg size used as % of 1% risk (2024-26) | 13-15 $/yr, hole")
for n,(h2,er,_) in A.SET.items():
    ch=CI.choices()[n]; rules=F3.P[n][0]; lev=CI.LEV[n]
    recs=CI.days(c,ch,h2,False); tf=CI.frame(recs,rules,lev,.01); te=CI.frame(recs,rules,lev,er) if er!=.01 else None
    out=[]
    for w,(lo,hi) in W.items():
        y,dip,buys,pays=CI.firm_sim2(tf,rules,lo,hi,te=te)
        yrs=(pd.Timestamp(hi)-pd.Timestamp(lo)).days/365.25
        out.append(f"{y:>7,.0f} {dip:>6,.0f} {buys/yrs:>4.1f}")
    r24=[(S,px) for ent,S,px,legs,ts in recs if ent>=np.datetime64("2024-01-01")]
    fr=np.mean([min(.01*1e5/(S*2), lev*1e5/(px*2))*2*S/1000 for S,px in r24])
    recs13=CI.days(c13,ch,h2,False); t13=CI.frame(recs13,rules,lev,.01); e13=CI.frame(recs13,rules,lev,er) if er!=.01 else None
    y13,d13=CI.firm_sim2(t13,rules,"2013-01-01","2016-01-01",te=e13)[:2]
    print(f"{n[:28]:28s} | " + " | ".join(out) + f" | {fr:.0%} | {y13:,.0f} {d13:,.0f}")
