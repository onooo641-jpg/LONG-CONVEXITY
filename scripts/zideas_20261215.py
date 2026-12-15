# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ZIDEAS: 21 ways to raise Z's profit on one LucidFlex 50K (docs/PREREG_ZIDEAS_20261215.md).

    uv run python -m scripts.zideas_20261215 | tee docs/jx_runs/zideas_20261215.txt
"""
from __future__ import annotations

import dataclasses as dc
import functools
import json
import multiprocessing as mp
from pathlib import Path

import numpy as np
import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
import scripts.stream_pool_832_20261201 as SP
from backtest.engine import BacktestConfig, simulate
from backtest.recycle import Policy, recycle
from bridge.signals import FRIEND_VARIANTS
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
A = C875.A
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
RISK = 1300.0
BASE_EXPECT = ((1325, 2981, 5794), 2402)
W_KW = dict(FRIEND_VARIANTS["ltf_sweep#868W"])
NY = "America/New_York"
_orig = dict(eval=L.eval_phase, funded=L.funded_phase, live=P879._orig_live, recycle=L.recycle)
L.live_phase = P879._orig_live
_B: dict = {}
_X: dict = {}


# ---------------------------------------------------------------- books
def _bars(mk):
    b = C875._bars() if mk == "NQ" else SP.bars(mk)
    return b[b.ts >= pd.Timestamp("2015-12-01", tz="UTC")].reset_index(drop=True)


def _book(mk, kw, late, cfgx=None, runner_r=None):
    bars = _bars(mk)
    o = generate_orders(bars, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True))
    o = A.snap_orders(o)
    if runner_r is not None and len(o):
        o = o.copy()
        risk = (o["entry_price"] - o["stop_price"]).abs()
        o["runner_target"] = o["entry_price"] + o["direction"] * runner_r * risk
    if late and len(o):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
    if mk == "NQ":
        cfg = BacktestConfig(risk_per_trade_usd=RISK, **C875.FILLS)
    else:
        cfg = dc.replace(SP.cfg_for(mk), risk_per_trade_usd=RISK, **C875.FILLS)
    if cfgx:
        cfg = dc.replace(cfg, **cfgx)
    t = M._filled(simulate(o, bars, cfg))
    t = t.assign(market=mk)
    return t.sort_values("exit_ts").reset_index(drop=True)


BOOKS = {
    "Z": ("NQ", {}, None, None), "W": ("NQ", W_KW, None, None),
    "ES": ("ES", {}, None, None), "YM": ("YM", {}, None, None),
    "T0.75": ("NQ", {"target_r": 0.75}, None, None), "T1.25": ("NQ", {"target_r": 1.25}, None, None),
    "T1.5": ("NQ", {"target_r": 1.5}, None, None),
    "PART": ("NQ", {}, {"scale_out_fraction": 0.5, "runner_stop_offset": 0.0}, 2.0),
}


def build(key):
    name, late = key
    mk, kw, cfgx, rr = BOOKS[name]
    return key, _book(mk, kw, late, cfgx, rr)


# ---------------------------------------------------------------- market facts known before the session
def daily_facts():
    b = _bars("NQ")
    et = b["ts"].dt.tz_convert(NY)
    mins = et.dt.hour * 60 + et.dt.minute
    rth = b[(mins >= 570) & (mins < 960)].assign(d=et.dt.date)
    g = rth.groupby("d").agg(hi=("high", "max"), lo=("low", "min"), op=("open", "first"), cl=("close", "last"))
    g["rng"] = g["hi"] - g["lo"]
    prev = g["rng"].shift(1)
    med60 = g["rng"].shift(1).rolling(60).median()
    p80 = g["rng"].shift(1).rolling(60).quantile(0.8)
    gap = (g["op"] / g["cl"].shift(1) - 1).abs()
    return pd.DataFrame({"volf": (med60 / prev).clip(upper=1.0), "hivol": prev > p80, "gap": gap > 0.01})


def fomc_days():
    mon = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                       "September", "October", "November", "December"], 1)}
    out = set()
    for x in json.loads(Path("data/public/fomc_hist.json").read_text()):
        out.add(pd.Timestamp(x["year"], mon[x["month_end"]], x["day_end"]).date())
    # cross-month meetings the 2016-20 page parser missed ("January 31-February 1"): decision days from the same pages
    out |= {pd.Timestamp(d).date() for d in ("2017-02-01", "2017-11-01", "2018-08-01", "2019-05-01")}
    for x in json.loads(Path("data/public/fomc_calendar.json").read_text())["meetings"]:
        if x["year"] >= 2021 and (x["day_start"] != x["day_end"] or x["month_start"] != x["month_end"]):
            out.add(pd.Timestamp(x["year"], mon[x["month_end"]], x["day_end"]).date())  # two-day meetings (minutes dates are single days)
    return out


def shadow_ok(t, n):
    """For each trade: sum of the last n trades (by exit) that closed before its entry is > 0."""
    ex = t.sort_values("exit_ts")
    cum = np.concatenate([[0.0], np.cumsum(ex["net_pnl"].to_numpy())])
    ext = ex["exit_ts"].to_numpy()
    k = np.searchsorted(ext, t["entry_ts"].to_numpy(), side="left")  # closed strictly before entry
    s = cum[k] - cum[np.maximum(k - n, 0)]
    return (s > 0) & (k >= n)


# ---------------------------------------------------------------- exit re-simulation (E3, E4)
_NQ: dict = {}


def resim(t, be_r=None, tstop=None):
    if not _NQ:
        b = _bars("NQ")
        _NQ.update(ts=b["ts"].dt.tz_convert("UTC").dt.tz_localize(None).to_numpy(), hi=b["high"].to_numpy(), lo=b["low"].to_numpy(), cl=b["close"].to_numpy())
    ts, hi, lo, cl = _NQ["ts"], _NQ["hi"], _NQ["lo"], _NQ["cl"]
    rows = []
    for _, r in t.iterrows():
        d = int(r["direction"])
        e, stop, tgt, n = float(r["entry_fill"]), float(r["stop_price"]), float(r["target_price"]), int(r["contracts"])
        R = abs(e - stop)
        i0 = int(np.searchsorted(ts, np.datetime64(r["entry_ts"].tz_convert("UTC").tz_localize(None)), side="left"))
        i1 = int(np.searchsorted(ts, np.datetime64(r["exit_ts"].tz_convert("UTC").tz_localize(None)), side="left"))
        if i1 <= i0 or R <= 0:
            rows.append(r)
            continue
        cur, armed, out = stop, False, None
        tdead = r["entry_ts"] + pd.Timedelta(minutes=tstop) if tstop else None
        worst = 0.0
        for j in range(i0 + 1, i1 + 1):
            adverse = (e - lo[j]) if d == 1 else (hi[j] - e)
            if armed and ((d == 1 and lo[j] <= cur) or (d == -1 and hi[j] >= cur)):
                worst = max(worst, min(adverse, abs(e - cur)))
                out = (j, cur - d * 0.25, "be_stop")
                break
            worst = max(worst, adverse)
            if j == i1:
                break  # original exit bar: original result stands
            if tdead is not None and pd.Timestamp(ts[j], tz="UTC") >= tdead:
                out = (j, cl[j], "time_stop")
                break
            if be_r is not None and not armed and ((d == 1 and hi[j] >= e + be_r * R) or (d == -1 and lo[j] <= e - be_r * R)):
                armed, cur = True, e
        if out is None:
            rows.append(r)
            continue
        j, px, why = out
        pts = (px - e) * d
        r = r.copy()
        r["exit_ts"], r["exit_price"], r["exit_reason"] = pd.Timestamp(ts[j], tz="UTC"), px, why
        r["points"], r["gross_pnl"] = pts, pts * 2.0 * n
        r["mae_usd"] = min(float(r["mae_usd"]), max(0.0, worst) * 2.0 * n)
        rows.append(r)
    return pd.DataFrame(rows).sort_values("exit_ts").reset_index(drop=True)


# ---------------------------------------------------------------- variants -> (eval book, funded book, size_fn, gate, live)
def first_fill(*books):
    u = pd.concat(books, ignore_index=True).sort_values("entry_ts", kind="stable")
    u = u.drop_duplicates("trading_date", keep="first")
    return u.sort_values("exit_ts").reset_index(drop=True)


def rescale(t, f):
    n0 = t["contracts"].to_numpy().astype(int)
    n1 = np.maximum(1, np.ceil(n0 * f - 1e-9)).astype(int)
    k = n1 / np.maximum(n0, 1)
    return t.assign(contracts=n1, gross_pnl=t["gross_pnl"] * k, net_pnl=t["net_pnl"] * k, mae_usd=t["mae_usd"] * k,
                    mfe_usd=t["mfe_usd"] * k)


def size_fundroom(funded, account, rules):
    if not funded:
        return 1.0
    room = account.balance - account.floor(rules.funded_loss_limit, rules.mll_locks_at, rules.lock_level, rules.static_dd)
    return 0.5 if room < 2 * RISK else 1.0


class Streak:
    def __init__(self):
        self.last = {}

    def __call__(self, funded, account, rules):
        k = id(account)
        prev = self.last.get(k)
        self.last[k] = account.balance
        return 0.5 if prev is not None and account.balance < prev else 1.0


VARIANTS = ["base", "A1 FUNDROOM", "A2 STREAK", "A3 VOLSIZE", "B1 FOMC", "B2 HIVOL", "B3 GAP", "B4 EQUITY",
            "C1 W->Z", "C2 Z->W", "D1 +ES", "D2 +ES+YM", "E1 TGT0.75", "E1 TGT1.25", "E1 TGT1.5", "E2 PARTIAL",
            "E3 BE0.5", "E4 TIME60", "E4 TIME120", "F1 RESTART", "F2 NOLIVE"]


def make(v, late):
    Z = _B[("Z", late)]
    fz = _X["facts"]
    d = Z["trading_date"].map(lambda x: x)
    spec = dict(e=Z, f=None, size=None, gate=None, live=True)
    if v == "A1 FUNDROOM":
        spec["size"] = size_fundroom
    elif v == "A2 STREAK":
        spec["size"] = "streak"
    elif v == "A3 VOLSIZE":
        f = d.map(fz["volf"]).fillna(1.0).to_numpy()
        spec["e"] = rescale(Z, f)
    elif v == "B1 FOMC":
        spec["e"] = Z[~d.isin(_X["fomc"])].reset_index(drop=True)
    elif v == "B2 HIVOL":
        spec["e"] = Z[~d.map(fz["hivol"]).fillna(False).astype(bool)].reset_index(drop=True)
    elif v == "B3 GAP":
        spec["e"] = Z[~d.map(fz["gap"]).fillna(False).astype(bool)].reset_index(drop=True)
    elif v == "B4 EQUITY":
        zc = C850.recost(Z, "A")
        spec["e"] = Z[shadow_ok(zc, 20)].reset_index(drop=True)
    elif v == "C1 W->Z":
        spec["e"], spec["f"] = _B[("W", late)], Z
    elif v == "C2 Z->W":
        spec["f"] = _B[("W", late)]
    elif v == "D1 +ES":
        spec["e"] = first_fill(Z, _B[("ES", late)])
    elif v == "D2 +ES+YM":
        spec["e"] = first_fill(Z, _B[("ES", late)], _B[("YM", late)])
    elif v.startswith("E1 TGT"):
        spec["e"] = _B[("T" + v[6:], late)]
    elif v == "E2 PARTIAL":
        spec["e"] = _B[("PART", late)]
    elif v == "E3 BE0.5":
        spec["e"] = _X[("BE", late)]
    elif v.startswith("E4 TIME"):
        spec["e"] = _X[(v[3:], late)]
    elif v == "F1 RESTART":
        zc = C850.recost(Z, "A")
        spec["gate"] = pd.Series(shadow_ok(zc, 10), index=Z.index)
    elif v == "F2 NOLIVE":
        spec["live"] = False
    return spec


def job(args):
    v, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    s = make(v, late)
    prep = lambda t: M.capped(M.window(C850.recost(t, "A"), w), dll)  # noqa: E731
    te = prep(s["e"])
    tf = prep(s["f"]) if s["f"] is not None else None
    L.recycle = functools.partial(_orig["recycle"], size_fn=(Streak() if s["size"] == "streak" else s["size"])) \
        if s["size"] else _orig["recycle"]
    if tf is not None:
        L.funded_phase = lambda t, start: _orig["funded"](tf, start)
        L.live_phase = lambda t, start: _orig["live"](tf, start)
    else:
        L.funded_phase, L.live_phase = _orig["funded"], _orig["live"]
    if s["gate"] is not None:
        ok_ts = set(C850.recost(s["e"], "A").loc[s["gate"].to_numpy(), "entry_ts"])
        te = te.assign(_ok=te["entry_ts"].isin(ok_ts))

        def gated(t, start):
            cand = t[t["_ok"] & ((t["entry_ts"] > start) if start is not None else True)]
            if cand.empty:
                return None, pd.DataFrame(columns=["ts", "event", "delta"])
            return _orig["eval"](t, cand["entry_ts"].iloc[0] - pd.Timedelta(microseconds=1))
        L.eval_phase = gated
    else:
        L.eval_phase = _orig["eval"]
    try:
        rows, n, _ = L.plan([te] if len(te) else [], False, True, s["live"])
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, len(te))
    return args, (P877.fx(yr) - CT, cash, len(te))


def resim_job(key):
    kind, late = key
    Z = _B[("Z", late)]
    if kind == "BE":
        return key, resim(Z, be_r=0.5)
    return key, resim(Z, tstop=int(kind[4:]))


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    keys = [(b, lt) for b in BOOKS for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, keys, chunksize=1))
    _X["facts"] = daily_facts()
    _X["fomc"] = fomc_days()
    with mp.get_context("fork").Pool(4) as pool:
        _X.update(pool.map(resim_job, [(k, lt) for k in ("BE", "TIME60", "TIME120") for lt in (False, True)], chunksize=1))
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=2))
    V = {(v, w): (min(R[(v, False, w)][0], R[(v, True, w)][0]), max(R[(v, False, w)][1], R[(v, True, w)][1]),
                  R[(v, False, w)][2]) for v in VARIANTS for w in WINS}
    print("ZIDEAS: Z on ONE LucidFlex 50K; $/yr after FX and CrossTrade (worse of on-time / 1 min late), worst cash, "
          "trades in window (on-time)\n")
    print(f"  FOMC decision days used: {len(_X['fomc'])}; facts days: {len(_X['facts'])}")
    for k in ("BE", "TIME60", "TIME120"):
        z = _X[(k, False)]
        print(f"  {k}: exits changed on {(z['exit_reason'].isin(['be_stop', 'time_stop'])).sum()} of {len(z)} trades")
    print(f"\n  {'variant':<13}" + "".join(f"{w:>24}" for w in WINS) + f"{'worst cash':>12}  verdict")
    base = {w: V[("base", w)][0] for w in WINS}
    bcash = max(V[("base", w)][1] for w in WINS)
    ok_base = tuple(round(base[w]) for w in WINS) == BASE_EXPECT[0] and round(bcash) == BASE_EXPECT[1]
    passed = []
    for v in VARIANTS:
        cash = max(V[(v, w)][1] for w in WINS)
        good = v != "base" and all(base[w] > 0 and V[(v, w)][0] >= 1.05 * base[w] for w in WINS) and cash <= 1.2 * bcash
        if good:
            passed.append(v)
        tag = "" if v == "base" else ("PASS -> Stage 2" if good else "fail")
        print(f"  {v:<13}" + "".join(f"  ${V[(v, w)][0]:>8,.0f} {V[(v, w)][0] / base[w] - 1 if base[w] else 0:>+6.0%} n{V[(v, w)][2]:>4}"
                                     for w in WINS) + f"{cash:>12,.0f}  {tag}")
    print(f"\n  base reproduces ZLEVERS R1300: {'YES' if ok_base else 'NO (run void)'}")
    print(f"VERDICT ZIDEAS Stage 1: {', '.join(passed) if passed else 'no variant passes'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
