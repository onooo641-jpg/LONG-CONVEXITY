"""CFDAFTER self-check: why calculation and simulator differ"""
import sys
sys.argv = ["x", "none"]
import pickle
import numpy as np
import scripts.cfdafter_20261227 as A
C, N = A.C, A.N
C.R.load(); A.V = C.arms()[C.FP][1]
A.POL = pickle.load(open(A.PK, "rb"))
p = N.load()
print("trades", len(p["ent"]), "with news wait", len(p["nw"]), "cal days", int(np.sum(p["cal"])), "old news", int(np.sum(p["NEWS"])), "funded cap", p["cap"])
v = np.array(list(p["nw"].values())); print("nw quantiles", np.quantile(v, [0, .1, .5, .9, 1]).round(3))
P = N.paths("16-23", 1501, 100)
def go(opt, **kw):
    A.OPT[0] = opt
    a = A.replace_(A.V, **kw) if kw else A.V
    return np.mean([N.stats(N.run_a(x, a, "66"))[0] for x in P])
from dataclasses import replace
A.replace_ = replace
print("plan", go(None))
for arm in ("now", "U"):
    pol = {v: A.POL[(arm, v)] for v in (2, 3)}
    for lab, d in (("both", pol), ("77 only", {2: pol[2]}), ("111 only", {3: pol[3]})):
        print(arm, lab, round(go((d, -99))), "| no news rules", round(go((d, -99), nwait=False, news=0)), flush=True)
print("plan, no news rules", go(None, nwait=False, news=0))
