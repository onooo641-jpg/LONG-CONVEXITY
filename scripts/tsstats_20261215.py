# ruff: noqa: I001  (zideas imports P879 first: it sets the #877/AUDITW model flags)
"""TSSTATS: Z (friend's GitHub setup, $900) at Topstep 50K: stats, pass rate, cost per pass, coin flip
(docs/PREREG_TSSTATS_20261215.md).

    uv run python -m scripts.tsstats_20261215 | tee docs/jx_runs/tsstats_20261215.txt
"""
from __future__ import annotations

import math
import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.zideas_20261215 as ZI
import scripts.compare_892_20261208 as C892
from backtest.recycle import Policy, recycle
from scripts.radar_price import flip

C875 = ZI.C875
RULES = C892.TS_RULES
WINS = {"2016-20": ("2016-01-01", "2021-01-01"), "2021-23": ("2021-01-01", "2024-01-01"),
        "2024-26": ("2024-01-01", "2026-10-30")}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 900.0, late)


def win(t, w):
    lo, hi = (pd.Timestamp(x, tz="UTC") for x in WINS[w])
    return t[(t["entry_ts"] >= lo) & (t["entry_ts"] < hi)].sort_values("exit_ts").reset_index(drop=True)


def run(args):
    late, w = args
    t = win(_B[late], w)
    yrs = (pd.Timestamp(WINS[w][1]) - pd.Timestamp(WINS[w][0])).days / 365.25
    r = recycle(t, RULES, policy=Policy.LOCK_FIRST)
    g, comm = t["gross_pnl"].to_numpy(), (t["gross_pnl"] - t["net_pnl"]).to_numpy()
    rng = np.random.default_rng(1)
    fnet, fown = [], []
    for _ in range(200):
        f = flip(t, g, comm, rng.choice([-1, 1], len(t)))
        fown.append(f["net_pnl"].sum())
        fnet.append(recycle(f, RULES, policy=Policy.LOCK_FIRST)["net"])
    fnet, fown = np.array(fnet), np.array(fown)
    n = t["net_pnl"]
    attempts = r["funded_earned"] + r["combine_busts"]
    return args, dict(
        yrs=yrs, n=len(t), wr=(n > 0).mean(), aw=n[n > 0].mean(), al=n[n <= 0].mean(), exp=n.mean(), own=n.sum(),
        own_p=(fown >= n.sum()).mean(), own_med=np.median(fown),
        bought=r["accounts_bought"], passes=r["funded_earned"], busts=r["combine_busts"],
        fbusts=r["funded_busts"], pr=r["funded_earned"] / attempts if attempts else float("nan"),
        months=r["cost_lines"]["subscription"] / RULES.monthly, payouts=r["payouts"], paid=r["gross_payout"],
        cost=r["cost"], net=r["net"], net_p=(fnet >= r["net"]).mean(), net_med=np.median(fnet),
        attempts=attempts)


def main() -> int:
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, [False, True]))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(run, [(lt, w) for lt in (False, True) for w in WINS]))
    print("TSSTATS: Z (friend's GitHub strategy, default settings) at $900 risk, Topstep 50K Consistency "
          "($49/mo, $49 reset, $149 activation), one account at a time\n")
    for lt in (True, False):
        print(f"--- {'1 min late (realistic)' if lt else 'on time'} ---")
        for w in WINS:
            s = R[(lt, w)]
            print(f"{w}: trades {s['n']} ({s['n'] / s['yrs']:.0f}/yr), win rate {s['wr']:.1%}, avg win ${s['aw']:,.0f}, "
                  f"avg loss ${s['al']:,.0f}, per trade ${s['exp']:+,.1f}")
            print(f"   own money (no prop firm): ${s['own']:+,.0f} total (${s['own'] / s['yrs']:+,.0f}/yr); coin-flip median "
                  f"${s['own_med']:+,.0f}; flips >= real {s['own_p']:.0%} -> {'EDGE' if s['own_p'] < 0.05 else 'no edge (50/50)'}")
            print(f"   Topstep: Combines bought {s['bought']}, passed {s['passes']}, busted {s['busts']} -> pass rate "
                  f"{s['pr']:.0%}; months paid {s['months']:.0f} ({s['months'] / max(s['attempts'], 1):.1f}/attempt); "
                  f"funded busts {s['fbusts']}")
            print(f"   payouts {s['payouts']} = ${s['paid']:,.0f}; costs ${s['cost']:,.0f}; net ${s['net']:+,.0f} "
                  f"(${s['net'] / s['yrs']:+,.0f}/yr); coin-flip median ${s['net_med']:+,.0f}; flips >= real "
                  f"{s['net_p']:.0%} -> {'EDGE' if s['net_p'] < 0.05 else 'no edge (50/50)'}")
        print()
    s = R[(True, "2024-26")]
    mpa = s["months"] / max(s["attempts"], 1)
    print(f"Cost per funded account (months per attempt {mpa:.1f} from 2024-26, 1 min late; $49/mo, $149 activation)")
    print(f"{'pass rate':>10}{'cost per pass':>15}{'cash for 90% chance of 1 pass':>32}")
    for p in (0.25, 0.50, 0.75, 1.00):
        k = 1 if p >= 1 else math.ceil(math.log(0.10) / math.log(1 - p))
        print(f"{p:>10.0%}{mpa * 49 / p + 149:>15,.0f}{k * mpa * 49 + 149:>32,.0f}   ({k} attempt{'s' if k > 1 else ''})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
