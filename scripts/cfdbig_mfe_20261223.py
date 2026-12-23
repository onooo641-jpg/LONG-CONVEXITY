"""CFDBIG check: best price before the exit, strict on 1-minute bars (the stop's own minute is not counted). Writes data/cache/cfdbig_mfe.npy.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdbig_mfe_20261223
"""
import inspect

import numpy as np
import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdboot_20261223 as C
import scripts.finpro_20261223 as FP

C.setup()
old = C._G["real"]
s = inspect.getsource(A.leg_audit)
a = 'mfe=max(best, fav, 0.0), kind="stop"'
assert s.count(a) == 1
exec(compile(s.replace(a, 'mfe=max(best, 0.0), kind="stop"'), "strict", "exec"), A.__dict__)
new = FP.load()[0]
assert (new.ent.to_numpy() == old.ent.to_numpy()).all() and np.allclose(new.pts, old.pts)
np.save("data/cache/cfdbig_mfe.npy", new.mfe.to_numpy())
y = old.day.astype(str).str[:4].astype(int)
p = pd.read_csv("data/public/cfdlever_us100_eaquote_path.csv")
p = p[(p.rule == "OD575") & (p.h2 == 0)] if "h2" in p else p
fin = set(p[np.isfinite(p.mfe_A1)].date)
have = old.day.astype(str).isin(fin)
print("year  trades  changed  mean best price in stops: old  strict   share with tick path")
for q in sorted(y.unique()):
    m = (y == q).to_numpy()
    print(q, m.sum(), int((new.mfe[m] < old.mfe[m] - 1e-9).sum()), round((old.mfe[m] / old.S[m]).mean(), 3), round((new.mfe[m] / old.S[m]).mean(), 3), f"{have[m].mean():.0%}")
