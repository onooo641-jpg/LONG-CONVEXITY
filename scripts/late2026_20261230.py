"""Description only: the plan started in each week of September to December 2026, status on 28 December (same data as plan2026b).
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -u -W ignore -m scripts.late2026_20261230 <PAST_PRICES.txt>"""
import datetime as dt

import scripts.plan2026b_20261229 as B

Y, T, N = B.Y, B.T, B.N
Y.K10.V = Y.K10.setup()
B.extend(N.load())
for w, q in Y.real_paths(2026):
    if w.month >= 8:
        left = (dt.date(2026, 12, 28) - w).days
        v, d, k = T.money(T.one(T.C.FP, None, None, 0, q), 154.5)
        got = len(k) > 0 and d[k[0]] <= left
        print(w, "| days so far", left, "| payout", bool(got), "| so far", round(float(v[d <= left].sum())), "| first payout day", round(float(d[k[0]])) if got else "-", "| money lines", [(round(float(a)), round(float(b))) for a, b in zip(d, v) if a <= left][:8])
