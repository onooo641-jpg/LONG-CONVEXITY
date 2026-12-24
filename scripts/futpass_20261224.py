"""One futures account with Z: fees and days until the first payout, bad-luck year, losing share; histories as scripts/odfut_boot_20261223.py (nothing is chosen).
uv run python -u -m scripts.futpass_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.futfees_20261224 as F

Z, PLAT, SEEN = F.Z, F.PLAT, F.SEEN


def job(j):
    firm, q, n, seed = j
    o = []
    for p in Z.paths(q, n, seed):
        SEEN.clear()
        yr, cash = Z.price(firm, Z.lay(Z.B[("Z", q)], q, p))
        if not SEEN:
            o.append((yr, cash, np.nan, np.inf, np.inf, 0.))
            continue
        s = SEEN[0]
        v = s.to_numpy(float)
        d = np.diff(np.concatenate([[0.], v]))
        up = np.flatnonzero(d > 0)
        buy = -d[np.flatnonzero(d < 0)[0]] if (d < 0).any() else np.nan
        if len(up):
            days = (s.index[up[0]] - s.index[0]).days
            fee = -d[:up[0]][d[:up[0]] < 0].sum() + PLAT[firm] * days / 365.25
            o.append((yr, cash, buy, fee, days, d[up[0]]))
        else:
            o.append((yr, cash, buy, np.inf, np.inf, 0.))
    return (firm, q), np.array(o)


def main():
    Z.load_days()
    days = [d[0] for d in Z.K.G["days"]]
    Z.CAL["16-23"] = [d for d in days if 2016 <= d.year < 2024]
    Z.CAL["24-26"] = [d for d in days if d.year >= 2024 and str(d) < "2026-10-29"]
    _, t = F.FF.build(("friend", "Z", (1300, False)))
    for q in Z.CAL:
        Z.B[("Z", q)] = Z.pool_of(t, q).drop_duplicates("trading_date")
    for m in {id(m): m for m in (F.FF.M, F.EL.M, F.TT.M)}.values():
        F.tap(m)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(f, q, 120, 2) for f in PLAT for q in Z.CAL]))
    k = lambda a, x: np.sort(a)[int(np.ceil(x * len(a))) - 1]
    print("firm, Z | market | average $/yr | bad luck (5%) | losing | cash typical / bad | first fall of the curve | fees until the first payout 50 / 80 / 95 / 99% | days typical / slow (90%) | first payout | never paid")
    for f in PLAT:
        for q in ("24-26", "16-23"):
            a = r[(f, q)]
            print(f"  {f:10s} | {q} | {a[:, 0].mean():,.0f} | {np.percentile(a[:, 0], 5):,.0f} | {np.mean(a[:, 0] < 0):.0%} | {np.median(a[:, 1]):,.0f} / {np.percentile(a[:, 1], 90):,.0f} | {np.nanmedian(a[:, 2]):,.0f} | "
                  + " / ".join(f"{k(a[:, 3], x):,.0f}" for x in (.5, .8, .95, .99)) + f" | {k(a[:, 4], .5):.0f} / {k(a[:, 4], .9):.0f} | {np.median(a[a[:, 5] > 0, 5]):,.0f} | {np.mean(np.isinf(a[:, 3])):.0%}")


if __name__ == "__main__":
    main()
