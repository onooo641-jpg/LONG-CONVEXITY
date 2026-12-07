"""Two Topstep bots (original + W): how often a W order is live while an opposite original order is live, 2024-26.
The shared hedge registry blocks the later of the two in that case.

    uv run python -m scripts.two_bots_overlap_20261207 | tee docs/jx_runs/two_bots_overlap_20261207.txt
"""
import dataclasses as dc, pandas as pd
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders
from bridge.signals import FRIEND_VARIANTS
B=D.load("1m"); B=B[B.ts>=pd.Timestamp("2024-01-01",tz="UTC")].reset_index(drop=True)
a=generate_orders(B, LTFSweepConfig()); w=generate_orders(B, dc.replace(LTFSweepConfig(), **FRIEND_VARIANTS["ltf_sweep#868W"]))
print(len(a), len(w), list(a.columns)[:12])
n=0; days=set()
for _,r in w.iterrows():
    o=a[(a.direction!=r.direction)&(a.valid_from<r.expires_at)&(a.expires_at>r.valid_from)]
    if len(o): n+=1; days.add(r.valid_from.date())
print("W orders overlapping an opposite original order:", n, "days", len(days), "of", B.ts.dt.date.nunique())

# Added 2026-12-07 (Jx: W vs his original as "different strategies"): same-direction overlap and near-identical entries.
same = 0; near = 0
for _, r in w.iterrows():
    o = a[(a.direction == r.direction) & (a.valid_from < r.expires_at) & (a.expires_at > r.valid_from)]
    same += len(o) > 0
    near += ((o.valid_from - r.valid_from).abs() <= pd.Timedelta(minutes=5)).any() if len(o) else False
print(f"W orders live while a SAME-direction original order is live: {same} of {len(w)} ({same / len(w):.0%}); "
      f"placed within 5 min of it: {near} ({near / len(w):.0%})")
