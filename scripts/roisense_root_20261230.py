"""ROISENSE part 3 (docs/PREREG_ROISENSE_20261230.md): does the market itself continue after a clean open? Description, before costs
uv run python -W ignore -m scripts.roisense_root_20261230"""
import multiprocessing as mp
import pickle

import numpy as np
import pandas as pd

from ict import data as D

PER = (("2010-15", 2010, 2015), ("2016-23", 2016, 2023), ("2024-26", 2024, 2026))


def days(mk):
    b = D.load("1m") if mk == "NQ" else D.add_time_columns(D.load_raw(f"{mk}_v_0_1m_*.parquet"))
    b = b.drop_duplicates("ts").sort_values("ts")
    m, day = b.minutes_from_midnight.to_numpy(), pd.to_datetime(b.ny_date).to_numpy().astype("datetime64[D]")
    k = (m >= 570) & (m <= 955)
    dd, i = np.unique(day[k], return_inverse=True)
    a = np.full((4, len(dd), 386), np.nan)
    a[:, i, m[k] - 570] = b.loc[k, ["open", "high", "low", "close"]].to_numpy(float).T
    o, h, l, c = a
    mv, rg = c[:, 5] - o[:, 0], np.nanmax(h[:, :6], 1) - np.nanmin(l[:, :6], 1)
    ok = np.isfinite(mv + o[:, 6] + c[:, 385]) & (mv != 0) & (rg > 0)
    fwd = np.sign(mv) * (c[:, 385] / o[:, 6] - 1) * 1e4
    return mk, pd.DataFrame(dict(day=dd, yr=pd.to_datetime(dd).year, clean=np.abs(mv) / rg >= .5, fwd=fwd, up=mv > 0))[ok]


def t(x):
    return x.mean() / (x.std(ddof=1) / len(x) ** .5)


if __name__ == "__main__":
    with mp.get_context("fork").Pool(2) as P:
        T = dict(P.imap_unordered(days, ["NQ", "ES", "YM", "RTY"], chunksize=1))
    for mk in ("NQ", "ES", "YM", "RTY"):
        d = T[mk]
        for n, lo, hi in PER:
            x = d[(d.yr >= lo) & (d.yr <= hi)]
            if len(x) < 200:
                continue
            c, u = x.fwd[x.clean].to_numpy(), x.fwd[~x.clean].to_numpy()
            print(f"{mk:3s} {n}: clean {len(c):4d} mornings {c.mean():+5.1f} bp (t {t(c):+.2f}, went on {np.mean(c > 0):.0%}) | messy {len(u):4d} {u.mean():+5.1f} bp (t {t(u):+.2f}, went on {np.mean(u > 0):.0%}) | up / down clean opens {x.fwd[x.clean & x.up].mean():+.1f} / {x.fwd[x.clean & ~x.up].mean():+.1f}")
    a, b, o = pickle.load(open("data/cache/cfdluck_trades.pkl", "rb"))
    k = T["NQ"].assign(day=pd.to_datetime(T["NQ"].day).dt.date).set_index("day").clean
    for n, x in (("bot's direction", b), ("turned around", o)):
        x = x.assign(clean=[bool(k.get(pd.Timestamp(d).date(), False)) for d in x.day], yr=[pd.Timestamp(d).year for d in x.day], r=(x.pts - .000075 * x.px) / x.S)
        print(f"{n:16s} clean mornings, stop and target as in the bot: " + ", ".join(f"{q} {x.r[x.clean & (x.yr >= lo) & (x.yr <= hi)].mean():+.3f} stops (t {t(x.r[x.clean & (x.yr >= lo) & (x.yr <= hi)]):+.2f}, {int((x.clean & (x.yr >= lo) & (x.yr <= hi)).sum())})" for q, lo, hi in PER[1:]))
