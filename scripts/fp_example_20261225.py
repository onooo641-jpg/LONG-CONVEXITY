"""FundingPips $10K, first year when the second try is the one that pays ($77 + $77, no reset price): typical figures and the most typical history, month by month.
uv run python -u -m scripts.fp_example_20261225"""
from dataclasses import replace

import numpy as np

import scripts.cfdstate_20261225 as C

N = C.N
_, now = C.runner()
a = replace(now[C.FP], rs=0)
for q in N.POOLS:
    H = []
    for s in range(1001, 1005):
        for p in N.paths(q, s):
            ev, req, lo = N.run(p, a)
            x = [((t - lo) / N.DAY, v) for t, v in ev]
            pay = [k for k in x if k[1] > 0]
            y1 = [k for k in x if k[0] < 365]
            m = [(sum(v for d, v in y1 if v < 0 and int(d // 30.42) == k), sum(v for d, v in y1 if v > 0 and int(d // 30.42) == k)) for k in range(12)]
            H.append(dict(first=pay[0][0] if pay else np.inf, amt=pay[0][1] if pay else 0, tries=sum(v < 0 for d, v in x if not pay or d < pay[0][0]), y1=sum(v for _, v in y1), fees=-sum(v for _, v in y1 if v < 0),
                          npay=sum(v > 0 for _, v in y1), m=m))
    T = [h for h in H if h["tries"] == 2 and h["first"] < np.inf]
    md = lambda k, X=T, f=.5: float(np.quantile([h[k] for h in X], f))
    print(f"\n{q}: {len(H)} histories; share by tries before the first payout: " + ", ".join(f"{k}: {np.mean([h['tries'] == k for h in H]):.0%}" for k in range(1, 6)))
    print(f"  two tries ({len(T)}): first payout day {md('first'):.0f} (half of them {md('first', f=.25):.0f} to {md('first', f=.75):.0f}), ${md('amt'):.0f} (half {md('amt', f=.25):.0f} to {md('amt', f=.75):.0f}); first year profit {md('y1'):.0f} "
          f"(half {md('y1', f=.25):.0f} to {md('y1', f=.75):.0f}; 1 in 10 under {md('y1', f=.1):.0f}), all fees {md('fees'):.0f}, payouts {md('npay'):.0f}, down after year 1 {np.mean([h['y1'] < 0 for h in T]):.1%}")
    ks = ("first", "amt", "y1", "fees", "npay")
    sd = {k: np.std([h[k] for h in T]) for k in ks}
    e = min(T, key=lambda h: sum(((h[k] - md(k)) / sd[k]) ** 2 for k in ks))
    print(f"  example: first payout day {e['first']:.0f}, ${e['amt']:.0f}, year {e['y1']:.0f}, fees {e['fees']:.0f}, payouts {e['npay']}")
    c = 0
    for k, (f, v) in enumerate(e["m"], 1):
        c += f + v
        print(f"    month {k:2d}: fees {f:6.0f}  payouts {v:7.0f}  total {c:7.0f}")
