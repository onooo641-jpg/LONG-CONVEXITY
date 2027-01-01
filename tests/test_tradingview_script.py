"""Runs the TradingView script (00_JX_START_HERE/TRADINGVIEW_SCRIPT.txt) line by line on 1-minute bars and compares its trades with the backtest's day table.
Needs the script reader: uv run --with pynescript pytest -q -s tests/test_tradingview_script.py"""
import math
import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
import pandas as pd
import pytest

ROOT = Path("/home/user/LONG-CONVEXITY") if os.environ.get("TV_SCRIPT") else Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("TV_SCRIPT", ROOT / "00_JX_START_HERE/TRADINGVIEW_SCRIPT.txt")).read_text()


def test_no_line_starts_with_a_space():
    """a phone's paste pushes lines right; that breaks any script that needs indents"""
    assert not [x for x in SRC.splitlines() if x[:1].isspace()] and "=>" not in SRC and SRC.isascii()


def py(n):
    k = type(n).__name__
    if k == "Name":
        return {"na": "NA"}.get(n.id, "v_" + n.id)
    if k == "Constant":
        return repr(n.value)
    if k == "Attribute":
        return f"{py(n.value)}.{n.attr}"
    if k == "BinOp":
        return f"({py(n.left)} {dict(Add='+', Sub='-', Mult='*', Div='/')[type(n.op).__name__]} {py(n.right)})"
    if k == "UnaryOp":
        return f"({dict(Not='not ', USub='-')[type(n.op).__name__]}{py(n.operand)})"
    if k == "BoolOp":
        return "(" + f" {type(n.op).__name__.lower()} ".join(map(py, n.values)) + ")"
    if k == "Compare":
        o = dict(LtE="<=", GtE=">=", Lt="<", Gt=">", Eq="==", NotEq="!=")
        return "(" + py(n.left) + "".join(f" {o[type(a).__name__]} {py(b)}" for a, b in zip(n.ops, n.comparators)) + ")"
    if k == "Conditional":
        return f"({py(n.body)} if {py(n.test)} else {py(n.orelse)})"
    if k == "Call":
        f = "isna" if type(n.func).__name__ == "Name" and n.func.id == "na" else py(n.func)
        return f + "(" + ", ".join((f"{a.name}=" if a.name else "") + py(a.value) for a in n.args) + ")"
    raise AssertionError(k)


def program():
    ast = pytest.importorskip("pynescript.ast")
    once, each = [], []
    for s in ast.parse(SRC).body:
        k = type(s).__name__
        if k == "Expr":
            each.append(py(s.value))
        elif s.target.id in ("marketOpen", "daytime", "count", "span", "dayBefore", "spans", "middle"):    # half-hour bars: each day from 09:30 to its last bar before 16:00, half days included, median of the last 20 days
            continue
        elif s.target.id == "med":                                     # done from half-hour bars below
            assert SRC.count('med = request.security(syminfo.tickerid, "30", middle, lookahead = barmerge.lookahead_on)') == 1 and "marketOpen = m == 570" in SRC and "daytime = m >= 570 and m < 960" in SRC
            assert "dayBefore = ta.valuewhen(daytime, span, 1)" in SRC and all(f"ta.valuewhen(marketOpen, dayBefore, {i})" in SRC for i in range(20))
        else:
            (once if getattr(s, "mode", None) is not None else each).append(f"v_{s.target.id} = {py(s.value)}")
    return "\n".join(once), "\n".join(each)


@pytest.mark.parametrize("whole_day", [False, True])
def test_same_trade_as_backtest(whole_day):
    f, old = ROOT / "data/raw/NQ_v_0_1m_2026-10-29_2026-11-29.parquet", ROOT / "data/raw/NQ_v_0_1m_2023_2026.parquet"
    if not (f.exists() and old.exists()):
        pytest.skip("no price files here")
    once, each = (compile(x, "script", "exec") for x in program())
    sys.path.insert(0, str(ROOT / "scripts"))
    from newdays_20261229 import table
    b = pd.concat([pd.read_parquet(x)[["ts", "open", "high", "low", "close"]] for x in (old, f)]).drop_duplicates("ts").sort_values("ts")
    b = b[b.ts >= "2025-09-01"].reset_index(drop=True)
    _, want = table(b, "2025-11-15", "2027-01-01", float(b.close.iloc[-1]))
    t = b.ts.dt.tz_convert("America/New_York")
    b["m"], b["day"] = t.dt.hour * 60 + t.dt.minute, t.dt.date
    r = b[(b.m >= 570) & (b.m < 960)].groupby("day").agg(h=("high", "max"), l=("low", "min"))
    n_bars = b[(b.m >= 570) & (b.m < 960)].groupby("day").size()
    med = (r.h - r.l).rolling(20).median().shift(1)
    b = b[b.ts >= "2025-10-20"] if whole_day else b[(b.m >= 570) & (b.m < 960)]          # a CFD chart runs day and night
    med = med.to_dict()
    labels, alerts, box = [], [], {}
    keep = lambda *a, **k: "x"
    any_ = type("A", (), {"__getattr__": lambda s, n: "x"})()
    g = dict(NA=np.nan, isna=lambda x: x != x, v_time=None, v_hour=lambda *a: g["v_minutes"] // 60, v_minute=lambda *a: g["v_minutes"] % 60, v_indicator=keep, v_fill=keep, v_plot=keep,
             v_input=NS(bool=lambda d, *a: d, float=lambda d, *a: d), v_timeframe=NS(period="1"), v_math=NS(abs=abs, max=max, min=min, floor=lambda x: x if x != x else math.floor(x)), v_barstate=NS(isconfirmed=True), v_position=any_,
             v_str=NS(tostring=lambda x, f: format(x, f".{len(f.partition('.')[2])}f")), v_alertcondition=lambda c, n, m: alerts.append(n) if c else None,
             v_label=NS(new=lambda i, y, text, **k: labels.append((g["day"], text)) or 1), v_table=NS(new=keep, cell=lambda i, a, c, text, **k: box.__setitem__(g["day"], text)))
    g["v_color"] = type("C", (), {"__getattr__": lambda s, n: "c", "new": lambda s, *a: "c"})()
    g["v_plot"] = type("P", (), {"__call__": lambda s, *a: "p", "style_linebr": "l"})()
    exec(once, g)
    got, near = {}, {}
    for day, mi, o, h, lo, c in zip(b.day, b.m, b.open, b.high, b.low, b.close):
        g.update(day=day, v_minutes=mi, v_open=o, v_high=h, v_low=lo, v_close=c, v_med=med.get(day, np.nan), v_bar_index=0)
        exec(each, g)
        if g["v_take"]:
            got[day] = [g["v_entry"], g["v_stopSize"], g["v_dir"], g["v_clean"], np.nan]
        if g["v_state"] == 1 and g["v_nearStop"]:
            assert box[day].endswith("check MT5)")
        if g["v_ended"]:
            near[max(got)] = g["v_worst"] / g["v_stopSize"], g["v_lost"], labels[-1][1]
            got[max(got)][4] = -1. if g["v_lost"] else 8. if g["v_won"] else g["v_points"] / g["v_stopSize"]
    j = want.set_index("day").join(pd.DataFrame(got, index=["e", "s", "d", "cl", "res"]).T, how="left")
    x, y, k = j.pts / j.S, j.res, j.res.notna()
    print(f"\n{len(j)} days: entry same {np.isclose(j.px, j.e).sum()}, clean number same {np.isclose(j.eff, j.cl).sum()}, stop size within 2% {(abs(j.s / j.S - 1) < .02).sum()} (largest gap {abs(j.s / j.S - 1).max():.1%}); "
          f"result within half a stop {(abs(x - y) < .5).sum()}; another kind of ending {((x == -1) != (y == -1)).sum()}; half days without a closing label {(~k).sum()}; sums {x[k].sum():.1f} / {y.sum():.1f}")
    print(labels[-2:], box[max(box)], len(alerts))
    plans = {d: x for d, x in labels if " lots " in x}
    assert set(plans) == set(got) and all(float(x.split(" lots ")[1].split()[0]) == math.floor(140 / (got[d][1] * 20) * 100) / 100 for d, x in plans.items())   # FundingPips: 1 lot = $20 a point
    print("lots shown:", min(float(x.split(" lots ")[1].split()[0]) for x in plans.values()), "to", max(float(x.split(" lots ")[1].split()[0]) for x in plans.values()))
    safe = {d: v for d, v in near.items() if not v[1]}
    print(f"ended without a stop: {len(safe)}, of these warned because the price came close to the stop: {sum(v[0] >= .85 for v in safe.values())}")
    assert all(("check MT5" in v[2]) == (v[0] >= .85) for v in safe.values()) and any(v[0] >= .85 for v in safe.values()) and not any("check MT5" in v[2] for v in near.values() if v[1])
    assert len(j) > 200 and np.allclose(j.px, j.e) and np.allclose(j.eff, j.cl)
    assert abs(j.s / j.S - 1).max() < .06                                 # the script's daily range includes the last five minutes, the bot's doesn't
    odd = [d for d in j.index[((x == -1) != (y == -1)) | ((x == 8) != (y == 8))]]            # stopped or target: the same days
    short = set(n_bars.index[n_bars < 300])                                # on a half day a CFD chart goes on after the bot has closed
    print("ends differently:", odd, "| half days:", len(short & set(j.index)))
    assert not odd or whole_day and set(odd) <= short and len(odd) <= 1
    assert (~k).sum() <= (0 if whole_day else 5) and (abs(x - y)[k] < .5).mean() > .95 and len(alerts) == 2 * len(got) - (~k).sum()
