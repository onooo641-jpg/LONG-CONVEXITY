"""#863 prop-layer configuration sweep (docs/PREREG_863_PROP_CONFIG_SWEEP_20261202.md).

    uv run python -m scripts.prop_config_863_20261202 | tee docs/jx_runs/prop_config_863_20261202.txt
"""
from __future__ import annotations

import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for, config_for  # noqa: E402
from scripts.p5_robust_829_20261201 import ACCTS  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

WINS = ("SEARCH", "VALIDATE", "HOLDOUT")


def stats(t, prod):
    rules, dll = M.PRODUCTS[prod]
    return {w: M.pstats(M.series(t, rules, dll, w), w) for w in WINS}


def part_a():
    fr = M.all_trades()[M.FRIEND]
    print("A. Friend's strategy, risk per trade (his stops/targets unchanged), one account\n")
    for prod in ("Topstep", "Lucid"):
        res = {r: stats(scaled(fr, r / 900), prod) for r in (500, 700, 900, 1100, 1300)}
        base = res[900]
        for r, s in res.items():
            print(f"  {prod:<8} ${r:>5,} | " + " | ".join(f"{w[:4]} ${s[w][1]:>7,.0f}/yr cash ${s[w][2]:>6,.0f}" for w in WINS), flush=True)
        ok = [r for r in res if res[r]["VALIDATE"][2] <= 1.5 * base["VALIDATE"][2]]
        pick = max(ok, key=lambda r: res[r]["VALIDATE"][1])
        adopt = (pick != 900 and res[pick]["HOLDOUT"][1] >= 1.15 * base["HOLDOUT"][1]
                 and res[pick]["SEARCH"][1] >= base["SEARCH"][1])
        print(f"  -> {prod}: pick ${pick} on VALIDATE; {'ADOPT' if adopt else 'keep $900'} "
              f"(HOLDOUT ${res[pick]['HOLDOUT'][1]:,.0f} vs ${base['HOLDOUT'][1]:,.0f}; "
              f"SEARCH ${res[pick]['SEARCH'][1]:,.0f} vs ${base['SEARCH'][1]:,.0f})\n", flush=True)


def part_b():
    bars = {"NQ": D.load("1m"), "ES": bars_for("ES")}
    print("B. Own streams: target R x range minutes, Lucid account per stream\n")
    for mk, sess, L0 in ACCTS:
        res = {}
        for tr in (1.0, 1.25, 1.5, 2.0):
            for L in (15, 30, 60):
                kw = {"min_range": 8.0, "max_range": 60.0} if mk == "ES" else {}
                o = generate_orders(bars[mk], SessionORBConfig(session=sess, range_minutes=L, target_r=tr, **kw))
                cfg = config_for("ES") if mk == "ES" else BacktestConfig(risk_per_trade_usd=900)
                res[(tr, L)] = stats(M._filled(simulate(o, bars[mk], cfg)), "Lucid")
        cur = res[(1.25, L0)]
        pick = max(res, key=lambda k: res[k]["SEARCH"][1])
        adopt = (pick != (1.25, L0) and res[pick]["VALIDATE"][1] > cur["VALIDATE"][1]
                 and res[pick]["HOLDOUT"][1] > cur["HOLDOUT"][1])
        print(f"  {mk}:{sess} current 1.25R/{L0}m: " + " | ".join(f"{w[:4]} ${cur[w][1]:>7,.0f}" for w in WINS))
        print(f"     SEARCH pick {pick[0]}R/{pick[1]}m: " + " | ".join(f"{w[:4]} ${res[pick][w][1]:>7,.0f}" for w in WINS)
              + f" -> {'ADOPT' if adopt else 'keep current'}")
        top = sorted(res, key=lambda k: -res[k]["HOLDOUT"][1])[:3]
        print("     [info] best 3 on HOLDOUT (not selectable): " + "; ".join(f"{k[0]}R/{k[1]}m ${res[k]['HOLDOUT'][1]:,.0f}" for k in top), flush=True)


if __name__ == "__main__":
    part_a()
    part_b()
