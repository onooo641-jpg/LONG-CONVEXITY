"""CFDAUDIT (docs/PREREG_CFDAUDIT_20261218.md): pessimistic fills, bad-tick check and money-source sanity for the CFD shortlist.

Reuses the CFDIMPROVE engine (day-by-day legs, firm_sim2) with its fill walker replaced by `leg_audit`, which with every
switch off gives the same legs as CFDIMPROVE (checked: A0 must reproduce the adopted figures).

    uv run python -u -m scripts.cfdaudit_20261218 | tee docs/jx_runs/cfdaudit_20261218.txt
"""
from __future__ import annotations

import multiprocessing as mp
import os

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

# (H2 first-minute hold, challenge risk) as adopted; expected CFDIMPROVE 2024-26 $/yr
SET = {
    "Finotive 1-Phase Pro 100K": (False, .01, 39806),
    "Finotive 1-Phase 100K": (False, .01, 36102),
    "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": (False, .01, 29080),
    "FundingPips 1-Step Flex 100K": (False, .015, 22896),
    "FunderPro Classic 100K": (False, .015, 29233),
    "WSFunded Ultra 2-Phase 100K": (True, .015, 37646),
    "Funded Squad 1-Step Lite 100K": (True, .01, 20220),
}
VARS = {   # gap, stop slip (frac of px), target through (pts), entry slip (frac), spike rule
    "A0 control": (False, 0.0, 0.0, 0.0, False),
    "A1 stop gaps": (True, 0.0, 0.0, 0.0, False),
    "A2 +stop slip .01%": (True, 1e-4, 0.0, 0.0, False),
    "A3 +target through": (True, 1e-4, 0.25, 0.0, False),
    "A4 +entry slip .005%": (True, 1e-4, 0.25, 5e-5, False),
    "A5 +bad-tick rule": (True, 1e-4, 0.25, 5e-5, True),
}
AUD = dict(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
OPEN = {}
SPIKE_X = 8.0


def leg_audit(arrs, e0, last, px, d, S, k, h1):
    h, l, c, ts = arrs
    o = OPEN[id(h)]
    gap, ss, th, es, spike = AUD["gap"], AUD["ss"], AUD["th"], AUD["es"], AUD["spike"]
    p0 = px
    px = px + d * es * p0
    stop, tgt = px - d * S, px + d * k * S
    worst = best = 0.0
    j = e0 + 1
    if j > last:
        return dict(x=e0, xp=c[e0], pts=0.0, mae=0.0, mfe=0.0, kind="none", viol=False)
    if h1:
        if CI.EMERG < 9:
            raise RuntimeError("audit covers the H2 hold only")
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        worst, best = max(adv, 0.0), max(fav, 0.0)
        r = (c[j] - px) * d
        if r <= -S or r >= k * S or j == last:
            if r <= -S:
                r -= ss * p0
            return dict(x=j, xp=px + d * r, pts=r, mae=max(worst, -r), mfe=best, kind="min1", viol=False)
        j += 1
    med = None
    while j <= last:
        hit_s = (l[j] <= stop) if d > 0 else (h[j] >= stop)
        hit_t = (h[j] >= tgt + th) if d > 0 else (l[j] <= tgt - th)
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        if hit_s:
            xp = stop
            if gap and ((d > 0 and o[j] < stop) or (d < 0 and o[j] > stop)):
                xp = o[j]
            xp -= d * ss * p0
            pts = (xp - px) * d
            mae = max(worst, min(adv, S)) if not (gap or ss) else max(worst, -pts)
            return dict(x=j, xp=xp, pts=pts, mae=mae, mfe=max(best, fav, 0.0), kind="stop",
                        viol=(not h1 and j == e0 + 1))
        worst, best = max(worst, adv), max(best, fav)
        if hit_t:
            if spike:
                if med is None:
                    med = float(np.median(h[e0 + 1:last + 1] - l[e0 + 1:last + 1]))
                if med > 0 and (h[j] - l[j]) > SPIKE_X * med:
                    pts = -S - ss * p0
                    return dict(x=j, xp=px + d * pts, pts=pts, mae=max(worst, -pts), mfe=best, kind="spike", viol=False)
            return dict(x=j, xp=tgt, pts=k * S, mae=worst, mfe=max(best, k * S), kind="target",
                        viol=(not h1 and j == e0 + 1))
        j += 1
    return dict(x=last, xp=c[last], pts=(c[last] - px) * d, mae=worst, mfe=best, kind="close", viol=False)


_G = {}


def own_money(recs, rules, lev, lo, hi):
    tf = CI.frame(recs, rules, lev, .01)
    t = tf[(tf.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (tf.entry_ts < pd.Timestamp(hi, tz="UTC"))]
    yrs = (pd.Timestamp(hi) - pd.Timestamp(lo)).days / 365.25
    s = np.r_[0.0, t.net_pnl.cumsum().to_numpy()]
    dd = float((np.maximum.accumulate(s) - s).max())
    return s[-1] / yrs, dd


def one(n):
    c, c13 = _G["c"], _G["c13"]
    h2, er, exp = SET[n]
    choice = CI.choices()[n]
    rules, _, _, _ = F3.P[n]
    lev = CI.LEV[n]
    lines = [f"== {n}  {choice[0][0]}{choice[0][1]} f{choice[1]} k{choice[2]}  lev {lev}  eval risk {er:.2%}"
             + ("  H2 hold" if h2 else "")]
    base = None
    lo24 = np.datetime64("2024-01-01")
    for tag, (gap, ss, th, es, spike) in VARS.items():
        AUD.update(gap=gap, ss=ss, th=th, es=es, spike=spike)
        r = CI.score(n, c, c13, choice, h2, False, er)
        y = r["24-26"][0]
        if base is None:
            base = y
            if round(y) != exp:
                lines.append(f"    A0 MISMATCH: {y:,.0f} vs expected {exp:,}")
        recs = CI.days(c, choice, h2, False)
        kinds = pd.Series([g["kind"] for ent, S, px, legs, ts in recs if ent >= lo24 for g in legs]).value_counts()
        frac = y / base if base > 0 else np.nan
        lines.append(f"    {tag:22s} " + " / ".join(f"{r[w][0]:>8,.0f}" for w in CI.WINS)
                     + f"  13-15 {r['13'][0]:>8,.0f}  cash {r['24-26'][1]:>6,.0f}  vs A0 {frac:>5.0%}"
                     + f"  24-26 exits: " + " ".join(f"{k} {v}" for k, v in kinds.items()))
        if tag.startswith(("A0", "A5")):
            om = {w: own_money(recs, rules, lev, lo, hi) for w, (lo, hi) in CI.WINS.items()}
            lines.append("        S1 own $100K at 1% (no firm) $/yr: " + " / ".join(f"{om[w][0]:>8,.0f}" for w in CI.WINS)
                         + f"   worst drawdown {max(v[1] for v in om.values()):,.0f}")
            tf = CI.frame(recs, rules, lev, .01)
            te = CI.frame(recs, rules, lev, er) if er != .01 else None
            yr, dip, buys, pays, ev = CI.firm_sim2(tf, rules, *CI.WINS["24-26"], te=te, events=True)
            yrs = (pd.Timestamp(CI.WINS["24-26"][1]) - pd.Timestamp(CI.WINS["24-26"][0])).days / 365.25
            pos = sum(a for _, a in ev if a > 0)
            split = rules["funded"]["split"]
            lines.append(f"        S2 2024-26: accounts bought {buys / yrs:.1f}/yr, payouts {pays / yrs:.1f}/yr, average payout"
                         f" {pos / max(pays, 1):,.0f}, fees {-sum(a for _, a in ev if a < 0) / yrs:,.0f}/yr;"
                         f" (payouts/split) / own-money profit = {pos / split / yrs / max(om['24-26'][0], 1):.2f}")
    return "\n".join(lines)


def main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = leg_audit
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    for cc in (c, c13):
        OPEN[id(cc["arrs"][0])] = cc["b"]["open"].to_numpy(float)
    _G.update(c=c, c13=c13)
    print("CFDAUDIT: per account $/yr 16-20 / 21-23 / 24-26 after split and FX; each variant adds to the one above.\n")
    with mp.get_context("fork").Pool(min(len(SET), os.cpu_count() or 4)) as p:
        for out in p.map(one, list(SET)):
            print(out + "\n")


def cash_one(n):
    """Context for the CFD vs futures table: cash = max hole 2021-26 (the futures tables' basis), A0 and A5."""
    c = _G["c"]
    h2, er, _ = SET[n]
    choice = CI.choices()[n]
    rules, _, _, _ = F3.P[n]
    lev = CI.LEV[n]
    out = []
    for tag in ("A0 control", "A5 +bad-tick rule"):
        gap, ss, th, es, spike = VARS[tag]
        AUD.update(gap=gap, ss=ss, th=th, es=es, spike=spike)
        recs = CI.days(c, choice, h2, False)
        tf = CI.frame(recs, rules, lev, .01)
        te = CI.frame(recs, rules, lev, er) if er != .01 else None
        y24 = CI.firm_sim2(tf, rules, *CI.WINS["24-26"], te=te)[0]
        y21, dip = CI.firm_sim2(tf, rules, "2021-01-01", CI.WINS["24-26"][1], te=te)[:2]
        out.append(f"{y24:>8,.0f} {dip:>7,.0f} {y24 / dip:>6.1f}x")
    return f"  {n:54s} " + "   ".join(out)


def cash_main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = leg_audit
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
    _G.update(c=c)
    print("CFDAUDIT cash context: 2024-26 $/yr, cash = max hole 2021-26, ROI; quoted fills (A0) then pessimistic (A5).\n")
    with mp.get_context("fork").Pool(min(len(SET), os.cpu_count() or 4)) as p:
        for out in p.map(cash_one, list(SET)):
            print(out)


# ---- CFDFILLS (docs/PREREG_CFDFILLS_20261218.md): tick-replay adjustment, VMODE=ticks
TICKS = "data/public/cfdfills_us100_ticks.csv"
DR = {}
_HIT = {"n": 0, "used": 0}


def leg_tick(arrs, e0, last, px, d, S, k, h1):
    g = leg_audit(arrs, e0, last, px, d, S, k, h1)
    if not DR:
        return g
    t = pd.Timestamp(arrs[3][e0]).tz_localize("UTC").tz_convert("America/New_York")
    key = (str(t.date()), t.hour * 60 + t.minute, int(bool(h1)))
    _HIT["n"] += 1
    v = DR.get(key)
    if v is not None and v[0] == d and np.isfinite(v[1]):
        _HIT["used"] += 1
        g = dict(g)
        g["pts"] = g["pts"] + v[1] * S
        g["xp"] = px + d * g["pts"]
        g["mae"] = max(g["mae"], -g["pts"])
    return g


def ticks_one(n):
    c, c13 = _G["c"], _G["c13"]
    h2, er, exp = SET[n]
    choice = CI.choices()[n]
    AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    out = [f"== {n}  {choice[0][0]}{choice[0][1]}" + ("  H2 hold" if h2 else "")]
    base = None
    for tag, use, cm in (("A0 bar model", False, 1.0), ("TK ticks + model cost", True, 1.0),
                         ("TX ticks, no model cost", True, 0.0)):
        DR.clear()
        if use:
            DR.update(_G["dr"])
        _HIT.update(n=0, used=0)
        r = CI.score(n, c, c13, choice, h2, False, er, cm)
        y = r["24-26"][0]
        base = y if base is None else base
        out.append(f"    {tag:24s} " + " / ".join(f"{r[w][0]:>8,.0f}" for w in CI.WINS)
                   + f"  cash 24-26 {r['24-26'][1]:>6,.0f}  vs A0 {y / base:>5.0%}"
                   + (f"  (legs adjusted {_HIT['used']}/{_HIT['n']})" if use else ""))
    return "\n".join(out)


def ticks_main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = leg_tick
    t = pd.read_csv(TICKS)
    t["T"] = t.rule.str[2:].astype(int)
    _G["dr"] = {(r.date, int(r.T), int(r.h2)): (int(r.d), float(r.dR_L1)) for r in t.itertuples()}
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    for cc in (c, c13):
        OPEN[id(cc["arrs"][0])] = cc["b"]["open"].to_numpy(float)
    _G.update(c=c, c13=c13)
    print("CFDFILLS: per account $/yr 16-20 / 21-23 / 24-26 after split and FX. Tick table covers 2024-01..2026-10 only,")
    print("so only 24-26 moves. TK = bar trade + (tick - bar) x S at 1 s latency, model cost kept (spread counted twice);")
    print("TX = same, model cost removed (tick spread is the cost). NQ trade adjusted only when the US100 day has the same side.\n")
    with mp.get_context("fork").Pool(min(len(SET), os.cpu_count() or 4)) as p:
        for o in p.map(ticks_one, list(SET)):
            print(o + "\n")


if __name__ == "__main__":
    {"cash": cash_main, "ticks": ticks_main}.get(os.environ.get("VMODE"), main)()
