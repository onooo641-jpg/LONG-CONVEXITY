"""What other targets would have earned on the bot's own clean mornings (description for Jx's question, no settings search: targets stay closed).
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.targets_20270101"""
import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

G = Q.G = Q.A.G = init()
Q.N = Q.A.N = G.N
Q.A.T, Q.A.C = G.T, G.C
b = Q.prepare()
yr = np.array([int(str(x)[:4]) for x in Q.N._P["real"].day])
clean = (b[:, 6] > 0) & (yr >= 2016)
cost = Q.N._P["FRAC"] * b[:, 1] / b[:, 0]
KS = (4, 5, 6, 7, 8, 10, 12, 16, 99)
R, W = {}, {}
for k in KS:
    r = np.full(len(b), np.nan)
    for n in np.flatnonzero(clean):
        o, h, l, c = Q.BARS[:, Q.IX[n]]
        S, (d, _) = .125 * Q.RNG[n], Q.signal(o, h, l, c, 6)
        if not np.isfinite(d * o[6]) or not d or not np.isfinite(o[5] + o[7]):
            continue
        r[n] = Q.leg(o, h, l, c, 6, d, S, k * S, Q.SLIP[n])[0] / S
    R[k] = r - cost
ok = np.isfinite(R[8])
print("check: 8 stops equal to the simulators' own rows, largest difference", f"{np.abs(R[8] + cost - b[:, 2] / b[:, 0])[ok].max():.6f}")
for p, m in (("2016-23", ok & (yr < 2024)), ("2024-26", ok & (yr >= 2024))):
    print(f"\nclean mornings {p}, {m.sum()} trades, stops after costs")
    for k in KS:
        x = R[k][m]
        df = x - R[8][m]
        t = df.mean() / (df.std() / len(df) ** .5) if k != 8 else 0
        print(f"  target {'none' if k == 99 else k:>4}: average trade {x.mean():+.3f} = {x.mean() / R[8][m].mean():4.0%} of today's, winners {(x > 0).mean():.1%}, average win {x[x > 0].mean():.2f}, against 8: t {t:+.1f}")
