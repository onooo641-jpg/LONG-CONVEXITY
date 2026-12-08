import multiprocessing as mp, pandas as pd
import scripts.one_account_883_20261208 as O
from scripts.radar_price import scaled
O.P877._BARS = O.C875._bars()
own = O.T.book({"NQ": O.SP.bars("NQ"), "ES": O.SP.bars("ES")}, "through")
O._C["ES:NY $1300"] = O.lucid(scaled(own["ES:NY"], 1300/900))
O._C["W $1300"] = O.lucid(O.C875._book(O.P877._BARS, O.P877.STRATS["W"], 1300, False))
tz = O._C["ES:NY $1300"]["entry_ts"].dt.tz
starts = list(pd.date_range("2016-01-01","2025-10-01",freq="MS",tz=tz))
with mp.get_context("fork").Pool(3) as p:
    S = dict(p.map(O.start_job, [(n,s) for n in O._C for s in starts], chunksize=4))
for n in O._C:
    d = pd.DataFrame([S[(n,s)] for s in starts]); r24 = pd.DataFrame([S[(n,s)] for s in starts if s.year>=2024])
    q = ", ".join(f"{c}% ${-d.worst.quantile(1-c/100):,.0f}" for c in (50,55,75,90))
    print(f"{n}: cash incl CrossTrade covering {q} | 2024-25 starts 50% ${-r24.worst.quantile(0.5):,.0f}")
