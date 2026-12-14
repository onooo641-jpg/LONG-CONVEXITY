# ruff: noqa: I001  (P879 must be imported first: it sets the #877/AUDITW model flags)
"""ROTATEZ3: mixed risk, Z+W, sequential starts and phase-based routing on 5 LucidFlex 50K accounts
(docs/PREREG_ROTATEZ3_20261214.md).

    uv run python -m scripts.rotatez3_20261214 | tee docs/jx_runs/rotatez3_20261214.txt
"""
from __future__ import annotations

import multiprocessing as mp

import pandas as pd

import scripts.lucid_levers_879_20261208 as P879
import scripts.lucid_live_843_20261201 as L
import scripts.prop_config_863_robust as PC
from backtest.recycle import Policy
from bridge.signals import FRIEND_VARIANTS
from scripts.marketmix_20261120 import no_cross_hedge

P877, C850, C875, M = P879.P877, P879.C850, P879.C875, P879.M
L.live_phase = P879._orig_live
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
CT = P877.CROSSTRADE
K = 5
VARIANTS = ("copies", "MIXRISK", "Z4W1", "Z3W2", "SEQ", "EVALROT", "FUNDROT")
RISKS = (900.0, 1000.0, 1100.0, 1200.0, 1300.0)
W_KW = dict(FRIEND_VARIANTS["ltf_sweep#868W"])
SCALEZ = {1: (1325, 2981, 5794), 2: (3239, 6550, 12176), 3: (5152, 10119, 18557), 4: (7065, 13688, 24939),
          5: (8979, 17257, 31321)}
FUNDED_EV = ("passed", "payout", "xfa_complete")
_B: dict = {}


def build(key):
    strat, risk, late = key
    return key, C875._book(C875._bars(), W_KW if strat == "W" else {}, risk, late)


def prep(key, w, dll):
    return M.capped(M.window(C850.recost(_B[key], "A"), w), dll).sort_values("entry_ts", kind="stable") \
        .reset_index(drop=True)


def _phase(trades, now, cache, k):
    closed = trades[trades["exit_ts"] <= now]
    n = len(closed)
    if cache.get(k, (None,))[0] == n:
        return cache[k][1]
    ph = "eval"
    if n:
        rows, _ = L.chain(closed.reset_index(drop=True), None, False)
        ev = rows.loc[rows["event"].isin(FUNDED_EV + ("combine_bust", "funded_bust")), "event"]
        if len(ev) and ev.iloc[-1] in FUNDED_EV:
            ph = "funded"
    cache[k] = (n, ph)
    return ph


def phase_route(t, mode):
    """EVALROT: funded take all, evaluation accounts rotate. FUNDROT: the reverse."""
    got, ptr, cache = [[] for _ in range(K)], 0, {}
    for j, r in t.iterrows():
        ph = [_phase(t.iloc[got[k]], r["entry_ts"], cache, k) for k in range(K)]
        all_ph, rot_ph = ("funded", "eval") if mode == "EVALROT" else ("eval", "funded")
        take = [k for k in range(K) if ph[k] == all_ph]
        rot = [k for k in range(K) if ph[k] == rot_ph]
        if rot:
            pick = next((k for k in [(ptr + i) % K for i in range(K)] if k in rot))
            take.append(pick)
            ptr = (pick + 1) % K
        for k in take:
            got[k].append(j)
    return [t.iloc[g].reset_index(drop=True) for g in got]


def seq_route(t):
    streams, start = [], None
    for _ in range(K):
        s = t if start is None else t[t["entry_ts"] > start].reset_index(drop=True)
        streams.append(s)
        if not len(s):
            start = pd.Timestamp.max.tz_localize("UTC")
            continue
        p, _ = L.eval_phase(s, None)
        start = p if p is not None else pd.Timestamp.max.tz_localize("UTC")
    return streams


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
    z = prep(("Z", 1300.0, late), w, dll)
    skipped = 0
    if v == "copies":
        streams = [z] * K
    elif v == "MIXRISK":
        streams = [prep(("Z", r, late), w, dll) for r in RISKS]
    elif v in ("Z4W1", "Z3W2"):
        nw = 1 if v == "Z4W1" else 2
        kept, sk = no_cross_hedge({"Z": z, "W": prep(("W", 1300.0, late), w, dll)})
        skipped = sum(sk.values())
        streams = [kept["Z"]] * (K - nw) + [kept["W"]] * nw
    elif v == "SEQ":
        streams = seq_route(z)
    else:
        streams = phase_route(z, v)
    streams = [s for s in streams if len(s)]
    try:
        rows, _, _ = L.plan(streams, False, True, True)
        _, yr, cash = M.pstats(L.series(rows, w), w)
    except ValueError:
        return args, (0.0, 0.0, 0, [], skipped)
    pays = int((rows["event"] == "payout").sum())
    g = gaps(streams, w) if v in ("EVALROT", "FUNDROT") else []
    return args, (P877.fx(yr) - CT, cash, pays, g, skipped)


def years(w):
    lo, hi = (pd.Timestamp(x) for x in M.WIN[w])
    return (hi - lo).days / 365.25


def main() -> int:
    assert M.capped is PC.capped_mae, "DLL on open loss must be active"
    keys = [("Z", r, lt) for r in RISKS for lt in (False, True)] + [("W", 1300.0, lt) for lt in (False, True)]
    with mp.get_context("fork").Pool(4) as pool:
        _B.update(pool.map(build, keys, chunksize=1))
    jobs = [(v, lt, w) for v in VARIANTS for lt in (False, True) for w in WINS]
    jobs.sort(key=lambda x: x[0] not in ("EVALROT", "FUNDROT"))
    with mp.get_context("fork").Pool(4) as pool:
        R = dict(pool.map(job, jobs, chunksize=1))
    V = {(v, w): min(R[(v, False, w)][0], R[(v, True, w)][0]) for v in VARIANTS for w in WINS}
    C = {v: max(R[(v, lt, w)][1] for lt in (False, True) for w in WINS) for v in VARIANTS}
    P = {v: min(R[(v, False, "HOLDOUT")][2], R[(v, True, "HOLDOUT")][2]) / years("HOLDOUT") for v in VARIANTS}
    G = {v: [g for w in WINS for lt in (False, True) for g in R[(v, lt, w)][3]] for v in VARIANTS}
    S = {v: sum(R[(v, lt, w)][4] for lt in (False, True) for w in WINS) for v in VARIANTS}
    print("ROTATEZ3: 5 LucidFlex 50K accounts, multi-account variations; $/yr after FX and one CrossTrade, "
          "worse of on-time / 1 min late; cash = worst need 2016-26\n")
    print(f"  {'variant':<8}" + "".join(f"{w:>11}" for w in WINS)
          + f"{'worst cash':>12}{'HOLDOUT/cash':>14}{'payouts/yr':>12}{'max gap':>9}{'>18d':>6}{'>30d':>6}{'hedge skips':>13}")
    for v in VARIANTS:
        h, g = V[(v, "HOLDOUT")], G[v]
        gtxt = f"{max(g):>9}{sum(x > 18 for x in g):>6}{sum(x > 30 for x in g):>6}" if g else f"{'-':>9}{'-':>6}{'-':>6}"
        print(f"  {v:<8}" + "".join(f"{V[(v, w)]:>11,.0f}" for w in WINS) + f"{C[v]:>12,.0f}"
              f"{h / C[v] if C[v] else 0:>13.1f}x{P[v]:>12.1f}" + gtxt + f"{S[v]:>13}")
    okc = [round(V[("copies", w)]) for w in WINS] == list(SCALEZ[5]) and round(C["copies"]) == 12012
    print(f"\n  copies = SCALEZ n=5: {'YES' if okc else 'NO (run void)'}")

    cr = V[("copies", "HOLDOUT")] / C["copies"]
    print("\n  Per variant (decision rule):")
    winners = []
    for v in VARIANTS[1:]:
        beats = V[(v, "HOLDOUT")] >= V[("copies", "HOLDOUT")] and V[(v, "VALIDATE")] >= V[("copies", "VALIDATE")]
        n = int(C[v] // 2402)
        ref = SCALEZ.get(min(n, 5))
        r = [V[(v, w)] for w in WINS]
        per = (ref is not None and C[v] and V[(v, "HOLDOUT")] / C[v] > cr and r[2] > ref[2]
               and (r[0] > ref[0] or r[1] > ref[1]))
        tag = "BEATS COPIES" if beats else ("BETTER PER DOLLAR" if per else "no")
        if tag != "no":
            winners.append((v, tag))
        eq = f"{min(n, 5)} copies {ref[0]:,} / {ref[1]:,} / {ref[2]:,}" if ref else "< 1 copy"
        print(f"    {v:<8} {tag:<17} (equal-cash reference: {eq})")
    verdict = ("; ".join(f"{v} {t}" for v, t in winners) if winners else
               "no variation beats copies or is better per dollar; keep copies")
    print(f"\nVERDICT ROTATEZ3: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
