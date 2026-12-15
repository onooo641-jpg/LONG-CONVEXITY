"""ZIDEAS3 (docs/PREREG_ZIDEAS3_20261215.md): extra trading days by phase. Stage 1 on one LucidFlex 50K, then Stage 2
(5 accounts, 118 monthly starts) for every Stage 1 survivor, in one run.

    uv run python -m scripts.zideas3_20261215 | tee docs/jx_runs/zideas3_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)
import scripts.zideas_20261215 as ZI

L, C850, M = ZI.L, ZI.C850, ZI.M
WINS = ZI.WINS
BUILD = ["Z", "W", "ES", "YM"]
BOOKSETS = {  # variant -> (evaluation books, funded/live books)
    "P1 D1-EVAL": (("Z", "ES"), ("Z",)),
    "P2 D1-FUND": (("Z",), ("Z", "ES")),
    "P3 D2-EVAL": (("Z", "ES", "YM"), ("Z",)),
    "P4 ZW-EVAL": (("Z", "W"), ("Z",)),
    "P5 ZW-ALL": (("Z", "W"), ("Z", "W")),
    "P6 ZWES-EVAL": (("Z", "W", "ES"), ("Z",)),
}
VARIANTS = ["base", *BOOKSETS]
END = pd.Timestamp("2026-10-29", tz="UTC")
BUDGETS = (3000, 5000, 7500, 10000)
_S: dict = {}


def merged(names, late):
    bs = [ZI._B[(n, late)] for n in names]
    return bs[0] if len(bs) == 1 else ZI.first_fill(*bs)


def make3(v, late):
    spec = dict(e=ZI._B[("Z", late)], f=None, size=None, gate=None, live=True)
    if v in BOOKSETS:
        ev, fu = BOOKSETS[v]
        spec["e"] = merged(ev, late)
        if fu != ("Z",) or ev != ("Z",):
            spec["f"] = merged(fu, late)
    return spec


def prep(t):
    return M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def one(args):
    p, s0 = args
    te, tf = _S[p]
    if tf is None:
        L.funded_phase, L.live_phase = ZI._orig["funded"], ZI._orig["live"]
    else:
        L.funded_phase = lambda t, start: ZI._orig["funded"](tf, start)
        L.live_phase = lambda t, start: ZI._orig["live"](tf, start)
    L.eval_phase, L.recycle = ZI._orig["eval"], ZI._orig["recycle"]
    r = BZ.plan_from([te] * 5, s0)
    ms = pd.date_range(s0, END, freq="MS")
    r = pd.concat([r[["ts", "delta"]], pd.DataFrame({"ts": ms, "delta": -BZ.CROSSTRADE_MO})], ignore_index=True)
    r["ts"] = pd.DatetimeIndex(r["ts"]).tz_convert("UTC")
    r = r.sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
    return args, {"worst": net.min(), "n12": r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum(),
                  "n24": r[ts < s0 + pd.DateOffset(months=24)]["delta"].sum(),
                  "yr": r["delta"].sum() / ((END - s0).days / 365.25)}


def stage2(survivors):
    _S["copies"] = (prep(ZI._B[("Z", True)]), None)
    for v in survivors:
        s = make3(v, True)
        _S[v] = (prep(s["e"]), prep(s["f"]) if s["f"] is not None else None)
    plans = list(_S)
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(p, s) for p in plans for s in starts], chunksize=4))
    full24 = [s for s in starts if s <= pd.Timestamp("2024-10-01", tz="UTC")]
    print("\nZIDEAS3 Stage 2: 5 LucidFlex 50K, $1,300, certain-only, 1 min late; 118 monthly starts; CrossTrade $49/month")
    hdr = (f"{'plan':<16}" + "".join(f"{'$' + format(b, ','):>9}" for b in BUDGETS)
           + f"{'50% cash':>10}{'75% cash':>10}{'12 mo':>9}{'24 mo':>9}{'$/yr to end':>13}")
    S = {}
    for lab, ss in (("all starts", starts), ("2024-25 starts", [s for s in starts if s.year >= 2024])):
        print(f"{lab} ({len(ss)}): share of starts covered by budget, cash for 50% / 75%, median net after 12 / 24 "
              f"months, median $/yr to end")
        print(hdr)
        for p in plans:
            d = pd.DataFrame([R[(p, s)] for s in ss])
            d24 = pd.DataFrame([R[(p, s)] for s in ss if s in full24])
            c50, c75 = -d.worst.quantile(0.5), -d.worst.quantile(0.25)
            n24 = d24.n24.median() if len(d24) else float("nan")
            print(f"{p:<16}" + "".join(f"{(-d.worst <= b).mean():>9.0%}" for b in BUDGETS)
                  + f"{c50:>10,.0f}{c75:>10,.0f}{d.n12.median():>9,.0f}{n24:>9,.0f}{d.yr.median():>13,.0f}")
            S.setdefault(p, {})[lab] = (c50, n24, d.yr.median())
        print()
    c = S["copies"]["all starts"]
    okc = (round(c[0]), round(c[1])) == (3904, 40134)
    print(f"copies reproduces SEQZ: {'YES' if okc else 'NO (run void)'}")
    adopt = []
    for p in plans[1:]:
        a, r = S[p]["all starts"], S[p]["2024-25 starts"]
        ok = okc and a[1] >= 1.05 * c[1] and a[0] <= c[0] and r[2] >= S["copies"]["2024-25 starts"][2]
        print(f"  {p:<16} 24 mo {a[1] / c[1]:>5.0%} (>=105%), 50% cash {a[0]:>6,.0f} vs {c[0]:,.0f} (<=), "
              f"2024-25 $/yr {r[2]:>7,.0f} vs {S['copies']['2024-25 starts'][2]:,.0f} (>=): {'ADOPT' if ok else 'no'}")
        if ok:
            adopt.append(p)
    print(f"\nVERDICT ZIDEAS3 Stage 2: {'ADOPT ' + ', '.join(adopt) if adopt else 'nothing adopted; keep Z copies'}")


def main() -> int:
    assert M.capped is ZI.PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(4) as pool:
        ZI._B.update(pool.map(ZI.build, [(b, lt) for b in BUILD for lt in (False, True)], chunksize=1))
    ZI.make = make3
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(ZI.job, jobs, chunksize=2))
    V = {(v, w): (min(R[(v, False, w)][0], R[(v, True, w)][0]), max(R[(v, False, w)][1], R[(v, True, w)][1]),
                  R[(v, False, w)][2]) for v in VARIANTS for w in WINS}
    print("ZIDEAS3: one LucidFlex 50K; $/yr after FX and CrossTrade (worse of on-time / 1 min late), worst cash, "
          "evaluation-book trades in window (on-time)\n")
    print(f"  {'variant':<13}" + "".join(f"{w:>24}" for w in WINS) + f"{'worst cash':>12}  verdict")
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
    print(f"VERDICT ZIDEAS3 Stage 1: {', '.join(passed) if passed else 'no variant passes'}")
    if passed and ok_base:
        stage2(passed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
