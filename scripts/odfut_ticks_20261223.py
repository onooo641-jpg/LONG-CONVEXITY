# ruff: noqa: I001
"""CFDBIG2 Addendum B, correction of the tick line: a winner's worst dip now ends at the target (taken from the minute bars), not at the end of the CFD trade.

uv run python -u -m scripts.odfut_ticks_20261223
"""
import multiprocessing as mp

import scripts.odfut_boot_20261223 as D

CH = {"Lucid": (900, 4, 1200.0), "Topstep": (1150, 4, 1500.0), "DayTraders $105": (600, 4, 1500.0), "Elevate X": (1150, 4, 1500.0), "TTP Prime": (1150, 4, 1500.0)}


def main():
    D.load_days()
    days = [d[0] for d in D.K.G["days"]]
    D.CAL["16-23"] = [d for d in days if 2016 <= d.year < 2024]
    D.CAL["24-26"] = [d for d in days if d.year >= 2024 and str(d) < "2026-10-29"]
    for c in set(CH.values()):
        t, o = D.ticks(*c), D.K.own(*c, 0, .5)
        bar = {str(a): b for a, b, w in zip(o.trading_date, o.mae_usd, o.net_pnl) if w > 0}
        t["mae_usd"] = [min(m, bar.get(str(d), m)) if w > 0 else m for m, d, w in zip(t.mae_usd, t.trading_date, t.net_pnl)]
        D.B[((*c, "ticks"), "24-26")] = t
    with mp.get_context("fork").Pool(4) as p:
        r = dict(p.imap_unordered(D.job, [(f, (*c, "ticks"), "24-26", 30, s) for f, c in CH.items() for s in (2, 3)]))
    print("real US100 ticks, 2024-26, 60 histories, one account")
    for f, c in CH.items():
        print(f"  {f:16s} " + " | ".join(D.st(r[(f, (*c, "ticks"), "24-26", 30, s)]) for s in (2, 3)))


if __name__ == "__main__":
    main()
