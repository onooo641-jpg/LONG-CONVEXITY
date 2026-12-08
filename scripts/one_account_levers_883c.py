"""#883 addendum C: levers for a $500 start on one Lucid account (risk; with/without CrossTrade).

    uv run python -m scripts.one_account_levers_883c | tee docs/jx_runs/one_account_levers_883c.txt
"""
import multiprocessing as mp

import pandas as pd

import scripts.one_account_883_20261208 as O
from scripts.radar_price import scaled

CTS = (49.0, 0.0)


def lucid_r(t, r):
    return O.M.capped(O.C850.recost(scaled(t, r / 900), "A"), 1200).sort_values("exit_ts").reset_index(drop=True)


def sj(args):
    name, s0, ct = args
    O.CT_MO = ct
    return args, O.start_job((name, s0))[1]


def wj(args):
    name, w, ct = args
    O.CT_MO = ct
    return args, O.win_job((name, w))[1]


def main():
    O.P877._BARS = O.C875._bars()
    own = O.T.book({"NQ": O.SP.bars("NQ"), "ES": O.SP.bars("ES")}, "through")
    for r in (600, 900, 1300):
        O._C[f"ES:NY ${r}"] = lucid_r(own["ES:NY"], r)
    w900 = O.C875._book(O.P877._BARS, O.P877.STRATS["W"], 900, False)
    for r in (900, 1300):
        O._C[f"W ${r}"] = lucid_r(w900, r)
    tz = O._C["ES:NY $1300"]["entry_ts"].dt.tz
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz=tz))
    with mp.get_context("fork").Pool(3) as p:
        S = dict(p.map(sj, [(n, s, ct) for n in O._C for s in starts for ct in CTS], chunksize=6))
        W = dict(p.map(wj, [(n, "JUDGED", ct) for n in O._C for ct in CTS], chunksize=1))
    print("#883C one LucidFlex 50K, $500 start: share of 118 monthly starts covered; certain_only, strict fills\n")
    for ct in CTS:
        print(f"{'with CrossTrade $49/mo' if ct else 'WITHOUT CrossTrade (bot inside NinjaTrader; not verified)'}")
        for n in O._C:
            d = pd.DataFrame([S[(n, s, ct)] for s in starts])
            print(f"  {n:<12} $500 covers {(d.worst >= -500).mean():>4.0%} | 50% needs ${-d.worst.quantile(0.5):>6,.0f} | "
                  f"12-mo net median ${d.net12.median():>7,.0f} | JUDGED ${W[(n, 'JUDGED', ct)]:>7,.0f}/yr")
        print()


if __name__ == "__main__":
    main()
