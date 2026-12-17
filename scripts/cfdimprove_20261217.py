"""CFDIMPROVE (docs/PREREG_CFDIMPROVE_20261217.md): 60-second hold fix (H1), phase risk (P), stop-and-reverse (S).

Day-by-day legs on 1-minute bars (each decision uses only bars closed at its time), accounts walked trade by trade by a
copy of the CFDDEEP firm_sim that takes separate evaluation and funded trade sizes and an explicit floating-loss column.

    VMODE=run   uv run python -u -m scripts.cfdimprove_20261217 | tee docs/jx_runs/cfdimprove_20261217.txt
    VMODE=rerun ...   # repeat of the adopted variants
"""
from __future__ import annotations

import inspect
import os

import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfddeep_firm_20261217 as FM
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdscale_20261217 as SC

LEV = {"FundingPips 1-Step Flex 100K": 5, "Finotive 1-Phase 100K": 10, "Finotive 1-Phase Pro 100K": 10,
       "Funded Squad 1-Step Lite 100K": 10, "WSFunded Ultra 2-Phase 100K": 20,
       "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)": 20, "FXIFY Pro 2-Step 100K": 10, "FunderPro Classic 100K": 10}
NEED_H1 = ("Funded Squad", "WSFunded")
EVAL_R = (.01, .0125, .015)
EMERG = 1.4
YRS = F3.YRS
WINS = dict(F3.R.WIN)

# ------------------------------------------------------------------ firm_sim with per-phase sizes and explicit float
_src = inspect.getsource(FM.firm_sim)
_src = _src.replace("def firm_sim(t, F, lo, hi, cm=1.0, events=False):", "def firm_sim2(t, F, lo, hi, cm=1.0, events=False, te=None):")
_old = "    fl = mae + cm * cost\n"
assert _old in _src
_src = _src.replace(_old, _old + (
    "    if 'fl_usd' in t:\n"
    "        fl = t.fl_usd.to_numpy() + (cm - 1.0) * cost\n"
    "    A_f = (mae, mfe, net, fl)\n"
    "    A_e = A_f\n"
    "    if te is not None:\n"
    "        te = te[(te.entry_ts >= lo) & (te.entry_ts < hi)]\n"
    "        c_e = (te.gross_pnl - te.net_pnl).to_numpy()\n"
    "        fl_e = (te.fl_usd.to_numpy() + (cm - 1.0) * c_e) if 'fl_usd' in te else te.mae_usd.to_numpy() + cm * c_e\n"
    "        A_e = (te.mae_usd.to_numpy(), te.mfe_usd.to_numpy(), te.net_pnl.to_numpy() - (cm - 1.0) * c_e, fl_e)\n"))
_old2 = '        funded = st["phase"] == len(phases) - 1\n'
assert _old2 in _src
_src = _src.replace(_old2, _old2 + "        mae, mfe, net, fl = A_f if funded else A_e\n", 1)
_ns = dict(FM.__dict__)
exec(compile(_src, "firm_sim2", "exec"), _ns)
firm_sim2 = _ns["firm_sim2"]


# ------------------------------------------------------------------ legs
def leg(arrs, e0, last, px, d, S, k, h1):
    """One position entered at the close of bar e0. -> dict(x=exit bar, xp, pts, mae, mfe, kind, viol)."""
    h, l, c, ts = arrs
    stop, tgt, em = px - d * S, px + d * k * S, px - d * EMERG * S
    worst = best = 0.0
    j = e0 + 1
    if j > last:
        return dict(x=e0, xp=c[e0], pts=0.0, mae=0.0, mfe=0.0, kind="none", viol=False)
    if h1:
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        if adv >= EMERG * S:
            return dict(x=j, xp=em, pts=-EMERG * S, mae=EMERG * S, mfe=max(fav, 0.0), kind="emerg", viol=True)
        worst, best = max(adv, 0.0), max(fav, 0.0)
        r = (c[j] - px) * d
        if r <= -S or r >= k * S or j == last:
            return dict(x=j, xp=c[j], pts=r, mae=worst, mfe=best, kind="min1", viol=False)
        j += 1
    while j <= last:
        hit_s = (l[j] <= stop) if d > 0 else (h[j] >= stop)
        hit_t = (h[j] >= tgt) if d > 0 else (l[j] <= tgt)
        adv = (px - l[j]) if d > 0 else (h[j] - px)
        fav = (h[j] - px) if d > 0 else (px - l[j])
        if hit_s:
            return dict(x=j, xp=stop, pts=-S, mae=max(worst, min(adv, S)), mfe=max(best, fav, 0.0), kind="stop",
                        viol=(not h1 and j == e0 + 1))
        worst, best = max(worst, adv), max(best, fav)
        if hit_t:
            return dict(x=j, xp=tgt, pts=k * S, mae=worst, mfe=max(best, k * S), kind="target",
                        viol=(not h1 and j == e0 + 1))
        j += 1
    return dict(x=last, xp=c[last], pts=(c[last] - px) * d, mae=worst, mfe=best, kind="close", viol=False)


def days(c, choice, h1, sar, dirs=None):
    """-> list of day records: (ent, S, px, [legs]); second leg only on a stop before 12:00 New York."""
    fk, f, k = choice
    arrs, M = c["arrs"], c["M"]
    mins = c["b"].minutes_from_midnight.to_numpy()
    h, l, cl, ts = arrs
    out = []
    for s in c["st"].get(fk, []):
        m = M.get(pd.Timestamp(s["day"]), np.nan)
        if not np.isfinite(m) or m <= 0:
            continue
        S = f * m
        d = s["drive"] if dirs is None else dirs[s["day"]]
        a = leg(arrs, s["e"], s["last"], s["px"], d, S, k, h1)
        legs = [a]
        if sar and a["kind"] == "stop" and mins[a["x"]] < 720 and a["x"] < s["last"]:
            px2 = s["px"] - d * S
            b = leg(arrs, a["x"], s["last"], px2, -d, S, k, h1)
            adv0 = (h[a["x"]] - px2) if -d < 0 else (px2 - l[a["x"]])      # rest of the stop bar counted against leg 2
            b["mae"] = max(b["mae"], max(adv0, 0.0)) if b["kind"] != "stop" else b["mae"]
            b["px"] = px2
            legs.append(b)
        a["px"] = s["px"]
        out.append((s["ent"], S, s["px"], legs, ts))
    return out


def frame(recs, rules, lev, risk, cost_mult=1.0):
    size = rules["size"]
    rows = []
    for ent, S, px, legs, ts in recs:
        n = min(risk * size / (S * 2.0), lev * size / (px * 2.0))
        net = cum = mae = mfe = flt = cost = 0.0
        for g in legs:
            cst = n * 2.0 * SC.COST_FRAC * g["px"] * cost_mult
            v = n * 2.0 * g["pts"] - cst
            ex = ts[g["x"]]
            if SC.NEWS and v > 0 and SC._news_hit(ex):
                v = 0.0
            mae = max(mae, -cum + n * 2.0 * g["mae"])
            mfe = max(mfe, cum + n * 2.0 * g["mfe"])
            flt = max(flt, n * 2.0 * g["mae"] + cst)
            cum += v
            net += v
            cost += cst
        rows.append((ent, ts[legs[-1]["x"]], mae, mfe, net + cost, net, flt - cost))
    df = pd.DataFrame(rows, columns=["entry_ts", "exit_ts", "mae_usd", "mfe_usd", "gross_pnl", "net_pnl", "fl_usd"])
    df["entry_ts"] = pd.to_datetime(df.entry_ts).dt.tz_localize("UTC")
    df["exit_ts"] = pd.to_datetime(df.exit_ts).dt.tz_localize("UTC")
    return df


def score(n, c, c13, choice, h1, sar, er=.01, cm=1.0):
    rules, _, _, _ = F3.P[n]
    lev = LEV[n]
    out = {}
    for tag, cc in (("main", c), ("13", c13)):
        recs = days(cc, choice, h1, sar)
        tf, te = frame(recs, rules, lev, .01, cm), frame(recs, rules, lev, er, cm)
        out[tag] = (tf, te if er != .01 else None, recs)
    tf, te, recs = out["main"]
    r = {w: firm_sim2(tf, rules, lo, hi, te=te) for w, (lo, hi) in WINS.items()}
    r["13"] = firm_sim2(out["13"][0], rules, "2013-01-01", "2016-01-01", te=out["13"][1])
    tf2, te2 = frame(recs, rules, lev, .01, 2.0), frame(recs, rules, lev, er, 2.0) if er != .01 else None
    r["2x"] = firm_sim2(tf2, rules, *WINS["24-26"], te=te2)
    yv = [firm_sim2(tf, rules, lo, hi, te=te)[0] for lo, hi in YRS.values()]
    r["w3"] = (np.mean(sorted(yv)[:3]), np.mean(yv))
    lo24 = np.datetime64("2024-01-01")
    yrs24 = (pd.Timestamp(WINS["24-26"][1]) - pd.Timestamp("2024-01-01")).days / 365.25
    legs24 = [g for ent, S, px, legs, ts in recs if ent >= lo24 for g in legs]
    r["viol"] = sum(g["viol"] for g in legs24) / yrs24
    r["emerg"] = sum(g["kind"] == "emerg" for g in legs24) / yrs24
    r["sar"] = sum(len(x[3]) == 2 for x in recs if x[0] >= lo24) / yrs24
    return r


def ok(r):
    y, cash = r["24-26"][0], r["24-26"][1]
    ratio = y / cash if cash > 0 else np.inf
    return (r["16-20"][0] >= 0 and r["21-23"][0] >= 0 and r["13"][0] >= 0 and r["2x"][0] > 0 and y >= 10_000 and ratio >= 2), ratio


def line(tag, r):
    good, ratio = ok(r)
    return (f"    {tag:22s} " + " / ".join(f"{r[w][0]:>8,.0f}" for w in WINS) + f"  cash {r['24-26'][1]:>6,.0f}  ratio {ratio:>5.1f}"
            f"  13-15 {r['13'][0]:>8,.0f}  2x {r['2x'][0]:>8,.0f}  worst3 {r['w3'][0]:>8,.0f}  <60s/yr {r['viol']:.1f}"
            f"  emerg/yr {r['emerg']:.1f}  sar/yr {r['sar']:.0f}  C1-C4 {'ok' if good else 'FAIL'}")


def choices():
    ch = {}
    for ln in open(F3.CHOICE_FILE):
        n, fam, T, f, k = ln.strip().split("|")
        if n in LEV:
            ch[n] = ((fam, int(T)), float(f), int(k))
    return ch


def run(rerun=False, only=None):
    F3.setup()
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    c13 = B.mcache(B.bars("NQ", "2012-11-01", "2016-01-01"))
    ch = choices()
    print("CFDIMPROVE" + (" RE-RUN" if rerun else "") + ": per account $/yr 16-20 / 21-23 / 24-26 (after split and FX), cash 24-26,"
          " NQ 2013-15, 2x cost, worst-3-year mean 2016-23, exits <60 s per year 2024-26.\n")
    summary = []
    for n, choice in ch.items():
        if only and not n.startswith(only):
            continue
        need = n.startswith(NEED_H1)
        print(f"== {n}  {choice[0][0]}{choice[0][1]} f{choice[1]} k{choice[2]}  lev {LEV[n]}" + ("  (60 s hold required)" if need else ""))
        b0 = score(n, c, c13, choice, False, False)
        b1 = score(n, c, c13, choice, True, False)
        print(line("BASE (no hold rule)", b0))
        print(line("H1 (60 s hold)" if EMERG < 9 else "H2 (no exit 1st min)", b1))
        if EMERG > 9:
            recs = days(c, choice, True, False)
            fm = [g["mae"] / S for ent, S, px, legs, ts in recs for g in legs[:1]]
            print(f"    largest first-trade MAE {max(fm):.2f} stops; MAE > 1.5 stops on {sum(x > 1.5 for x in fm)} of {len(fm)} days")
        h1pass = ok(b1)[0] and b1["emerg"] <= 1.0
        print(f"    H1 verdict: {'PASS' if h1pass else 'FAIL'}" + ("" if need else " (not required here)"))
        if need and not h1pass:
            summary.append((n, "OUT (H1 fails)", None))
            continue
        base, hb = (b1, True) if need else (b0, False)
        # Part P
        rp = {er: (base if er == .01 else score(n, c, c13, choice, hb, False, er)) for er in EVAL_R}
        for er in EVAL_R[1:]:
            print(line(f"P eval risk {er:.2%}", rp[er]))
        pick = max(EVAL_R, key=lambda e: rp[e]["w3"])
        pr = rp[pick]
        adoptP = (pick > .01 and pr["24-26"][0] >= base["24-26"][0] and pr["13"][0] >= 0
                  and pr["24-26"][1] <= 1.25 * base["24-26"][1])
        print(f"    P choice (2016-23 worst-3): eval risk {pick:.2%} -> {'ADOPT' if adoptP else 'no change'}")
        # Part S
        rs = score(n, c, c13, choice, hb, True)
        print(line("S stop-and-reverse", rs))
        adoptS = (rs["w3"][0] > base["w3"][0] and rs["24-26"][0] >= base["24-26"][0] and rs["13"][0] >= 0
                  and rs["2x"][0] > 0 and rs["24-26"][1] <= 1.25 * base["24-26"][1])
        print(f"    S verdict: {'ADOPT' if adoptS else 'no change'}")
        if adoptP and adoptS:
            both = score(n, c, c13, choice, hb, True, pick)
            print(line("context: P + S together", both))
        fin = pr if adoptP else base
        summary.append((n, ("H1 " if need else "") + (f"eval {pick:.2%} " if adoptP else "") + ("SAR " if adoptS else ""), (base, fin)))
        print()
    print("SUMMARY (2024-26 $/yr, cash): base -> adopted")
    for n, what, v in summary:
        if v is None:
            print(f"  {n:56s} {what}")
        else:
            print(f"  {n:56s} {v[0]['24-26'][0]:>8,.0f} / {v[0]['24-26'][1]:>6,.0f} -> {v[1]['24-26'][0]:>8,.0f} / "
                  f"{v[1]['24-26'][1]:>6,.0f}   [{what.strip() or 'no change'}]")


if __name__ == "__main__":
    if os.environ.get("VMODE") == "h2":
        EMERG = float("inf")
    {"run": run, "rerun": lambda: run(True), "h2": lambda: run(False, NEED_H1)}[os.environ.get("VMODE", "run")]()
