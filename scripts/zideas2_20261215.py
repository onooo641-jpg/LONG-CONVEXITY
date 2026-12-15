# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""ZIDEAS2 Stage 1: 15 more Z variants on one LucidFlex 50K (docs/PREREG_ZIDEAS2_20261215.md).

Reuses scripts/zideas_20261215.py (book builder, job, first-fill merge); only the variant list differs.

    uv run python -m scripts.zideas2_20261215 | tee docs/jx_runs/zideas2_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI

C850 = ZI.C850
WINS = ZI.WINS
NY = ZI.NY
LDN = {"session_start": 3 * 60, "session_end": 8 * 60, "entry_deadline": 8 * 60 + 20, "exit_minute": 9 * 60 + 25}
TICK_USD = 0.5  # one MNQ tick per micro contract

ZI.BOOKS.update({"LDN": ("NQ", LDN, None, None)})
BUILD = ["Z", "ES", "YM", "LDN"]

VARIANTS = ["base", "I1 INVERSE", "H1 ES ONLY", "H2 YM ONLY", "H3 +LDN", "H4 LDN ONLY", "J1 TREND", "J2 COUNTER",
            "J3 ONMOVE", "J4 ONFADE", "K1 WEEKPAUSE", "K2 NR7", "L1 OPEX", "L2 NFPPROXY", "N1 ES->Z", "N2 Z->ES"]


def facts():
    b = ZI._bars("NQ")
    et = b["ts"].dt.tz_convert(NY)
    mins = et.dt.hour * 60 + et.dt.minute
    rth = b[(mins >= 570) & (mins < 960)].assign(d=et.dt.date)
    g = rth.groupby("d").agg(hi=("high", "max"), lo=("low", "min"), op=("open", "first"), cl=("close", "last"))
    rng = g["hi"] - g["lo"]
    pcl = g["cl"].shift(1)
    sma = g["cl"].shift(1).rolling(20).mean()
    prng = rng.shift(1)
    nr7 = prng <= prng.rolling(7).min()
    return pd.DataFrame({"trend": np.sign(pcl - sma), "onmove": np.sign(g["op"] - pcl), "nr7": nr7})


def inverse(t):
    g = t["gross_pnl"].to_numpy()
    n = t["contracts"].to_numpy()
    ig = -g - np.where(g > 0, TICK_USD * n, 0.0)  # inverse loses where Z won; it exits on a stop: 1 tick slippage
    return t.assign(direction=-t["direction"], gross_pnl=ig, net_pnl=ig, mae_usd=t["mfe_usd"], mfe_usd=t["mae_usd"])


def week_pause(t, k=2):
    zc = C850.recost(t, "A")
    wk = pd.to_datetime(zc["trading_date"]).dt.strftime("%G-%V")
    ok = []
    for i, r in zc.iterrows():
        same = (wk == wk[i]) & (zc["exit_ts"] < r["entry_ts"]) & (zc["net_pnl"] < 0)
        ok.append(int(same.sum()) < k)
    return np.array(ok)


def nth_friday(d, n):
    d = pd.Timestamp(d)
    return d.weekday() == 4 and (d.day - 1) // 7 == n - 1


def make2(v, late):
    Z = ZI._B[("Z", late)]
    fx = ZI._X["f2"]
    d = Z["trading_date"]
    dirn = Z["direction"].to_numpy()
    spec = dict(e=Z, f=None, size=None, gate=None, live=True)
    keep = None
    if v == "I1 INVERSE":
        spec["e"] = inverse(Z)
    elif v == "H1 ES ONLY":
        spec["e"] = ZI._B[("ES", late)]
    elif v == "H2 YM ONLY":
        spec["e"] = ZI._B[("YM", late)]
    elif v == "H3 +LDN":
        spec["e"] = ZI.first_fill(Z, ZI._B[("LDN", late)])
    elif v == "H4 LDN ONLY":
        spec["e"] = ZI._B[("LDN", late)]
    elif v in ("J1 TREND", "J2 COUNTER"):
        s = d.map(fx["trend"]).fillna(0).to_numpy()
        keep = (dirn == s) if v == "J1 TREND" else (dirn == -s)
    elif v in ("J3 ONMOVE", "J4 ONFADE"):
        s = d.map(fx["onmove"]).fillna(0).to_numpy()
        keep = (dirn == s) if v == "J3 ONMOVE" else (dirn == -s)
    elif v == "K1 WEEKPAUSE":
        keep = ZI._X[("wp", late)]
    elif v == "K2 NR7":
        keep = ~d.map(fx["nr7"]).fillna(False).astype(bool).to_numpy()
    elif v == "L1 OPEX":
        keep = ~np.array([nth_friday(x, 3) for x in d])
    elif v == "L2 NFPPROXY":
        keep = ~np.array([nth_friday(x, 1) for x in d])
    elif v == "N1 ES->Z":
        spec["e"], spec["f"] = ZI._B[("ES", late)], Z
    elif v == "N2 Z->ES":
        spec["f"] = ZI._B[("ES", late)]
    if keep is not None:
        spec["e"] = Z[keep].reset_index(drop=True)
    return spec


def main() -> int:
    assert ZI.M.capped is ZI.PC.capped_mae, "DLL on open loss must be active"
    keys = [(b, lt) for b in BUILD for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        ZI._B.update(pool.map(ZI.build, keys, chunksize=1))
    ZI._X["f2"] = facts()
    for lt in (False, True):
        ZI._X[("wp", lt)] = week_pause(ZI._B[("Z", lt)])
    ZI.make = make2
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(ZI.job, jobs, chunksize=2))
    V = {(v, w): (min(R[(v, False, w)][0], R[(v, True, w)][0]), max(R[(v, False, w)][1], R[(v, True, w)][1]),
                  R[(v, False, w)][2]) for v in VARIANTS for w in WINS}
    print("ZIDEAS2: Z on ONE LucidFlex 50K; $/yr after FX and CrossTrade (worse of on-time / 1 min late), worst cash, "
          "trades in window (on-time)\n")
    print(f"  books (on-time): " + ", ".join(f"{b} {len(ZI._B[(b, False)])}" for b in BUILD))
    f = ZI._X["f2"]
    print(f"  facts days {len(f)}; NR7 days {int(f['nr7'].sum())}; WEEKPAUSE skips {int((~ZI._X[('wp', False)]).sum())}")
    print(f"\n  {'variant':<13}" + "".join(f"{w:>24}" for w in WINS) + f"{'worst cash':>12}  verdict")
    base = {w: V[("base", w)][0] for w in WINS}
    bcash = max(V[("base", w)][1] for w in WINS)
    ok_base = tuple(round(base[w]) for w in WINS) == ZI.BASE_EXPECT[0] and round(bcash) == ZI.BASE_EXPECT[1]
    passed = []
    for v in VARIANTS:
        cash = max(V[(v, w)][1] for w in WINS)
        good = v != "base" and all(base[w] > 0 and V[(v, w)][0] >= 1.05 * base[w] for w in WINS) and cash <= 1.2 * bcash
        if good:
            passed.append(v)
        tag = "" if v == "base" else ("PASS -> Stage 2" if good else "fail")
        print(f"  {v:<13}" + "".join(f"  ${V[(v, w)][0]:>8,.0f} {V[(v, w)][0] / base[w] - 1 if base[w] else 0:>+6.0%} n{V[(v, w)][2]:>4}"
                                     for w in WINS) + f"{cash:>12,.0f}  {tag}")
    print(f"\n  base reproduces ZLEVERS R1300: {'YES' if ok_base else 'NO (run void)'}")
    print(f"VERDICT ZIDEAS2 Stage 1: {', '.join(passed) if passed else 'no variant passes'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
