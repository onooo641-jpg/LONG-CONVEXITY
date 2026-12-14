# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ROTATEZ2: rotation variants for Z $1,300 on 5 LucidFlex 50K accounts (docs/PREREG_ROTATEZ2_20261214.md).

    uv run python -m scripts.rotatez2_20261214 | tee docs/jx_runs/rotatez2_20261214.txt
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
K = 5
VARIANTS = ("copies", "RR1", "RR2", "RR3", "RR4", "LOSS", "WIN", "DAY", "LEAD", "LAG")
SINGLE = ("RR1", "LOSS", "WIN", "DAY", "LEAD", "LAG")
SCALEZ = {1: (1325, 2981, 5794), 2: (3239, 6550, 12176), 3: (5152, 10119, 18557), 4: (7065, 13688, 24939),
          5: (8979, 17257, 31321)}
_B: dict = {}


def build(late):
    return late, C875._book(C875._bars(), {}, 1300.0, late)


def _state(trades, now):
    """P&L since the account's last event, from its trades closed by `now` only."""
    closed = trades[trades["exit_ts"] <= now]
    if not len(closed):
        return 0.0
    rows, _ = L.chain(closed.reset_index(drop=True), None, False)
    last = rows["ts"].max() if len(rows) else None
    after = closed if last is None or pd.isna(last) else closed[closed["exit_ts"] > last]
    return float(after["net_pnl"].sum())


def route(t, v):
    """Account list per fill, using only fills closed before its entry. Returns K streams."""
    t = t.sort_values("entry_ts", kind="stable").reset_index(drop=True)
    if v == "copies":
        return [t] * K
    if v.startswith("RR"):
        m = int(v[2:])
        idx = [[j for j in range(len(t)) if (a - j) % K < m] for a in range(K)]
        return [t.iloc[i].reset_index(drop=True) for i in idx]
    acct, cur, prev_day = [], 0, None
    for j, r in t.iterrows():
        if v in ("LOSS", "WIN") and j > 0:
            p = t.iloc[j - 1]
            if p["exit_ts"] <= r["entry_ts"]:          # outcome known (always true for Z: no overlaps)
                won = p["net_pnl"] > 0
                if (v == "LOSS" and not won) or (v == "WIN" and won):
                    cur = (cur + 1) % K
        elif v == "DAY":
            if prev_day is not None and r["trading_date"] != prev_day:
                cur = (cur + 1) % K
            prev_day = r["trading_date"]
        elif v in ("LEAD", "LAG"):
            mine = [t.iloc[[i for i, a in enumerate(acct) if a == k]] for k in range(K)]
            s = [_state(x, r["entry_ts"]) for x in mine]
            best = max(s) if v == "LEAD" else min(s)
            cur = s.index(best)
        acct.append(cur)
    return [t.iloc[[i for i, a in enumerate(acct) if a == k]].reset_index(drop=True) for k in range(K)]


def gaps(streams, w):
    lo, hi = (pd.Timestamp(x, tz="UTC") for x in M.WIN[w])
    out = []
    for s in streams:
        ts = [lo] + sorted(pd.to_datetime(s["entry_ts"])) + [hi]
        out.append(max((b - a).days for a, b in zip(ts, ts[1:])))
    return out


def job(args):
    v, late, w = args
    dll = P879.set_size(50, "base")
    L.POLICY = Policy.LOCK_FIRST
    t = M.capped(M.window(C850.recost(_B[late], "A"), w), dll)
    if not len(t):
        return args, (0.0, 0.0, 0, [])
    streams = route(t, v)
    try:
        rows, _, _ = L.plan(streams, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0, [])
    pays = int((rows["event"] == "payout").sum())
    return args, (P877.fx(yr) - CT, cash, pays, gaps(streams, w) if v in SINGLE else [])


def years(w):
    lo, hi = (pd.Timestamp(x) for x in M.WIN[w])
    return (hi - lo).days / 365.25


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    with mp.get_context("fork").Pool(2) as pool:
        _B.update(pool.map(build, (False, True), chunksize=1))
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    jobs.sort(key=lambda x: x[0] not in ("LEAD", "LAG"))          # slow ones first
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(v, w): min(R[(v, False, w)][0], R[(v, True, w)][0]) for v in VARIANTS for w in WINS}
    C = {v: max(R[(v, lt, w)][1] for lt in (False, True) for w in WINS) for v in VARIANTS}
    P = {v: min(R[(v, False, "HOLDOUT")][2], R[(v, True, "HOLDOUT")][2]) / years("HOLDOUT") for v in VARIANTS}
    G = {v: [g for w in WINS for lt in (False, True) for g in R[(v, lt, w)][3]] for v in SINGLE}
    print("ROTATEZ2: Z $1,300 on 5 LucidFlex 50K accounts, routing variants; $/yr after FX and one CrossTrade, "
          "worse of on-time / 1 min late; cash = worst need 2016-26\n")
    print(f"  {'variant':<8}" + "".join(f"{w:>11}" for w in WINS)
          + f"{'worst cash':>12}{'HOLDOUT/cash':>14}{'payouts/yr':>12}{'max gap':>9}{'>18d':>6}{'>30d':>6}")
    for v in VARIANTS:
        h = V[(v, "HOLDOUT")]
        g = G.get(v)
        gtxt = f"{max(g):>9}{sum(x > 18 for x in g):>6}{sum(x > 30 for x in g):>6}" if g else f"{'-':>9}{'-':>6}{'-':>6}"
        print(f"  {v:<8}" + "".join(f"{V[(v, w)]:>11,.0f}" for w in WINS) + f"{C[v]:>12,.0f}"
              f"{h / C[v] if C[v] else 0:>13.1f}x{P[v]:>12.1f}" + gtxt)

    okc = [round(V[("copies", w)]) for w in WINS] == list(SCALEZ[5]) and round(C["copies"]) == 12012
    okr = [round(V[("RR1", w)]) for w in WINS] == [-134, 2058, 3674] and round(C["RR1"]) == 4004
    print(f"\n  copies = SCALEZ n=5 and RR1 = ROTATEZ: {'YES' if okc and okr else 'NO (run void)'}")

    cr = V[("copies", "HOLDOUT")] / C["copies"]
    print("\n  Per variant (decision rule):")
    winners = []
    for v in VARIANTS[1:]:
        beats = V[(v, "HOLDOUT")] >= V[("copies", "HOLDOUT")] and V[(v, "VALIDATE")] >= V[("copies", "VALIDATE")]
        n = int(C[v] // 2402)
        ref = SCALEZ.get(min(n, 5))
        r = [V[(v, w)] for w in WINS]
        per = (ref is not None and V[(v, "HOLDOUT")] / C[v] > cr and r[2] > ref[2] and (r[0] > ref[0] or r[1] > ref[1]))
        tag = "BEATS COPIES" if beats else ("BETTER PER DOLLAR" if per else "no")
        if tag != "no":
            winners.append((v, tag))
        eq = f"{n} copies {ref[2]:,}" if ref else "< 1 copy"
        print(f"    {v:<5} {tag:<17} (equal-cash reference: {eq} in HOLDOUT)")
    verdict = ("; ".join(f"{v} {t}" for v, t in winners) if winners else
               "no routing variant beats copies or is better per dollar; keep copies")
    print(f"\nVERDICT ROTATEZ2: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
