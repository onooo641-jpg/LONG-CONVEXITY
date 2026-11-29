"""Batch R13 #774: #529 frictions (open-gap rejection, funding, delisting) and smaller pots (docs/PREREG_BATCH_R13_20261129.md).

    uv run python -m scripts.batch_r13_20261129 | tee docs/jx_runs/batch_r13_20261129.txt
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

import scripts.batch_d1_20261128 as D1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK

LO, HI = R9.LO, R9.HI
YRS = R9.yrs(LO, HI)
THR, CM = 0.02, 3.0
FUND = WK.PUB / "batchr13_hl_funding.parquet"


def fills(cd, kind, costs):
    """R1._fills with extra columns: bid level, open, hold, and delisted fills (no next bar) kept with flag."""
    mk, tk = costs
    out = []
    for coin, g in cd.groupby("coin"):
        g = g.sort_values("day").reset_index(drop=True)
        if len(g) < 32:
            continue
        prev = g["c"].shift()
        if kind == "389":
            lvl, hold = prev * 0.85, 0
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & prev.notna()
        else:
            x = (4 * g["c"].pct_change().rolling(30).std().shift()).clip(0.05, 0.30)
            lvl, hold = prev * (1 - x), 1
            ok = (g["day"] >= g["day"].iloc[0] + pd.Timedelta(days=30)) & x.notna() & prev.notna()
        hit = ok & (g["l"] <= lvl * (1 - THR))
        for i in np.flatnonzero(hit.to_numpy()):
            r = g.iloc[i]
            px = min(float(lvl.iloc[i]), float(r["o"]))
            j = i + hold
            delisted = j >= len(g)
            exit_px = float(r["c"]) if delisted else float(g["c"].iloc[j])
            if px > 0:
                out.append({"coin": coin, "day": r["day"], "kind": kind, "hold": hold, "delisted": delisted,
                            "gap": float(r["o"]) < float(lvl.iloc[i]),
                            "ret": exit_px / px - 1 - CM * (mk + tk),
                            "size": min(WK.CAP_FILL, WK.VOL_SHARE * float(r["usdvol"]))})
    return pd.DataFrame(out)


def book(cd, costs, keep_delisted=True):
    """Engine book (delisted #522 fills dropped BEFORE the #389/#522 merge, as R1._fills does); with keep_delisted the delisted
    #522 fills are appended afterwards (flagged), so dropping them reproduces the engine exactly."""
    a, b = fills(cd, "389", costs), fills(cd, "522", costs)
    f = D1.combined(a, b[~b["delisted"]])
    if keep_delisted:
        f = pd.concat([f, b[b["delisted"]]], ignore_index=True)
    return f[(f["day"] >= LO) & (f["day"] <= HI)].reset_index(drop=True)


def usd(f):
    return D1.pot(f.copy())["pnl"].sum() / YRS if len(f) else 0.0


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    f = book(hl, R9.HL_COST)
    base = f[~f["delisted"]]
    b0 = usd(base)
    print(f"#529 HL harsh, $15K pot, {LO.date()}..{HI.date()}: fills {len(base)}, ${b0:,.0f}/yr (R12 reference $15,118)")
    gap = base["gap"]
    print(f"(a) open-gap fills (open below bid): {gap.sum()} ({gap.mean():.1%}); without them ${usd(base[~gap]):,.0f}/yr")
    dl = f[f["delisted"]]
    print(f"(c) delisted #522 fills dropped by the engine: {len(dl)}; "
          f"add back at fill-day close ${usd(f):,.0f}/yr; at -50% ${usd(pd.concat([base, dl.assign(ret=-0.5)])):,.0f}/yr")
    if FUND.exists():
        fu = pd.read_parquet(FUND)
        fu["day"] = pd.to_datetime(fu["day"], utc=True)
        fd = f.merge(fu, on=["coin", "day"], how="left")
        med = np.nanmedian(fd["rate_day0"].to_numpy())
        fd["rate_day0"] = fd["rate_day0"].fillna(med * 24 if np.isfinite(med) else 0.0)
        fd["rate_day1"] = fd["rate_day1"].fillna(med * 24 if np.isfinite(med) else 0.0)
        cover = fu["n0"].gt(0).mean() if "n0" in fu else np.nan
        charge = fd["rate_day0"] + np.where(fd["hold"] == 1, fd["rate_day1"], 0.0)
        fd["ret"] = fd["ret"] - charge
        print(f"(b) funding: coverage {cover:.0%} of fill-days; mean charge {charge.mean():+.3%} per fill; "
              f"base with funding ${usd(fd[~fd['delisted']]):,.0f}/yr")
        allf = fd[~fd["gap"]]
        tot = usd(allf)
        ok = tot >= 10_000 and tot >= 0.75 * 15_118
        print(f"(a)+(b)+(c1) together: ${tot:,.0f}/yr ({tot / 15_118:.0%} of R12) -> VERDICT {'PASS' if ok else 'FAIL'}")
        print(f"   with (c2) delisted at -50%: ${usd(pd.concat([allf[~allf['delisted']], allf[allf['delisted']].assign(ret=-0.5)])):,.0f}/yr")
    else:
        print("(b) funding: data not fetched yet (job ur13funding)")
    print("\nSmaller pots (harsh, no extra frictions; per-fill cap = pot / 10)")
    for pot in (5_000, 10_000, 15_000):
        WK.POT, WK.CAP_FILL = pot, pot / 10
        g = book(hl, R9.HL_COST)
        u = usd(g[~g["delisted"]])
        print(f"   pot ${pot:>6,}: ${u:,.0f}/yr = {u / pot:.0%} a year on the pot")
    WK.POT, WK.CAP_FILL = 15_000, 1_500
    if "--fills" in sys.argv:
        f[["coin", "day", "hold"]].assign(day=f["day"].dt.strftime("%Y-%m-%d")).to_csv(WK.PUB / "batchr13_hl_fills.csv", index=False)
        print("wrote batchr13_hl_fills.csv")


if __name__ == "__main__":
    main()
