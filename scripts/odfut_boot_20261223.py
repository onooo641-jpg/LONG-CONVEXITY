# ruff: noqa: I001
"""CFDBIG2 Addendum B: the opening bot vs W and Z at the futures firms, one account, resampled histories.

uv run python -u -m scripts.odfut_boot_20261223
"""
import inspect
import multiprocessing as mp
import textwrap
import time

import numpy as np
import pandas as pd

import scripts.odfut_check_20261223 as K
import scripts.odfut_20261223 as O

FF = O.FF
FIRMS = ("Lucid", "Topstep", "DayTraders $105", "Elevate X", "TTP Prime")
CELLS = [(r, 4, t) for r in (600, 900, 1150) for t in (750.0, 1000.0, 1200.0, 1500.0, None)]
B, CAL = {}, {}


def load_days():
    s = inspect.getsource(K.main)
    exec(textwrap.dedent(s[s.index("    b = pd.read_parquet"):s.index("    jobs = []")]), K.__dict__)


def ticks(risk, k, tp, worse=.75):
    r = pd.read_pickle("data/cache/cfdboot_prep.pkl")["real"].reset_index(drop=True)
    r = r.assign(mfe=np.load("data/cache/cfdbig_mfe.npy") - 1.0)
    r = r[pd.to_datetime(r.day) >= "2024-01-01"]
    out = []
    for q in r.itertuples():
        n = min(int(risk // (2 * q.S)), 40)
        if n < 1:
            continue
        T = min(k * q.S, np.inf if tp is None else (tp + 1.24 * n) / (2 * n))
        win = q.mfe >= T + worse                                  # the target order rests at the real fill + T
        pts = T if win else q.pts - worse - .5
        a, b = (pd.Timestamp(x).tz_localize("UTC") for x in (q.ent, q.ex))
        out.append((a, b, 2 * n * pts, 2 * n * pts - 1.24 * n, n, 2 * n * min(max(q.mae, 0) + worse, q.S), 2 * n * max(min(q.mfe, T), 0), a.tz_convert("America/New_York").date()))
    return pd.DataFrame(out, columns=["entry_ts", "exit_ts", "gross_pnl", "net_pnl", "contracts", "mae_usd", "mfe_usd", "trading_date"])


def pool_of(t, q):
    d = pd.to_datetime(t.trading_date.astype(str))
    return t[(d >= "2016-01-01") & (d < "2024-01-01")] if q == "16-23" else t[(d >= "2024-01-01") & (d < "2026-10-29")]


def paths(q, n, seed):
    src = CAL[q]
    rng = np.random.default_rng(seed)
    m = len(CAL["24-26"])
    out = []
    for _ in range(n):
        st = rng.integers(0, len(src) - 5, m // 5 + 1)
        out.append(np.concatenate([np.arange(s, s + 5) for s in st])[:m])
    return out


def lay(t, q, p):
    """The book's trades of the resampled source days, moved onto the 2024-26 calendar (same clock times)."""
    pos = {d: i for i, d in enumerate(t.trading_date)}
    src, cal = CAL[q], CAL["24-26"]
    idx, tgt = [], []
    for j, i in enumerate(p):
        if src[i] in pos:
            idx.append(pos[src[i]])
            tgt.append(cal[j])
    x = t.iloc[idx].reset_index(drop=True)
    sh = pd.to_timedelta([(b - a).days for a, b in zip(x.trading_date, tgt)], unit="D")
    return x.assign(entry_ts=x.entry_ts + sh, exit_ts=x.exit_ts + sh, trading_date=tgt)


def price(firm, t):
    if firm == "Elevate X":
        return O.EL.price([t], "HOLDOUT", 1, O.EL.STD)
    if firm == "TTP Prime":
        FF._B[("OD", 0, False)] = t
        return O.TT.price("OD", 0, False, "HOLDOUT", 1)
    return FF.price(firm, [t], "HOLDOUT")


def job(j):
    firm, book, q, n, seed = j
    return j, np.array([price(firm, lay(B[(book, q)], q, p)) for p in paths(q, n, seed)])


def st(v):
    return f"{v[:, 0].mean():>7,.0f} (lose {np.mean(v[:, 0] < 0):>4.0%}, cash {np.median(v[:, 1]):>6,.0f})"


def main():
    load_days()
    days = [d[0] for d in K.G["days"]]
    CAL["16-23"] = [d for d in days if 2016 <= d.year < 2024]
    CAL["24-26"] = [d for d in days if d.year >= 2024 and str(d) < "2026-10-29"]
    with mp.get_context("fork").Pool(4) as p:
        for c, t in zip(CELLS, p.starmap(K.own, [(*c, 0, .5) for c in CELLS])):
            for q in ("16-23", "24-26"):
                B[(c, q)] = pool_of(t, q)
        for (_, s, _), t in p.map(FF.build, [("friend", s, (1300, False)) for s in ("W", "Z")]):
            for q in ("16-23", "24-26"):
                B[(s, q)] = pool_of(t, q).drop_duplicates("trading_date")
    for c in CELLS:
        B[((*c, "ticks"), "24-26")] = ticks(*c)
    t0 = time.time()
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(job, [(f, c, "16-23", 40, 1) for f in FIRMS for c in CELLS]))
        ch = {f: max(CELLS, key=lambda c: r[(f, c, "16-23", 40, 1)][:, 0].mean()) for f in FIRMS}
        r.update(p.imap_unordered(job, [(f, b, q, 120, 2) for f in FIRMS for b in (ch[f], "W", "Z") for q in ("16-23", "24-26")] + [(f, (*ch[f], "ticks"), "24-26", 120, 2) for f in FIRMS]))
        r.update(p.imap_unordered(job, [(f, c, "24-26", 40, 3) for f in FIRMS for c in CELLS]))
    print("one account, net $/yr on resampled histories; W and Z at $1,300")
    for f in FIRMS:
        print(f"\n{f}: chosen on 2016-23: risk ${ch[f][0]}, daily take-profit {ch[f][2]}")
        for b in (ch[f], "W", "Z"):
            print(f"  {'opening bot' if b not in ('W', 'Z') else b:12s} 2016-23 {st(r[(f, b, '16-23', 120, 2)])} | 2024-26 {st(r[(f, b, '24-26', 120, 2)])}")
        print(f"  {'real ticks':12s} {'':43s} | 2024-26 {st(r[(f, (*ch[f], 'ticks'), '24-26', 120, 2)])}")
        print("  all cells 2016-23 / 2024-26: " + "; ".join(f"{c[0]}/{'none' if c[2] is None else int(c[2])}: {r[(f, c, '16-23', 40, 1)][:, 0].mean():,.0f}/{r[(f, c, '24-26', 40, 3)][:, 0].mean():,.0f}" for c in CELLS))
    print("seconds", round(time.time() - t0))


if __name__ == "__main__":
    main()
