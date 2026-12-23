"""CFDBIG3: BrightFunded 90% split add-on at +10/20/30% of the fee, +1 point (same env as cfdgrow)."""
import scripts.cfdgrow_20261223 as W
import inspect
src=inspect.getsource(W.main); a=src[src.index("    C.setup()"):src.index("    f = lambda")]
import textwrap; exec(textwrap.dedent(a), W.__dict__)
s=inspect.getsource(W.sim)
W.sim_src=s
import numpy as np
b=W.FIRM["BrightFunded 100K"]
for rc,rf in ((.01,.01),(.015,.0125)):
    for q in ("16-23","24-26"):
        o=[]
        for sp,m in ((.8,1),(.9,1.1),(.9,1.2),(.9,1.3)):
            ns=dict(W.__dict__); exec(s.replace("split = .8 if ups == 0","split = SP if ups == 0").replace("SP",str(sp)),ns)
            spec=tuple(float(x) for x in (b[0][0],b[0][1]*m,*b[0][2:]))
            v=np.array([ns["sim"](W.G["arr"],W.G["nz2"],i,d,spec,b[1],rc,rf,1.,0) for i,d in W.G["lp"][q]])[:,0]/2.83
            o.append(f"{sp}@{m}: {np.where(v>0,v*.985,v).mean():,.0f}")
        print(rc,rf,q,o,flush=True)
