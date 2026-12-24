"""All fees paid per year by one futures account with Z ($1,300), same histories as scripts/odfut_boot_20261223.py (nothing is chosen).
Fees = every fall of the account-buying cash curve that `price` already builds, plus the yearly platform/API fee it subtracts.
uv run python -u -m scripts.futfees_20261224"""
import multiprocessing as mp

import numpy as np

import scripts.odfut_boot_20261223 as Z

FF, EL, TT = Z.FF, Z.O.EL, Z.O.TT
PLAT = {"Lucid": FF.CT, "Topstep": FF.API, "Elevate X": EL.FEES_YR, "TTP Prime": TT.FEES_YR}
SEEN = []


def tap(mod):
    f = mod.pstats

    def g(s, w):
        SEEN.append(s)
        return f(s, w)
    mod.pstats = g


def job(j):
    firm, n, seed = j
    o = []
    for p in Z.paths("24-26", n, seed):
        SEEN.clear()
        yr, cash = Z.price(firm, Z.lay(Z.B[("Z", "24-26")], "24-26", p))
        if not SEEN:
            o.append((yr, cash, 0., 0.))
            continue
        s = SEEN[0]
        d = np.diff(np.concatenate([[0.], s.to_numpy(float)]))
        y = (s.index[-1] - s.index[0]).days / 365.25
        o.append((yr, cash, -d[d < 0].sum() / y + PLAT[firm], d[d > 0].sum() / y))
    return firm, np.array(o)


def main():
    Z.load_days()
    days = [d[0] for d in Z.K.G["days"]]
    Z.CAL["24-26"] = [d for d in days if d.year >= 2024 and str(d) < "2026-10-29"]
    (_, _, _), t = FF.build(("friend", "Z", (1300, False)))
    Z.B[("Z", "24-26")] = Z.pool_of(t, "24-26").drop_duplicates("trading_date")
    for m in {id(m): m for m in (FF.M, EL.M, TT.M)}.values():
        tap(m)
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.map(job, [(f, 120, 2) for f in PLAT]))
    print("firm, Z, 2024-26 | average $/yr | cash typical | all fees a year (of which platform) | payouts a year | profit / fees")
    for f, a in r.items():
        yr, _, fee, pay = a.mean(0)
        print(f"  {f:10s} | {yr:,.0f} | {np.median(a[:, 1]):,.0f} | {fee:,.0f} ({PLAT[f]:,.0f}) | {pay:,.0f} | {yr / fee:.0%}")


if __name__ == "__main__":
    main()
