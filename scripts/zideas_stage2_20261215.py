"""ZIDEAS Stage 2 (docs/PREREG_ZIDEAS_20261215.md): D1 (+ES, first fill of the day) vs Z copies on 5 LucidFlex 50K over
all 118 monthly starts. Adopt only if the median 24-month net >= 105% of copies and the 50% cash need is no worse.
D2 (+ES+YM) is shown for information (it failed Stage 1 on cash).

    uv run python -m scripts.zideas_stage2_20261215 | tee docs/jx_runs/zideas_stage2_20261215.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)
import scripts.zideas_20261215 as ZI

C850, C875, M = BZ.C850, BZ.C875, BZ.M
PLANS = ("copies", "D1 +ES", "D2 +ES+YM (info)")
BUDGETS = (3000, 5000, 7500, 10000)
END = pd.Timestamp("2026-10-29", tz="UTC")
_T: dict = {}


def prep(t):
    return M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def build(name):
    return name, ZI._book(*{"Z": ("NQ", {}, True), "ES": ("ES", {}, True), "YM": ("YM", {}, True)}[name])


def one(args):
    p, s0 = args
    r = BZ.plan_from([_T[p]] * 5, s0)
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
    with mp.get_context("fork").Pool(3) as pool:
        B = dict(pool.map(build, ["Z", "ES", "YM"]))
    _T["copies"] = prep(B["Z"])
    _T["D1 +ES"] = prep(ZI.first_fill(B["Z"], B["ES"]))
    _T["D2 +ES+YM (info)"] = prep(ZI.first_fill(B["Z"], B["ES"], B["YM"]))
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(p, s) for p in PLANS for s in starts], chunksize=4))
    full24 = [s for s in starts if s <= pd.Timestamp("2024-10-01", tz="UTC")]
    print("ZIDEAS Stage 2: 5 LucidFlex 50K, $1,300, certain-only, 1 min late; 118 monthly starts; CrossTrade $49/month")
    print(f"trades: Z {len(_T['copies'])}, D1 {len(_T['D1 +ES'])} (ES adds {len(_T['D1 +ES']) - len(_T['copies'])} "
          f"net of NQ days it pre-empts), D2 {len(_T['D2 +ES+YM (info)'])}\n")
    hdr = (f"{'plan':<18}" + "".join(f"{'$' + format(b, ','):>9}" for b in BUDGETS)
           + f"{'50% cash':>10}{'75% cash':>10}{'12 mo':>9}{'24 mo':>9}{'$/yr to end':>13}")
    S = {}
    for lab, ss in (("all starts", starts), ("2024-25 starts", [s for s in starts if s.year >= 2024])):
        print(f"{lab} ({len(ss)}): share of starts covered by budget, cash for 50% / 75%, median net after 12 / 24 "
              f"months, median $/yr to end")
        print(hdr)
        for p in PLANS:
            d = pd.DataFrame([R[(p, s)] for s in ss])
            d24 = pd.DataFrame([R[(p, s)] for s in ss if s in full24])
            c50, c75 = -d.worst.quantile(0.5), -d.worst.quantile(0.25)
            n24 = d24.n24.median() if len(d24) else float("nan")
            print(f"{p:<18}" + "".join(f"{(-d.worst <= b).mean():>9.0%}" for b in BUDGETS)
                  + f"{c50:>10,.0f}{c75:>10,.0f}{d.n12.median():>9,.0f}{n24:>9,.0f}{d.yr.median():>13,.0f}")
            if lab == "all starts":
                S[p] = (c50, c75, n24)
        print()
    okc = (round(S["copies"][0]), round(S["copies"][1]), round(S["copies"][2])) == (3904, 6901, 40134)
    print(f"copies reproduces SEQZ: {'YES' if okc else 'NO (run void)'}")
    c50, c75, n24 = S["D1 +ES"]
    ok = okc and n24 >= 1.05 * S["copies"][2] and c50 <= S["copies"][0]
    print(f"D1: 24 mo {n24:,.0f} vs {S['copies'][2]:,.0f} ({n24 / S['copies'][2]:.0%}, need >= 105%); "
          f"50% cash {c50:,.0f} vs {S['copies'][0]:,.0f} (need <=)")
    print(f"\nVERDICT ZIDEAS Stage 2: {'ADOPT D1 (+ES first fill)' if ok else 'D1 not confirmed; keep Z copies'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
