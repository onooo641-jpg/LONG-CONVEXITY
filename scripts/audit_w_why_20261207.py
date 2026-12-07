"""AUDITW follow-up: why W rose after C2 tick rounding. Raw trade P&L (no prop rules), W strict, $1,300 scaled as in
the old figures, before and after C2.

    uv run python -m scripts.audit_w_why_20261207 | tee docs/jx_runs/audit_w_why_20261207.txt
"""
import sys; sys.argv += ["--lucid-cons","0.40","--mae-dll"]
import dataclasses as dc, pandas as pd
import scripts.audit_w_20261207 as A, scripts.own_portfolio_822_20261201 as M
from backtest.engine import BacktestConfig, simulate
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders
from scripts.radar_price import scaled
from bridge.signals import FRIEND_VARIANTS
B=D.load("1m"); kw=FRIEND_VARIANTS["ltf_sweep#868W"]; st=A.FILLS["strict"][0]
o=generate_orders(B, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True))
for lab,oo in (("old",o),("C2",A.snap_orders(o))):
    t=M._filled(simulate(oo,B,BacktestConfig(risk_per_trade_usd=900,**st))); t=scaled(t,1300/900)
    y=t.entry_ts.dt.year
    print(lab,len(t),"net",round(t.net_pnl.sum()),"win%",round((t.net_pnl>0).mean()*100,1),
          "avg loss",round(t.net_pnl[t.net_pnl<0].mean()),"avg win",round(t.net_pnl[t.net_pnl>0].mean()))
    print("  by window", {w:round(t.net_pnl[(t.entry_ts>=pd.Timestamp(M.WIN[w][0],tz='UTC'))&(t.entry_ts<pd.Timestamp(M.WIN[w][1],tz='UTC'))].sum()) for w in A.YEARS})
