"""Z3W2: 3 accounts Z + 2 accounts W (and 4+1) vs Z copies over all monthly starts (docs/PREREG_Z3W2_20261214.md).

    uv run python -m scripts.z3w2_starts_20261214 | tee docs/jx_runs/z3w2_starts_20261214.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)
from bridge.signals import FRIEND_VARIANTS
from scripts.marketmix_20261120 import no_cross_hedge

C850, C875, M = BZ.C850, BZ.C875, BZ.M
PLANS = {"copies": (5, 0), "Z3W2": (3, 2), "Z4W1": (4, 1)}
BUDGETS = (3000, 5000, 7500, 10000)
END = pd.Timestamp("2026-10-29", tz="UTC")
_T: dict = {}


def book(kw):
    t = C875._book(C875._bars(), kw, 1300, True)
    return M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def one(args):
    p, s0 = args
    nz, nw = PLANS[p]
    streams = [_T["Z"]] * 5 if p == "copies" else [_T["Zf"]] * nz + [_T["Wf"]] * nw
    r = BZ.plan_from(streams, s0)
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
    with mp.get_context("fork").Pool(2) as pool:
        z, w = pool.map(book, [{}, dict(FRIEND_VARIANTS["ltf_sweep#868W"])])
    kept, sk = no_cross_hedge({"Z": z, "W": w})
    _T.update(Z=z, Zf=kept["Z"], Wf=kept["W"])
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(p, s) for p in PLANS for s in starts], chunksize=4))
    full24 = [s for s in starts if s <= pd.Timestamp("2024-10-01", tz="UTC")]
    print("Z3W2: Z/W account split vs Z copies on 5 LucidFlex 50K, $1,300, certain-only, 1 min late; 118 monthly starts")
    print(f"anti-hedge filter dropped Z {sk['Z']} / W {sk['W']} trades (of {len(z)} / {len(w)}); CrossTrade $49/month incl.\n")
    hdr = (f"{'plan':<8}" + "".join(f"{'$' + format(b, ','):>9}" for b in BUDGETS)
           + f"{'50% cash':>10}{'75% cash':>10}{'12 mo':>9}{'24 mo':>9}{'$/yr to end':>13}")
    S = {}
    for lab, ss in (("all starts", starts), ("2024-25 starts", [s for s in starts if s.year >= 2024])):
        print(f"{lab} ({len(ss)}): share of starts covered, cash for 50% / 75%, median net after 12 / 24 months, "
              f"median $/yr to end")
        print(hdr)
        for p in PLANS:
            d = pd.DataFrame([R[(p, s)] for s in ss])
            d24 = pd.DataFrame([R[(p, s)] for s in ss if s in full24])
            c50, c75 = -d.worst.quantile(0.5), -d.worst.quantile(0.25)
            n24 = d24.n24.median() if len(d24) else float("nan")
            print(f"{p:<8}" + "".join(f"{(-d.worst <= b).mean():>9.0%}" for b in BUDGETS)
                  + f"{c50:>10,.0f}{c75:>10,.0f}{d.n12.median():>9,.0f}{n24:>9,.0f}{d.yr.median():>13,.0f}")
            if lab == "all starts":
                S[p] = (c50, c75, n24)
        print()
    okc = (round(S["copies"][0]), round(S["copies"][1]), round(S["copies"][2])) == (3904, 6901, 40134)
    print(f"copies reproduces SEQZ: {'YES' if okc else 'NO (run void)'}")
    print("Decision rule: 50% and 75% cash need below copies' and median 24-month net >= 90% of copies'")
    ok = {}
    for p in ("Z3W2", "Z4W1"):
        c50, c75, n24 = S[p]
        ok[p] = c50 < S["copies"][0] and c75 < S["copies"][1] and n24 >= 0.9 * S["copies"][2]
        print(f"  {p}: 50% {c50:,.0f} vs {S['copies'][0]:,.0f}; 75% {c75:,.0f} vs {S['copies'][1]:,.0f}; "
              f"24 mo {n24:,.0f} vs {S['copies'][2]:,.0f} ({n24 / S['copies'][2]:.0%}) -> "
              f"{'CONFIRMED' if ok[p] else 'not confirmed'}")
    good = [p for p in ok if ok[p]]
    rec = max(good, key=lambda p: S[p][2]) if good else None
    print(f"\nVERDICT Z3W2: {('recommend ' + rec) if rec else 'not confirmed; keep Z copies'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
