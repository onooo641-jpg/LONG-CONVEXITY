"""CFDLUCK (docs/PREREG_CFDLUCK_20261224.md): luck, trade edge, direction signal and account structure.
CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdluck_20261224"""
import multiprocessing as mp
import os
import pickle

import numpy as np
import pandas as pd

import scripts.allfirms_20261223 as A

C, G, Q = A.C, A.G, A.Q
FP = C.FP
CACHE = "data/cache/cfdluck_trades.pkl"
ACC = ["FundingPips 1-Step Flex 100K", "FTMO 2-Step Swing 100K", "Blueberry Flex 1-Step 100K", "Blueberry Prime 2-Step 100K", "FXIFY Pay Later 200K", "BrightFunded Bright 100K"]
POOL = {"16-23": ("2016", "2024"), "24-26": ("2024", "2027")}


def trades():
    if not os.path.exists(CACHE):
        pickle.dump(FP.load(), open(CACHE, "wb"))
    t, b, o = pickle.load(open(CACHE, "rb"))
    k = sorted(set(t.day) & set(b.day) & set(o.day))
    return [x[x.day.isin(k)].drop_duplicates("day").sort_values("day").reset_index(drop=True) for x in (t, b, o)]


def rr(d):
    return ((d.pts - FP.FRAC * d.px) / d.S).to_numpy()


def job(j):
    n, q, arm = j
    G["real"], G["nz"], G["skip"], G["paths"] = ARMS[arm]
    A.NZ = G["nz"]
    _, v, _ = A.job((n, q, 0.))
    return j, v


def main():
    t, b, o = trades()
    print(f"{len(t)} days with a trade in all three lists, {t.day.min()} to {t.day.max()}")
    print("\nA. The trades alone, result / risk after costs")
    rng = np.random.default_rng(1)
    yr = np.array([str(d)[:4] for d in t.day])
    R = {"bot": rr(t), "bot on bars": rr(b), "opposite direction": rr(o)}
    for q, (lo, hi) in POOL.items():
        m = (yr >= lo) & (yr < hi)
        print(f" {q}: {m.sum()} trades")
        for n, r in R.items():
            x = r[m]
            y = np.sort(x)[:-20]
            print(f"   {n:20s} average {x.mean():+.3f}  t {x.mean() / x.std(ddof=1) * len(x) ** .5:+.2f}  winners {np.mean(x > 0):.0%}  without the 20 best {y.mean():+.3f}")
        x, z = R["bot on bars"][m], R["opposite direction"][m]
        c = np.array([np.where(rng.random(m.sum()) < .5, x, z).mean() for _ in range(10000)])
        print(f"   coin flip            average {c.mean():+.3f}; a coin does as well as the bot (bars) in {np.mean(c >= x.mean()):.1%} of 10,000 histories")
    print("   by year, bot: " + "  ".join(f"{y} {R['bot'][yr == y].mean():+.2f}" for y in sorted(set(yr)) if y >= "2016"))
    print("   by year, coin (middle of both directions): " + "  ".join(f"{y} {(R['bot on bars'][yr == y].mean() + R['opposite direction'][yr == y].mean()) / 2:+.2f}" for y in sorted(set(yr)) if y >= "2016"))

    C.setup()
    Q.reset_engine()
    A.BK = A.book()
    sk = dict(zip(G["real"].day, G["skip"]))
    x = lambda d: d.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    skip = np.array([sk.get(d, False) for d in t.day])
    nz = lambda d: np.zeros(len(d), bool)                      # no news-minute zeroing in any arm, so the arms differ only in the trades
    global ARMS
    ARMS = {}
    for arm in ("real", "coin", "zero", "bot", "half"):
        if arm == "coin":
            d = pd.concat([b, o], ignore_index=True)
        elif arm in ("zero", "half"):
            d = b.copy()
            for q, (lo, hi) in POOL.items():
                m = (yr >= lo) & (yr < hi)
                g, c, S = d.pts[m].to_numpy(), FP.FRAC * d.px[m].to_numpy(), d.S[m].to_numpy()
                w = g > 0
                goal = 0. if arm == "zero" else R["bot"][m].sum() / 2
                f = (goal + (c / S).sum() - (g[~w] / S[~w]).sum()) / (g[w] / S[w]).sum()
                d.loc[m, "pts"] = np.where(w, g * f, g)
                d.loc[m, "mfe"] = np.where(w, np.maximum(d.mfe[m] * f, g * f), d.mfe[m])
                print(f"   {arm} edge {q}: winners x {f:.3f}, average after costs {rr(d)[m].mean():+.4f}")
        else:
            d = {"real": b, "bot": t}[arm].copy()
        G["real"], G["nz"], G["skip"] = d, nz(d), np.concatenate([skip] * (len(d) // len(t)))
        G["real"] = d if arm != "coin" else b
        C.lay_paths()
        G["real"] = d
        if arm == "coin":
            cr = np.random.default_rng(7)
            G["paths"] = {q: [(i + len(b) * (cr.random(len(i)) < .5), s) for i, s in v] for q, v in G["paths"].items()}
        ARMS[arm] = (d, G["nz"], G["skip"], G["paths"])
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(n, q, a) for n in ACC for q in POOL for a in ARMS]))
    print("\nB. The accounts: average $/yr (share of histories that lose money), quoted spreads")
    for q in POOL:
        print(f" {q} | zero edge | coin decides direction | bot (bars) | bot (as published, ticks from 2024) | half the bot's edge")
        s = np.zeros(5)
        for n in ACC:
            v = [r[(n, q, a)][:, 0] for a in ("zero", "coin", "real", "bot", "half")]
            s += [a.mean() for a in v]
            print(f"  {n:30s} | " + " | ".join(f"{a.mean():>7,.0f} ({np.mean(a < 0):.0%})" for a in v))
        print(f"  {'total':30s} | " + " | ".join(f"{a:,.0f}" for a in s))


if __name__ == "__main__":
    main()
