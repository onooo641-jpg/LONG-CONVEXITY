"""SEARCHLUCK (docs/PREREG_SEARCHLUCK_20270102.md): uv run python -W ignore scripts/searchluck_20270102.py [main|old]"""
import sys
import numpy as np
import pandas as pd

OLD = sys.argv[1:] == ["old"]
STARTS, LENS, STOPS = (570, 600, 630, 660, 720, 780, 840, 900), (3, 6, 10, 15, 20, 25, 30), (.075, .1, .125, .175, .25)
TARGETS, CLEAN, REPS = (2, 4, 6, 8, 10, 0), (0., .3, .5, .7), 4000
d = pd.read_parquet("data/processed/nq_1m.parquet")
t = d.ts.dt.tz_convert("America/New_York")
m = (t.dt.hour * 60 + t.dt.minute).to_numpy()
k = (m >= 570) & (m <= 955) & (t.dt.dayofweek < 5).to_numpy()
day, di = np.unique(t[k].dt.strftime("%Y-%m-%d").to_numpy(), return_inverse=True)
M = {}
for c in ("open", "high", "low", "close"):
    a = np.full((len(day), 386), np.nan)
    a[di, m[k] - 570] = d[c].to_numpy()[k]
    M[c] = a
O, H, L, C = (M[c] for c in ("open", "high", "low", "close"))
full = np.nanmax(H, 1) - np.nanmin(L, 1)
med = np.full(len(day), np.nan)
for i in range(20, len(day)):
    med[i] = np.median(full[i - 20:i])
use = (day < "2016-01-01") if OLD else (day >= "2016-01-01")
use &= np.isfinite(med) & np.isfinite(O + H + L + C).all(1)                         # all 386 minutes (correction 1; the first run allowed up to 5 missing)
O, H, L, C, med = O[use], H[use], L[use], C[use], med[use]
assert np.isfinite(O).all() and np.isfinite(H).all() and np.isfinite(L).all() and np.isfinite(C).all()      # nothing is filled in
n = len(med)
A, B, W, name = [], [], [], []
for s in STARTS:
    for w in LENS:
        a, e = s - 570, s - 570 + w
        move = C[:, e - 1] - O[:, a]
        span = H[:, a:e].max(1) - L[:, a:e].min(1)
        score = np.where(span > 0, np.abs(move) / np.where(span > 0, span, 1), 0)
        sign, entry = np.sign(move), O[:, e]
        cm = {1: (np.maximum.accumulate(entry[:, None] - L[:, e:], 1), np.maximum.accumulate(H[:, e:] - entry[:, None], 1)),
              -1: (np.maximum.accumulate(H[:, e:] - entry[:, None], 1), np.maximum.accumulate(entry[:, None] - L[:, e:], 1))}
        T = 386 - e
        for f in STOPS:
            S = f * med
            cost = 7.5e-5 * entry / S
            fs = {x: (cm[x][0] < S[:, None]).sum(1) for x in (1, -1)}        # first minute that touches the stop (T = never)
            for g in TARGETS:
                r = {}
                for x in (1, -1):
                    ft = (cm[x][1] < g * S[:, None]).sum(1) if g else np.full(n, T)
                    hit = fs[x] < T
                    gap = np.where(hit & (fs[x] > 0), x * (O[np.arange(n), e + np.minimum(fs[x], T - 1)] - entry) / S, 0.)
                    r[x] = np.where(hit & (fs[x] <= ft), np.minimum(-1., gap), np.where(ft < T, g, x * (C[:, -1] - entry) / S)) - cost
                for q in CLEAN:
                    ok = (sign != 0) & (score >= q)
                    A.append(np.where(ok, np.where(sign > 0, r[1], r[-1]), 0.)); B.append(np.where(ok, np.where(sign > 0, r[-1], r[1]), 0.)); W.append(ok)
                    name.append((s, w, f, g, q))
A, B, W = (np.array(v, np.float32).T for v in (A, B, W))
N = W.sum(0)
big = N >= 300
A, B, N, name = A[:, big], B[:, big], N[big], [x for x, y in zip(name, big) if y]
def tval(sm, sq):
    mean = sm / N
    return mean / np.sqrt((sq / N - mean ** 2) / N)
real = tval(A.sum(0), (A ** 2).sum(0))
j = name.index((570, 6, .125, 8, .5))
o = np.argsort(-real)
print(f"{'2010-15' if OLD else '2016 on'}: {n} full days, {len(name)} settings with 300 trades or more")
print(f"the bot: {int(N[j])} trades, {A[:, j].sum() / N[j]:+.3f} stops, t {real[j]:.2f}, place {int((real > real[j]).sum()) + 1} of {len(name)}; best real setting {name[o[0]]}, t {real[o[0]]:.2f}")
g, best, own = np.random.default_rng(3335), [], []
mid, half = ((A + B) / 2).sum(0), (A - B) / 2
mid2, half2 = ((A ** 2 + B ** 2) / 2).sum(0), (A ** 2 - B ** 2) / 2
for _ in range(REPS // 400):
    E = g.choice(np.array([-1, 1], np.float32), (400, n))
    z = tval(mid + E @ half, mid2 + E @ half2)
    best += z.max(1).tolist(); own += z[:, j].tolist()
best = np.array(best)
print(f"best of all settings in {len(best)} random histories: typical t {np.median(best):.2f}, 1 in 20 above {np.percentile(best, 95):.2f}, highest {best.max():.2f}")
print(f"share of random histories whose best setting is at least as good as the bot: {np.mean(best >= real[j]):.2%} (the bot's own setting alone {np.mean(np.array(own) >= real[j]):.2%}; as good as the best real setting {np.mean(best >= real[o[0]]):.2%})")
