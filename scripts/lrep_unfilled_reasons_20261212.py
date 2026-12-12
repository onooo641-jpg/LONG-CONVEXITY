import dataclasses as dc, numpy as np, pandas as pd
import scripts.friend_combo_875_20261203 as C
import scripts.prop_replay_20261201 as PR
from ict import data as D
from backtest.engine import simulate, BacktestConfig
NY=PR.NY
days_all = pd.read_parquet(D.PROCESSED_DIR / "nq_1m.parquet", columns=["ts"])["ts"]
days_all = pd.Series(days_all.dt.tz_convert(NY).dt.normalize().dt.date.unique())
days_all = sorted(d for d in days_all if pd.Timestamp("2016-01-04").date() <= d <= pd.Timestamp("2026-10-27").date() and pd.Timestamp(d).dayofweek < 5)
rng = np.random.default_rng(PR.SEED)
sample = set(str(d) for d in rng.choice(days_all, size=PR.N_DAYS, replace=False))
bars=C._bars()
o=C.A.snap_orders(C.generate_orders(bars, dc.replace(C.LTFSweepConfig(), stop_leg_closed_only=True)))
r=simulate(o,bars,BacktestConfig(risk_per_trade_usd=1300,**C.FILLS))
print(r.columns.tolist()[:40])
r["day"]=r["trading_date"].astype(str)
s=r[r.day.isin(sample)]
filled_days=set(C.M._filled(r).trading_date.astype(str)) & sample
un=s[~s.day.isin(filled_days)]
rc=[c for c in r.columns if "reason" in c][0]
print("sample days with an order but no fill:", un.day.nunique())
print(un.groupby(rc).day.nunique())
# all history, share
fd=set(C.M._filled(r).trading_date.astype(str)); u=r[~r.day.isin(fd)]
print("ALL 2016-26 days with order, no fill:", u.day.nunique(), "filled days:", len(fd)); print(u.groupby(rc).day.nunique())
