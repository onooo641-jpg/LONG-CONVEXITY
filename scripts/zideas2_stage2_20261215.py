"""ZIDEAS2 Stage 2 (docs/PREREG_ZIDEAS2_20261215.md): market-split accounts M1-M3 (and Stage 1 survivors given as
arguments, run as 5 copies) vs Z copies on 5 LucidFlex 50K over all 118 monthly starts. Anti-hedge filter across markets.

    uv run python -m scripts.zideas2_stage2_20261215 [SURVIVOR ...] | tee docs/jx_runs/zideas2_stage2_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp
import sys

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)
import scripts.zideas_20261215 as ZI
import scripts.zideas2_20261215 as Z2
from scripts.marketmix_20261120 import no_cross_hedge

C850, M = BZ.C850, BZ.M
MIX = {"M1 4NQ+1ES": ("NQ",) * 4 + ("ES",), "M2 3NQ+2ES": ("NQ",) * 3 + ("ES",) * 2,
       "M3 2NQ+2ES+1YM": ("NQ",) * 2 + ("ES",) * 2 + ("YM",)}
BUDGETS = (3000, 5000, 7500, 10000)
END = pd.Timestamp("2026-10-29", tz="UTC")
_S: dict = {}  # plan -> list of 5 streams


def prep(t):
    return M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def one(args):
    p, s0 = args
    r = BZ.plan_from(_S[p], s0)
    ms = pd.date_range(s0, END, freq="MS")
    r = pd.concat([r[["ts", "delta"]], pd.DataFrame({"ts": ms, "delta": -BZ.CROSSTRADE_MO})], ignore_index=True)
    r["ts"] = pd.DatetimeIndex(r["ts"]).tz_convert("UTC")
    r = r.sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
    return args, {"worst": net.min(), "n12": r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum(),
                  "n24": r[ts < s0 + pd.DateOffset(months=24)]["delta"].sum(),
                  "yr": r["delta"].sum() / ((END - s0).days / 365.25)}


def main() -> int:
    surv = [a for a in sys.argv[1:] if a in Z2.VARIANTS]  # the #877 model imports append their own flags to argv
    need = ["Z", "ES", "YM"] + (["LDN"] if any("LDN" in s for s in surv) else [])
    with mp.get_context("fork").Pool(4) as pool:
        ZI._B.update(pool.map(ZI.build, [(b, True) for b in need], chunksize=1))
    B = {"NQ": ZI._B[("Z", True)], "ES": ZI._B[("ES", True)], "YM": ZI._B[("YM", True)]}
    _S["copies"] = [prep(B["NQ"])] * 5
    skipped = {}
    for p, mk in MIX.items():
        kept, sk = no_cross_hedge({m: B[m] for m in sorted(set(mk))})
        skipped[p] = sk
        _S[p] = [prep(kept[m]) for m in mk]
    if surv:
        ZI._X["f2"] = Z2.facts()
        ZI._X[("wp", True)] = Z2.week_pause(ZI._B[("Z", True)])
        for v in surv:
            s = Z2.make2(v, True)
            assert s["f"] is None, f"{v}: phase-split variants are not supported by plan_from"
            _S[v + " (x5)"] = [prep(s["e"])] * 5
    plans = list(_S)
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(p, s) for p in plans for s in starts], chunksize=4))
    full24 = [s for s in starts if s <= pd.Timestamp("2024-10-01", tz="UTC")]
    print("ZIDEAS2 Stage 2: 5 LucidFlex 50K, $1,300, certain-only, 1 min late; 118 monthly starts; CrossTrade $49/month")
    for p, sk in skipped.items():
        print(f"  {p}: anti-hedge filter dropped " + ", ".join(f"{m} {n}" for m, n in sk.items()) + " trades")
    print()
    hdr = (f"{'plan':<22}" + "".join(f"{'$' + format(b, ','):>9}" for b in BUDGETS)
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
            print(f"{p:<22}" + "".join(f"{(-d.worst <= b).mean():>9.0%}" for b in BUDGETS)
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
        print(f"  {p:<22} 24 mo {a[1] / c[1]:>5.0%} (>=105%), 50% cash {a[0]:>6,.0f} vs {c[0]:,.0f} (<=), "
              f"2024-25 $/yr {r[2]:>7,.0f} vs {S['copies']['2024-25 starts'][2]:,.0f} (>=): {'ADOPT' if ok else 'no'}")
        if ok:
            adopt.append(p)
    print(f"\nVERDICT ZIDEAS2 Stage 2: {'ADOPT ' + ', '.join(adopt) if adopt else 'nothing adopted; keep Z copies'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
