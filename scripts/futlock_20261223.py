# ruff: noqa: I001
"""CFDBIG3 Part 1 FUTLOCK (docs/PREREG_CFDBIG3_20261223.md): account-level early close for Z and W at the futures firms.

uv run python -u -m scripts.futlock_20261223 [Z|W ...]
"""
import dataclasses
import multiprocessing as mp
import pickle
import sys
from pathlib import Path

ARGS = list(sys.argv[1:])                                       # some imports below reset sys.argv

import numpy as np
import pandas as pd

import scripts.odfut_boot_20261223 as D
import backtest.recycle as RC

FF, O = D.FF, D.O
CACHE = Path("data/cache/futlock_books.pkl")
FIRMS = ("Lucid", "Topstep", "DayTraders $105", "Elevate X", "TTP Prime")
ES, FS = (None, 900., 1000., 1200., 1500., 2000.), (None, 750., 1000., 1500., 2000.)
CELLS = [(e, f, k) for e in ES for f in FS for k in ((0, 1) if e is None else (1,))]
LIMIT = {"Lucid": 1200., "DayTraders $105": 1250., "Elevate X": O.EL.DLL}


def safe_mfe(t, bars, limit):
    """Best open profit in USD before the first bar whose worst open loss reaches `limit` (or the exit bar of a stopped trade)."""
    ts = bars.ts_event if "ts_event" in bars else bars.index
    ts = pd.DatetimeIndex(ts).as_unit("ns").asi8
    h, lo = bars.high.to_numpy(float), bars.low.to_numpy(float)
    i0, i1 = (np.searchsorted(ts, pd.DatetimeIndex(t[c]).as_unit("ns").asi8) for c in ("entry_ts", "exit_ts"))
    out = []
    for a, b, d, px, n, g in zip(i0, i1, t.direction, t.entry_fill, t.contracts, t.gross_pnl):
        fa = (h[a:b] - px) * d if d > 0 else (px - lo[a:b])         # exit bar excluded, entry bar's best price not trusted
        ad = (px - lo[a:b]) if d > 0 else (h[a:b] - px)
        fa = fa[1:]
        ad = ad[1:]
        if limit:
            x = np.argmax(2 * n * ad >= limit) if len(ad) and (2 * n * ad >= limit).any() else len(ad)
            fa = fa[:x]
        out.append(max(2 * n * fa.max() if len(fa) else 0.0, g, 0.0))
    return np.array(out)


def patch():
    """recycle() with the early close: trades carry `safe` (best open profit) and `lk` = (E, F, lock) in attrs-free globals."""
    src = Path(RC.__file__).read_text()
    a = "        day = float(pnl) * scale * (funded_scale if funded else 1.0)\n"
    assert src.count(a) == 1
    b = a + '''        if LK is not None and "safe" in trades.columns:
            _e, _f, _k = LK
            _q = scale * (funded_scale if funded else 1.0)
            _best = float(trades["safe"].to_numpy()[at]) * _q
            _cost = float(trades["lkcost"].to_numpy()[at]) * _q
            _w = _f if funded else _e
            if not funded and _k:
                _need = (rules.phase2_target if account.phase == 2 else rules.profit_target) - account.balance
                _cc = rules.combine_consistency
                if _need > 0 and (_cc is None or max(account.best_day, _need) <= _cc * (account.balance + _need)):
                    _w = _need if _w is None else min(_w, _need)
            if _w is not None and _w > 0 and _best >= _w + _cost:
                day = _w
'''
    ns = {"__name__": "backtest.recycle", "__file__": RC.__file__, "LK": None}
    exec(compile(src.replace(a, b), "recycle_lock", "exec"), RC.__dict__)
    RC.LK = None
    return ns


def books():
    bars = None
    if CACHE.exists():
        B = pickle.loads(CACHE.read_bytes())
        for t in B.values():
            if "safe1000" not in t:
                bars = FF.C875._bars() if bars is None else bars
                t["safe1000"] = safe_mfe(t, bars, 1000.)
        CACHE.write_bytes(pickle.dumps(B))
        return B
    bars = FF.C875._bars()
    B = {}
    with mp.get_context("fork").Pool(2) as p:
        for (_, s, _), t in p.map(FF.build, [("friend", s, (1300, False)) for s in ("W", "Z")]):
            t = t[t.contracts > 0].drop_duplicates("trading_date").reset_index(drop=True)
            for L in (None, 1000., 1200., 1250.):
                t[f"safe{L or 0:.0f}"] = safe_mfe(t, bars, L)
            t["lkcost"] = (t.gross_pnl - t.net_pnl) + 1.0 * t.contracts      # commission and one tick each way
            B[s] = t
    CACHE.write_bytes(pickle.dumps(B))
    return B


def one(j):
    firm, s, c, q, n, seed = j
    RC.LK = c
    t = D.B[(s, q)]
    L = LIMIT.get(firm)
    t = t.assign(safe=t[f"safe{L or 0:.0f}"])
    return j, np.array([D.price(firm, D.lay(t, q, p)) for p in D.paths(q, n, seed)])


def main():
    who = [x for x in ARGS if x in ("Z", "W")] or ["Z", "W"]
    firms = [f for f in FIRMS if f in ARGS] or FIRMS
    old = {id(m): m for m in list(sys.modules.values()) if getattr(m, "recycle", None) is RC.recycle and m is not RC}
    patch()
    for m in old.values():
        m.recycle = RC.recycle
    D.load_days()
    days = [d[0] for d in D.K.G["days"]]
    D.CAL["16-23"] = [d for d in days if 2016 <= d.year < 2024]
    D.CAL["24-26"] = [d for d in days if d.year >= 2024 and str(d) < "2026-10-29"]
    for s, t in books().items():
        for q in ("16-23", "24-26"):
            D.B[(s, q)] = D.pool_of(t, q)
    base = (None, None, 0)
    st = D.st
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(one, [(f, s, c, "16-23", 40, 1) for f in firms for s in who for c in CELLS]))
        ch = {(f, s): max(CELLS, key=lambda c: r[(f, s, c, "16-23", 40, 1)][:, 0].mean()) for f in firms for s in who}
        jobs = set()
        for (f, s), c in ch.items():
            near = {(x, c[1], 1) for i, x in enumerate(ES) if abs(i - ES.index(c[0])) == 1} | {(c[0], x, c[2]) for i, x in enumerate(FS) if abs(i - FS.index(c[1])) == 1}
            jobs |= {(f, s, x, "24-26", 120, 2) for x in near | {c, base}} | {(f, s, x, "16-23", 120, 2) for x in (c, base)}
            r[(f, s, "near")] = near
        r.update(p.imap_unordered(one, jobs))
    for (f, s), c in ch.items():
        g = lambda c, q: r[(f, s, c, q, 120, 2)]
        m = lambda c, q: g(c, q)[:, 0].mean()
        near = {x: m(x, "24-26") for x in r[(f, s, "near")]}
        ok = all(m(c, q) >= 1.15 * max(m(base, q), 1) for q in ("16-23", "24-26")) and min(near.values()) > m(base, "24-26") and np.median(g(c, "24-26")[:, 1]) <= 1.1 * np.median(g(base, "24-26")[:, 1])
        print(f"{f:16s} {s} chosen E/F/lock {c}: 16-23 {st(g(base, '16-23'))} -> {st(g(c, '16-23'))} | 24-26 {st(g(base, '24-26'))} -> {st(g(c, '24-26'))} | neighbours 24-26 {[round(v) for v in near.values()]} -> {'ADOPT' if ok else 'no'}", flush=True)
        print("   16-23 cells: " + "; ".join(f"{x[0]}/{x[1]}/{x[2]} {r[(f, s, x, '16-23', 40, 1)][:, 0].mean():,.0f}" for x in CELLS))


if __name__ == "__main__":
    main()
