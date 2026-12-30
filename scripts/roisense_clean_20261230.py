"""ROISENSE, second part: is the clean-morning filter luck? Full measured trades after costs, 2016 to October 2026
COSTLIM=1 OMP_NUM_THREADS=1 uv run python -W ignore -m scripts.roisense_clean_20261230"""
import numpy as np

import scripts.nexttry2_20261230 as B

B.ready()
P = B.N._P
t = {k: np.array(v, float) for k, v in P["t"]["full"].items()}
yr, clean = np.array([d.year for d in P["real"].day]), np.array(P["eff"], float) >= .5
R, m = (t["pts"] - P["FRAC"] * t["px"]) / t["S"], yr >= 2016
R, yr, clean = R[m], yr[m], clean[m]
win = t["pts"][m] > 0
d = R[clean].mean() - R[~clean].mean()
rng = np.random.default_rng(1)
null = np.empty(20000)
for i in range(len(null)):                                                  # shuffle the label within each year
    c = np.empty(len(R), bool)
    for y in range(2016, 2027):
        k = np.flatnonzero(yr == y)
        c[k] = rng.permutation(clean[k])
    null[i] = R[c].mean() - R[~c].mean()
p = (np.sum(null >= d) + 1) / (len(null) + 1)
print(f"clean {clean.sum()} trades, {win[clean].mean():.1%} win, {R[clean].mean():+.3f} stops | messy {(~clean).sum()}, {win[~clean].mean():.1%}, {R[~clean].mean():+.3f} | difference {d:+.3f}")
print(f"labels shuffled within each year, 20,000 times: as good or better in {np.sum(null >= d)}, p {p:.5f}; best of 14 ideas {1 - (1 - p) ** 14:.4f}, best of 210 {1 - (1 - p) ** 210:.3f}")
for a, b in ((2016, 2023), (2024, 2026)):
    k = (yr >= a) & (yr <= b)
    s = np.sqrt(R[k & clean].var(ddof=1) / (k & clean).sum() + R[k & ~clean].var(ddof=1) / (k & ~clean).sum())
    print(f"{a}-{b}: difference {R[k & clean].mean() - R[k & ~clean].mean():+.3f}, t {(R[k & clean].mean() - R[k & ~clean].mean()) / s:.2f} | clean alone {R[k & clean].mean():+.3f}, t {R[k & clean].mean() / (R[k & clean].std(ddof=1) / (k & clean).sum() ** .5):.2f}")
print("by year, clean / messy in stops a trade: " + ", ".join(f"{y} {R[(yr == y) & clean].mean():+.2f} / {R[(yr == y) & ~clean].mean():+.2f}" for y in range(2016, 2027)))
print("years in which clean was better:", sum(R[(yr == y) & clean].mean() > R[(yr == y) & ~clean].mean() for y in range(2016, 2027)), "of 11")
