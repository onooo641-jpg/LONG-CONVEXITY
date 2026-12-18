"""HOLACOMM (docs/PREREG_HOLACOMM_20261218.md): Hola Prime funded index commission ($8/lot round trip on Fly accounts).

    uv run python -u -m scripts.holacomm_20261218 | tee docs/jx_runs/holacomm_20261218.txt
"""
from __future__ import annotations

import pandas as pd

import scripts.cfdaudit_20261218 as A
import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI

FLY = "Hola Prime 1-Step Fly 100K (+EA add-on assumed 20%)"
LITE = "Hola Prime 2-Step Lite 100K (+EA add-on assumed 20%)"
COMM = 8.0
ADOPTED = 29080


def with_comm(df, recs, rules, lev, risk, cv):
    """Subtract $COMM x lots x legs per trade; lots = $/pt / cv."""
    size = rules["size"]
    cm = []
    for ent, S, px, legs, ts in recs:
        n = min(risk * size / (S * 2.0), lev * size / (px * 2.0))
        cm.append(COMM * (n * 2.0 / cv) * len(legs))
    df = df.copy()
    c = pd.Series(cm, index=df.index)
    df["net_pnl"] = df.net_pnl - c
    df["fl_usd"] = df.fl_usd + c
    return df


def run(n, c, cv, both, ticks):
    A.DR.clear()
    if ticks:
        A.DR.update(A._G["dr"])
    choice = CI.choices()[n]
    rules, _, _, _ = F3.P[n]
    lev = CI.LEV[n]
    recs = CI.days(c, choice, False, False)
    base = CI.frame(recs, rules, lev, .01)
    tf = with_comm(base, recs, rules, lev, .01, cv) if cv else base
    te = tf if both else base
    out = {w: CI.firm_sim2(tf, rules, lo, hi, te=te) for w, (lo, hi) in CI.WINS.items()}
    lots = [min(.01 * rules["size"] / (S * 2.0), lev * rules["size"] / (px * 2.0)) * 2.0 for _, S, px, _, _ in recs]
    return out, sum(lots) / len(lots)


def main():
    F3.setup()
    CI.EMERG = float("inf")
    CI.leg = A.leg_tick
    CI.LEV[LITE] = 20
    for ln in open(F3.CHOICE_FILE):
        nm, fam, T, f, k = ln.strip().split("|")
        if nm == LITE:
            CI.choices = (lambda old, v: (lambda: {**old(), LITE: v}))(CI.choices, ((fam, int(T)), float(f), int(k)))
    t = pd.read_csv(A.TICKS)
    t["T"] = t.rule.str[2:].astype(int)
    A._G["dr"] = {(r.date, int(r.T), int(r.h2)): (int(r.d), float(r.dR_L1)) for r in t.itertuples()}
    c = B.mcache(B.bars("NQ", "2015-01-01", "2026-10-29"))
    A.OPEN[id(c["arrs"][0])] = c["b"]["open"].to_numpy(float)
    A.AUD.update(gap=False, ss=0.0, th=0.0, es=0.0, spike=False)
    print("HOLACOMM: $/yr 16-20 / 21-23 / 24-26 after split and FX, cash 24-26; vs adopted Fly 29,080 (2024-26).\n")
    rows = [(FLY, "C0 no commission", 0, False), (FLY, "V1 $8/lot, $1/pt lot", 1.0, False),
            (FLY, "V10 $8/lot, $10/pt lot", 10.0, False), (FLY, "VB V1 both phases", 1.0, True),
            (LITE, "Lite, $0 commission", 0, False)]
    for n, tag, cv, both in rows:
        for ticks in (False, True):
            r, lots = run(n, c, cv, both, ticks)
            y = r["24-26"][0]
            print(f"  {n[:26]:26s} {tag:24s} {'ticks' if ticks else 'bars ':5s} "
                  + " / ".join(f"{r[w][0]:>8,.0f}" for w in CI.WINS)
                  + f"  cash {r['24-26'][1]:>6,.0f}  vs adopted {y / ADOPTED:>5.0%}  avg $/pt {lots:,.1f}")
        print()


if __name__ == "__main__":
    main()
