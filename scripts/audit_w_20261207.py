"""AUDITW (docs/PREREG_AUDITW_20261207.md): his original vs W with the external audit's corrections C1-C5.

C1 stop leg from closed bars only; C2 broker tick rounding (bridge.topstepx.snap_entry / bracket_ticks);
C3 simulate at the setting's own risk (floor sizing, no scaling); C4 Topstep API $14.50/mo, Lucid CrossTrade $49/mo;
C5 1.5% of positive annual net for payout FX/transfer (assumption).

    uv run python -m scripts.audit_w_20261207 | tee docs/jx_runs/audit_w_20261207.txt
"""
import dataclasses as dc
import math
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from bridge.signals import FRIEND_VARIANTS  # noqa: E402
from bridge.topstepx import snap_entry  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

TICK = 0.25
CONFIGS = {   # name -> (settings, risk $)
    "His original ($900)": ({}, 900),
    "His original at $1,300": ({}, 1300),
    "W": (FRIEND_VARIANTS["ltf_sweep#868W"], 1300),
    "#868a": (FRIEND_VARIANTS["ltf_sweep#868a"], 1300),
    "#868c": (FRIEND_VARIANTS["ltf_sweep#868c"], 1300),
}
FILLS = {"touch": ({}, 0), "strict": ({"entry_fill_mode": "through", "exit_fill_mode": "through"}, 0),
         "strict+1min late": ({"entry_fill_mode": "through", "exit_fill_mode": "through"}, 1)}
YEARS = {"SEARCH": 5.0, "VALIDATE": 3.0, "HOLDOUT": 2026.83 - 2024.0}
API = {"Lucid": 49.0, "Topstep": 14.50}     # C4, $/month per user, charged in full to one account
FX = 0.015                                   # C5
FIRMS_COST = {f: (M.R(r, api_monthly=API[f]), dll) for f, (r, dll) in FIRMS.items()}
# Steps for the attribution: (C1 fixed leg, C2 snap, C3 direct sizing, C4/C5 costs)
STEPS = {"old (as reported)": (False, False, False, False), "C1 leg fix": (True, False, False, False),
         "C1+C2 tick rounding": (True, True, False, False), "C1+C2+C3 direct sizing": (True, True, True, False),
         "all (C1-C5)": (True, True, True, True)}
_BARS = None


def snap_orders(o):
    """C2: the prices the bot actually sends. Entry on the grid (buy down, sell up); brackets in whole ticks."""
    if o.empty:
        return o
    o = o.copy()
    keep = []
    for i, r in o.iterrows():
        side = "buy" if r["direction"] > 0 else "sell"
        e = snap_entry(float(r["entry_price"]), side, TICK)
        st = round(abs(e - float(r["stop_price"])) / TICK)
        tg = round(abs(e - float(r["target_price"])) / TICK)
        if st < 1 or tg < 1:
            continue
        sgn = 1 if r["direction"] > 0 else -1
        o.at[i, "entry_price"], o.at[i, "stop_price"], o.at[i, "target_price"] = e, e - sgn * st * TICK, e + sgn * tg * TICK
        o.at[i, "risk_points"] = st * TICK
        keep.append(i)
    return o.loc[keep].reset_index(drop=True)


def evaluate(t, firms, fx):
    out = {}
    for f, (rules, dll) in firms.items():
        out[f] = {}
        for w in YEARS:
            lo, hi = M.WIN[w]
            n = ((t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))).sum()
            try:
                v = M.pstats(M.series(t, rules, dll, w), w)[1] if n >= 5 else 0.0
            except Exception:  # noqa: BLE001
                v = 0.0
            out[f][w] = v * (1 - FX) if (fx and v > 0) else v
        out[f]["2016-26"] = sum(out[f][w] * y for w, y in YEARS.items()) / sum(YEARS.values())
    return out


def run(name, fill, step):
    kw, risk = CONFIGS[name]
    c1, c2, c3, c45 = STEPS[step]
    st, late = FILLS[fill]
    o = generate_orders(_BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=c1))
    if c2:
        o = snap_orders(o)
    if late and len(o):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=late)
    sim_risk = risk if c3 else 900
    t = M._filled(simulate(o, _BARS, BacktestConfig(risk_per_trade_usd=sim_risk, **st)))
    t = t.sort_values("exit_ts").reset_index(drop=True)
    if not c3:
        t = scaled(t, risk / 900)
    return len(t), evaluate(t, FIRMS_COST if c45 else FIRMS, c45)


def _job(a):
    return a, run(*a)


def main():
    import multiprocessing as mp
    global _BARS
    _BARS = D.load("1m")
    attrib = [(n, "strict", s) for n in ("His original at $1,300", "W") for s in STEPS]
    table = [(n, f, "all (C1-C5)") for f in FILLS for n in CONFIGS]
    jobs = list(dict.fromkeys(attrib + table))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(_job, jobs, chunksize=1))
    print("AUDITW: his original vs W with the audit's corrections; $/yr per account, one account (backtest)\n")
    print("1. Attribution, strict fills (2016-26 time-weighted / HOLDOUT 2024-26):")
    for n in ("His original at $1,300", "W"):
        for s in STEPS:
            k, ev = R[(n, "strict", s)]
            print(f"  {n:<24} {s:<24} n={k:>5} | " + " || ".join(
                f"{f} {ev[f]['2016-26']:>7,.0f} / {ev[f]['HOLDOUT']:>7,.0f}" for f in FIRMS))
    print("\n2. Corrected table (C1-C5); SEARCH / VALIDATE / HOLDOUT | 2016-26 (ratio vs his original at $1,300, same fills)")
    for fill in FILLS:
        print(f"== fills: {fill}")
        base = R[("His original at $1,300", fill, "all (C1-C5)")][1]
        for n in CONFIGS:
            k, ev = R[(n, fill, "all (C1-C5)")]
            cells = []
            for f in FIRMS:
                e = ev[f]
                ratio = e["2016-26"] / base[f]["2016-26"] if base[f]["2016-26"] > 0 else math.nan
                cells.append(f"{f} {e['SEARCH']:>7,.0f} / {e['VALIDATE']:>7,.0f} / {e['HOLDOUT']:>7,.0f} | "
                             f"{e['2016-26']:>7,.0f} (x{ratio:.2f})")
            print(f"  {n:<24} n={k:>5} | " + " || ".join(cells))
        print()
    w = R[("W", "strict", "all (C1-C5)")][1]
    b = R[("His original at $1,300", "strict", "all (C1-C5)")][1]
    ok = all(w[f][k] >= 1.2 * b[f][k] and w[f][k] > 0 for f in FIRMS for k in ("2016-26", "HOLDOUT"))
    print(f"Decision part 1 (W >= +20% over his original at $1,300 on both firms, 2016-26 and HOLDOUT, strict, C1-C5): "
          f"{'YES' if ok else 'NO'}")
    print(f"Per-account cost at 5 Lucid accounts would be ${API['Lucid'] / 5:.2f}/month instead of ${API['Lucid']:.2f} (not applied).")


if __name__ == "__main__":
    main()
