"""#880 cancel the entry once price reaches the target first (docs/PREREG_880_CANCEL_TARGET_FIRST_20261208.md).

    uv run python -m scripts.cancel_880_20261208 | tee docs/jx_runs/cancel_880_20261208.txt
"""
from __future__ import annotations

import dataclasses as dc
import multiprocessing as mp
from pathlib import Path

import pandas as pd

import scripts.friend_combo_875_20261203 as C875  # AUDITW model; sets --lucid-cons 0.40 --mae-dll
from backtest.engine import BacktestConfig, simulate
from bridge.signals import FRIEND_VARIANTS
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

A, M = C875.A, C875.M
PUB = Path(__file__).resolve().parent.parent / "data" / "public"
STRATS = {"W": dict(FRIEND_VARIANTS["ltf_sweep#868W"]), "orig": {}}
RISK = 1300
WINS = C875.WINS
KEY = ["entry_ts", "direction", "entry_fill"]
_BARS = None


def book(kw, late, cancel, fbt="certain_only"):
    o = A.snap_orders(generate_orders(_BARS, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
    if late and len(o):
        o = o.assign(valid_from=o["valid_from"] + pd.Timedelta(minutes=1))
    cfg = BacktestConfig(risk_per_trade_usd=RISK, entry_fill_mode="through", exit_fill_mode="through",
                         fill_bar_target=fbt, cancel_if_target_first=cancel)
    return M._filled(simulate(o, _BARS, cfg)).sort_values("exit_ts").reset_index(drop=True)


def verdicts(model):
    m = pd.read_csv(PUB / "fillbar_b_minutes.csv")
    v = pd.read_csv(PUB / "fillbar_b_verdicts_nq.csv")
    j = m.merge(v[["model", "i", "verdict"]], on=["model", "i"])
    j = j[j.model == model]
    j["minute"] = pd.to_datetime(j["minute"], utc=True)
    return {(r.minute, int(r.direction), float(r.entry)): r.verdict for r in j.itertuples()}


def tick_true(model, kw, k1, k2):
    """K1 on-time book; same-minute cases (in K1, not in K2) settled by the Databento verdict."""
    amb = k1.merge(k2[KEY], on=KEY, how="left", indicator=True)
    amb = amb[amb["_merge"] == "left_only"].drop(columns="_merge")
    allow = book(kw, False, "prior_bars", fbt="allow")
    vd = verdicts(model)
    keep, swap, stats = [], [], {"TAF": 0, "FAT": 0, "none": 0}
    for r in amb.itertuples():
        # the limit price sits at the snapped entry; the fill price may include slippage, so match on the order's level
        key = (r.entry_ts.floor("min"), int(r.direction), float(r.entry_price)) if hasattr(r, "entry_price") else None
        v = vd.get(key, "none") if key else "none"
        stats[v if v in stats else "none"] += 1
        if v == "TAF":
            swap.append((r.entry_ts, r.direction))
    base = k2.copy()
    if swap:
        a = allow.set_index(["entry_ts", "direction"])
        add = a.loc[[s for s in swap if s in a.index]].reset_index()
        base = pd.concat([base, add])
    return base.sort_values("exit_ts").reset_index(drop=True), stats


def job(args):
    s, k = args
    kw = STRATS[s]
    if k == "K3":
        k1, k2 = book(kw, False, "prior_bars"), book(kw, False, "prior_and_fill_bar")
        on, st = tick_true(s, kw, k1, k2)
        late = book(kw, True, "prior_and_fill_bar")
    else:
        cancel = {"K0": "off", "K1": "prior_bars", "K2": "prior_and_fill_bar"}[k]
        on, late, st = book(kw, False, cancel), book(kw, True, cancel), None
    ev = [C875._ev(on), C875._ev(late)]
    worst = {f: {w: min(ev[0][f][w], ev[1][f][w]) for w in WINS} for f in C875.FIRMS}
    return args, (worst, len(on), st, on[KEY + ["net_pnl"]] if k in ("K0", "K2") else None)


def main() -> int:
    global _BARS
    _BARS = C875._bars()
    print("#880 cancel the entry once the target trades first; $1,300; corrected model, certain_only; "
          "worse of on-time and 1 min late; $/yr SEARCH / VALIDATE / HOLDOUT\n")
    jobs = [(s, k) for s in STRATS for k in ("K0", "K1", "K2", "K3")]
    with mp.get_context("fork").Pool(3) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    for s in STRATS:
        print(f"{s}:")
        k0 = R[(s, "K0")]
        for k in ("K0", "K1", "K2", "K3"):
            ev, n, st, _ = R[(s, k)]
            extra = f" | verdicts used {st}" if st else ""
            print(f"  {k} trades {n:>5} ({n / k0[1] - 1:+.0%}) | " + " || ".join(
                f"{f} " + " / ".join(f"{ev[f][w]:>7,.0f}" for w in WINS) for f in C875.FIRMS) + extra)
        t0, t2 = k0[3], R[(s, "K2")][3]
        gone = t0.merge(t2[KEY], on=KEY, how="left", indicator=True)
        gone = gone[gone["_merge"] == "left_only"]
        print(f"  cancelled by K2: {len(gone)} trades; their K0 result: mean ${gone.net_pnl.mean():,.0f}, "
              f"total ${gone.net_pnl.sum():,.0f}")
        for f in C875.FIRMS:
            b, k2, k3 = k0[0][f], R[(s, "K2")][0][f], R[(s, "K3")][0][f]
            ok = all(x[w] >= b[w] for x in (k2, k3) for w in ("SEARCH", "VALIDATE")) and k3["HOLDOUT"] >= b["HOLDOUT"]
            print(f"  DECISION {s} at {f}: {'ADOPT the cancel rule (forward log first)' if ok else 'keep current (no cancel)'}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
