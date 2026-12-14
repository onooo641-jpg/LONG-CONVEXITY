"""SEQZ: buy Lucid accounts one at a time (next at the previous account's evaluation pass), all monthly starts
(docs/PREREG_SEQZ_20261214.md).

    uv run python -m scripts.seqz_20261214 | tee docs/jx_runs/seqz_20261214.txt
"""
from __future__ import annotations

import multiprocessing as mp

import numpy as np
import pandas as pd

import scripts.budget_z_20261208 as BZ  # sets the #877 model flags first (via #879)

L, C850, C875, M = BZ.L, BZ.C850, BZ.C875, BZ.M
PLANS = ("copies", "SEQ", "SEQR")
BUDGETS = (3000, 5000, 7500, 10000)
END = pd.Timestamp("2026-10-29", tz="UTC")
K = 5
_T: list = []


def starts_from(t, S):
    st = [S]
    while len(st) < K:
        p, _ = L.eval_phase(t, st[-1])
        if p is None:
            break
        st.append(p)
    return st


def trimmed(t, st):
    return [t[t["entry_ts"] > s].reset_index(drop=True) for s in st]


def plan_seqr(t, s0):
    """BZ.plan_from, but at every (re)start S the accounts are bought one at a time again."""
    out, S = [], s0
    while True:
        streams = trimmed(t, starts_from(t, S))
        ch = [L.chain(x, S, False) for x in streams]
        Ts = [s[1] for _, segs in ch for s in segs if s[2] == "xfa_complete"]
        if not Ts:
            out += [r for r, _ in ch]
            break
        Tt = min(Ts)
        out += [r[r["ts"] <= Tt] for r, _ in ch]
        ends = []
        for x, (_, segs) in zip(streams, ch):
            if any(s[0] <= Tt and (s[1] is None or s[1] >= Tt) and any(y <= Tt for y in s[3]) for s in segs):
                e, d = L.live_phase(x, Tt)
                out.append(d)
                ends.append(e)
        if any(e is None for e in ends):
            break
        S = max(ends) + L.COOLDOWN
    return pd.concat([x for x in out if len(x)], ignore_index=True)


def one(args):
    p, s0 = args
    t = _T[0]
    if p == "copies":
        r = BZ.plan_from([t] * K, s0)
    elif p == "SEQ":
        r = BZ.plan_from(trimmed(t, starts_from(t, s0)), s0)
    else:
        r = plan_seqr(t, s0)
    ms = pd.date_range(s0, END, freq="MS")
    ct = pd.DataFrame({"ts": ms, "delta": -BZ.CROSSTRADE_MO})
    r = pd.concat([r[["ts", "delta"]], ct], ignore_index=True)
    r["ts"] = pd.DatetimeIndex(r["ts"]).tz_convert("UTC")
    r = r.sort_values("ts", kind="mergesort")
    ts = pd.DatetimeIndex(r["ts"])
    net = np.concatenate([[0.0], r["delta"].cumsum().to_numpy()])
    yrs = (END - s0).days / 365.25
    return args, {"worst": net.min(), "n12": r[ts < s0 + pd.DateOffset(months=12)]["delta"].sum(),
                  "n24": r[ts < s0 + pd.DateOffset(months=24)]["delta"].sum(), "yr": r["delta"].sum() / yrs}


def main() -> int:
    t = C875._book(C875._bars(), {}, 1300, True)
    _T.append(M.capped(C850.recost(t, "A"), 1200).sort_values("exit_ts").reset_index(drop=True))
    starts = list(pd.date_range("2016-01-01", "2025-10-01", freq="MS", tz="UTC"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(one, [(p, s) for p in PLANS for s in starts], chunksize=4))
    full24 = [s for s in starts if s <= pd.Timestamp("2024-10-01", tz="UTC")]
    print("SEQZ: Z on LucidFlex 50K at $1,300, certain-only, 1 min late; 118 monthly starts 2016-01..2025-10;")
    print("CrossTrade $49/month per user included; cash = deepest cumulative cash from each start\n")
    hdr = (f"{'plan':<8}" + "".join(f"{'$' + format(b, ','):>9}" for b in BUDGETS)
           + f"{'50% cash':>10}{'75% cash':>10}{'12 mo':>9}{'24 mo':>9}{'$/yr to end':>13}")
    S = {}
    for lab, ss in (("all starts", starts), ("2024-25 starts", [s for s in starts if s.year >= 2024])):
        print(f"{lab} ({len(ss)}): share of starts covered, cash for 50% / 75%, median net after 12 / 24 months "
              f"(24 mo: starts with 24 months of data), median $/yr to end")
        print(hdr)
        for p in PLANS:
            d = pd.DataFrame([R[(p, s)] for s in ss])
            d24 = pd.DataFrame([R[(p, s)] for s in ss if s in full24])
            c50, c75 = -d.worst.quantile(0.5), -d.worst.quantile(0.25)
            n24 = d24.n24.median() if len(d24) else float("nan")
            print(f"{p:<8}" + "".join(f"{(-d.worst <= b).mean():>9.0%}" for b in BUDGETS)
                  + f"{c50:>10,.0f}{c75:>10,.0f}{d.n12.median():>9,.0f}{n24:>9,.0f}{d.yr.median():>13,.0f}")
            if lab == "all starts":
                S[p] = (c50, c75, n24)
        print()
    print("Decision rule: 50% and 75% cash need below copies' and median 24-month net >= 90% of copies'")
    ok = {}
    for p in ("SEQ", "SEQR"):
        c50, c75, n24 = S[p]
        ok[p] = c50 < S["copies"][0] and c75 < S["copies"][1] and n24 >= 0.9 * S["copies"][2]
        print(f"  {p}: 50% {c50:,.0f} vs {S['copies'][0]:,.0f}; 75% {c75:,.0f} vs {S['copies'][1]:,.0f}; "
              f"24 mo {n24:,.0f} vs {S['copies'][2]:,.0f} ({n24 / S['copies'][2]:.0%}) -> "
              f"{'CONFIRMED' if ok[p] else 'not confirmed'}")
    rec = ("SEQR" if ok["SEQR"] and S["SEQR"][2] > S["SEQ"][2] else "SEQ") if ok["SEQ"] or ok["SEQR"] else None
    if rec == "SEQ" and not ok["SEQ"]:
        rec = "SEQR"
    print(f"\nVERDICT SEQZ: {('recommend ' + rec + ' (buy accounts one at a time)') if rec else 'SEQ not confirmed; keep copies'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
