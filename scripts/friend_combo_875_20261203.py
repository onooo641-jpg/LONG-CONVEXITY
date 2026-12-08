"""#875 settings search under the conservative fill-bar rule (docs/PREREG_875_COMBO_CERTAIN_20261207.md).

Corrected AUDITW model (C1 closed-bar stop leg, C2 tick snap, C3 own-risk sizing, C4 API fees, C5 FX) with
fill_bar_target="certain_only" (settled by FILLBAR-B). Each window's $/yr is the worse of strict fills and strict fills
with the entry 1 minute late. Benchmark: per firm and window, the better of W and his original ($900, $1,300).
(File date matches the combo868 workflow's module pattern; the pre-registration is dated 2026-12-07.)

    chunks:  uv run python -m scripts.friend_combo_875_20261203 --chunk i/k --round r     (GitHub: combo868.yml search=875)
    merge:   uv run python -m scripts.friend_combo_875_20261203 | tee docs/jx_runs/friend_combo_875_20261207.txt
"""
import dataclasses as dc
import json
import random
import sys
from pathlib import Path

import scripts.audit_w_20261207 as A   # sets --lucid-cons 0.40 --mae-dll, as AUDITW
from backtest.engine import BacktestConfig, simulate
from bridge.signals import FRIEND_VARIANTS
from ict import data as D
from strategies.ltf_sweep import LTFSweepConfig, generate_orders

M = A.M
FIRMS = A.FIRMS_COST
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
FILLS = {"entry_fill_mode": "through", "exit_fill_mode": "through", "fill_bar_target": "certain_only"}
SPACE = {
    "lookback_candles": [3, 4, 5, 6, 7, 8], "min_penetration": [0.5, 1.0, 1.5, 2.0, 3.0],
    "confirm_within_bars": [30, 40, 45, 50, 60, 75], "min_fvg_size": [0.25, 0.5, 0.75, 1.0],
    "entry_at": ["mid", "shallow", "deep"], "stop_buffer_points": [0.25, 0.5, 1.0, 2.0],
    "target_r": [0.5, 0.6, 0.75, 1.0, 1.25, 1.5], "max_risk_points": [40.0, 50.0, 60.0, 75.0, 90.0],
    "min_risk_points": [1.0, 3.0, 5.0], "session_end": [14 * 60, 15 * 60], "require_choch": [True],
    "risk": [900, 1300],
}
BENCH = {"W": (dict(FRIEND_VARIANTS["ltf_sweep#868W"]), 1300), "orig900": ({}, 900), "orig1300": ({}, 1300)}
N, ROUND = 1000, 250
OUT = Path(__file__).resolve().parent.parent / "data" / "cache" / "combo875"   # gitignored; resumable
YEARS = {"SEARCH": 5.0, "VALIDATE": 3.0, "HOLDOUT": 2026.83 - 2024.0}


def split(kw):
    kw = {k: v for k, v in kw.items() if k != "_phase"}
    risk = kw.pop("risk", 1300)
    return kw, risk


def _book(bars, kw, risk, late):
    import pandas as pd
    o = generate_orders(bars, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True))
    o = A.snap_orders(o)
    if late and len(o):
        o = o.copy()
        o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
    t = M._filled(simulate(o, bars, BacktestConfig(risk_per_trade_usd=risk, **FILLS)))
    return t.sort_values("exit_ts").reset_index(drop=True)


def _ev(t):
    out = {}
    for f, (rules, dll) in FIRMS.items():
        out[f] = {}
        for w in WINS:
            import pandas as pd
            lo, hi = M.WIN[w]
            n = ((t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))).sum()
            try:
                v = M.pstats(M.series(t, rules, dll, w), w)[1] if n >= 5 else 0.0
            except Exception:  # noqa: BLE001  (no account events in the window: $0, as AUDITW)
                v = 0.0
            out[f][w] = v * (1 - A.FX) if v > 0 else v
    return out


def run(bars, kw_full):
    """Worse of strict and strict + 1 min late, per firm and window; plus the strict book's same-bar exit share."""
    kw, risk = split(kw_full)
    evs, same = [], None
    for late in (False, True):
        t = _book(bars, kw, risk, late)
        if not late:
            same = float((t.exit_ts == t.entry_ts).mean()) if len(t) else 0.0
            n = len(t)
        evs.append(_ev(t))
    ev = {f: {w: min(evs[0][f][w], evs[1][f][w]) for w in WINS} for f in FIRMS}
    return ev, same, n


def early(bars, kw_full):
    """EARLY 2010-06..2015-12 $/yr per firm, worse of strict and late (as #873, corrected model)."""
    import pandas as pd
    import scripts.portfolio_20261120 as PF
    kw, risk = split(kw_full)
    lo, hi = "2010-06-07", "2016-01-01"
    M.WIN["EARLY"] = (lo, hi)
    saved, PF.DAYS = PF.DAYS, pd.date_range(lo, hi, freq="D", tz="UTC")
    try:
        outs = []
        for late in (False, True):
            o = A.snap_orders(generate_orders(bars, dc.replace(LTFSweepConfig(), **kw, stop_leg_closed_only=True)))
            if late and len(o):
                o = o.copy()
                o["valid_from"] = o["valid_from"] + pd.Timedelta(minutes=1)
            t = simulate(o, bars, BacktestConfig(risk_per_trade_usd=risk, **FILLS))
            t = t[t["filled"]]
            t = t[(t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))]
            t = t.sort_values("exit_ts").reset_index(drop=True)
            r = {}
            for f, (rules, dll) in FIRMS.items():
                try:
                    v = M.pstats(M.series(t, rules, dll, "EARLY"), "EARLY")[1] if len(t) >= 5 else 0.0
                except Exception:  # noqa: BLE001
                    v = 0.0
                r[f] = v * (1 - A.FX) if v > 0 else v
            outs.append(r)
        return {f: min(outs[0][f], outs[1][f]) for f in FIRMS}
    finally:
        PF.DAYS = saved


# ---- sampling (as #873) ----
def key_of(kw):
    return tuple(sorted((a, b) for a, b in kw.items() if a != "_phase"))


def random_combos(n, rnd, seen):
    out = []
    while len(out) < n:
        kw = {k: rnd.choice(v) for k, v in SPACE.items()}
        if key_of(kw) not in seen:
            seen.add(key_of(kw))
            out.append(dict(kw, _phase="random"))
    return out


def ls_score(ev):
    """Learning score: 2016-23 only (SEARCH + VALIDATE), min over firms. Never HOLDOUT."""
    return min(ev[f]["SEARCH"] + ev[f]["VALIDATE"] for f in FIRMS)


def weights(score_lists):
    import math
    import statistics
    probs = {}
    for k, m in score_lists.items():
        known = [x for x in m if x is not None]
        mu0 = statistics.mean(known) if known else 0.0
        m = [mu0 if x is None else x for x in m]
        mu, sd = statistics.mean(m), (statistics.pstdev(m) or 1.0)
        w = [math.exp((x - mu) / sd) for x in m]
        probs[k] = [x / sum(w) for x in w]
    return probs


def learned(results):
    sc = {}
    for r in results:
        for k, v in r["kw"].items():
            sc.setdefault((k, str(v)), []).append(ls_score(r["ev"]))
    return weights({k: [(sum(sc[(k, str(v))]) / len(sc[(k, str(v))])) if (k, str(v)) in sc else None for v in vals]
                    for k, vals in SPACE.items()})


def draw(n, probs, rnd, seen, tag):
    out = []
    while len(out) < n:
        if rnd.random() < 0.7:
            kw = {k: rnd.choices(vals, weights=probs[k])[0] for k, vals in SPACE.items()}
            kw["_phase"] = tag
        else:
            kw = {k: rnd.choice(vals) for k, vals in SPACE.items()}
            kw["_phase"] = "explore"
        if key_of(kw) not in seen:
            seen.add(key_of(kw))
            out.append(kw)
    return out


def refine(results, seen, limit):
    out = []
    for r in sorted(results, key=lambda r: -ls_score(r["ev"]))[:10]:
        for k, vals in SPACE.items():
            i = vals.index(r["kw"][k])
            for i2 in (i - 1, i + 1):
                if 0 <= i2 < len(vals) and len(out) < limit:
                    kw = dict(r["kw"], **{k: vals[i2]}, _phase="refine")
                    if key_of(kw) not in seen:
                        seen.add(key_of(kw))
                        out.append(kw)
    return out


def load(lo, hi):
    return [json.loads((OUT / f"combo_{j:03d}.json").read_text()) for j in range(lo, hi)]


def ready(hi):
    return all((OUT / f"combo_{j:03d}.json").exists() for j in range(hi))


def all_combos(upto_round=3):
    combos = random_combos(ROUND, random.Random(3), set())
    for r, seed in ((1, 2), (2, 4), (3, 5)):
        if r > upto_round or not ready(r * ROUND):
            break
        res = load(0, r * ROUND)
        seen = {key_of(x["kw"]) for x in res}
        new = refine(res, seen, ROUND) if r == 3 else []
        new += draw(ROUND - len(new), learned(res), random.Random(seed), seen, "guided")
        combos += new
    return combos


def _bars():
    import pandas as pd
    bars = D.load("1m")
    return bars[bars.ts >= pd.Timestamp("2015-12-01", tz="UTC")].reset_index(drop=True)


def chunk(i, k, only_round):
    bars = _bars()
    assert ready(only_round * ROUND), f"round {only_round} needs every result before {only_round * ROUND}"
    combos = all_combos(only_round)
    for j in range(only_round * ROUND, (only_round + 1) * ROUND):
        if j % k != i:
            continue
        f = OUT / f"combo_{j:03d}.json"
        if f.exists():
            continue
        kw = dict(combos[j])
        tag = kw.pop("_phase", "random")
        ev, same, n = run(bars, kw)
        f.write_text(json.dumps({"j": j, "kw": kw, "phase": tag, "ev": ev, "same_bar": same, "n": n}))
        print(f"  chunk {i}: combo {j + 1} ({tag}) done", flush=True)


def fmt(kw):
    return ", ".join(f"{k}={v}" for k, v in kw.items())


def main():
    import pandas as pd
    bars = _bars()
    bench_parts = {}
    for name, (kw, risk) in BENCH.items():
        bench_parts[name] = run(bars, dict(kw, risk=risk))
    bench = {f: {w: max(bench_parts[b][0][f][w] for b in BENCH) for w in WINS} for f in FIRMS}
    print(f"#875: {N} combinations, corrected model + certain_only, worst of strict and 1-min-late, one account\n")
    for name, (ev, same, n) in bench_parts.items():
        print(f"  {name:<9} n={n:>5} same-bar {same:.0%} | " + " | ".join(
            f"{f} " + "/".join(f"{ev[f][w]:,.0f}" for w in WINS) for f in FIRMS))
    print("  BENCHMARK (best of the three per cell) " + " | ".join(
        f"{f} " + "/".join(f"{bench[f][w]:,.0f}" for w in WINS) for f in FIRMS) + "  (SEARCH/VALIDATE/HOLDOUT $/yr)\n")
    rows = sorted((json.loads(f.read_text()) for f in OUT.glob("combo_*.json")), key=lambda r: r["j"])
    assert [r["j"] for r in rows] == list(range(N)), "missing combinations"
    res = sorted(((min(r["ev"][f]["VALIDATE"] for f in FIRMS), r) for r in rows), key=lambda x: -x[0])
    print("Top 30 by VALIDATE (min over firms):")
    for s_, r in res[:30]:
        print(f"  {r['j'] + 1:>4} [{r['phase']:<7}] VALIDATE ${s_:>7,.0f} same-bar {r['same_bar']:.0%} | {fmt(r['kw'])}")
    import multiprocessing as mp
    full = D.load("1m")      # EARLY needs 2010-15 bars; _bars() starts 2015-12 (addendum B)
    full = full[full.ts < pd.Timestamp("2016-01-08", tz="UTC")].reset_index(drop=True)   # same EARLY, 6x faster
    short0 = [r for s_, r in res if all(r["ev"][f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)][:20]
    with mp.get_context("fork").Pool(3) as pool:
        E = pool.starmap(early, [(full, {"risk": 900}), (full, {"risk": 1300})] + [(full, r["kw"]) for r in short0])
    early_orig = {f: max(E[0][f], E[1][f]) for f in FIRMS}
    early_of = {r["j"]: e for r, e in zip(short0, E[2:])}
    print("\nHis original EARLY 2010-15 (better of $900/$1,300): " + ", ".join(f"{f} ${v:,.0f}" for f, v in early_orig.items()))
    short = [r for s_, r in res if all(r["ev"][f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)][:20]
    print(f"\nStep 1: top 20 by VALIDATE with VALIDATE >= benchmark at both firms: {len(short)}")

    def neighbours(kw):
        out = []
        for _, r2 in res:
            diff = [k for k in SPACE if r2["kw"][k] != kw[k]]
            if len(diff) == 1 and abs(SPACE[diff[0]].index(r2["kw"][diff[0]]) - SPACE[diff[0]].index(kw[diff[0]])) == 1:
                out.append(min(r2["ev"][f]["VALIDATE"] for f in FIRMS))
        return out

    bench_v = min(bench[f]["VALIDATE"] for f in FIRMS)
    vetted = []
    for r in short:
        nb = neighbours(r["kw"])
        lone = bool(nb) and sum(nb) / len(nb) < bench_v
        e = early_of[r["j"]]
        ok = all(r["ev"][f]["SEARCH"] >= bench[f]["SEARCH"] and e[f] >= early_orig[f] for f in FIRMS)
        print(f"  {fmt(r['kw'])}\n     " + " | ".join(
            f"{f} V ${r['ev'][f]['VALIDATE']:,.0f} S ${r['ev'][f]['SEARCH']:,.0f} EARLY ${e[f]:,.0f}" for f in FIRMS)
              + f" | same-bar {r['same_bar']:.0%} | {'LONE PEAK' if lone else 'plateau ok'} -> {'vetted' if ok else 'dropped'}")
        if ok:
            vetted.append((lone, r))
    vetted = [r for lone, r in sorted(vetted, key=lambda x: x[0])]
    print(f"\nStep 3 (kill-only, 4th look at 2024-26): HOLDOUT >= 1.20 x benchmark at both firms, top 3 of {len(vetted)}:")
    surv = []
    for r in vetted[:3]:
        ok = all(r["ev"][f]["HOLDOUT"] >= 1.2 * bench[f]["HOLDOUT"] for f in FIRMS)
        print(f"  {fmt(r['kw'])}: " + " | ".join(f"{f} ${r['ev'][f]['HOLDOUT']:,.0f} vs ${bench[f]['HOLDOUT']:,.0f}"
                                              for f in FIRMS) + f" -> {'survives' if ok else 'killed'}")
        if ok:
            surv.append(r["kw"])
    print("\nVERDICT #875: " + (f"candidate(s) for the forward log (no pass from history): {surv}" if surv else
                                "no setting beats the better of W and his original by the registered margin"))


if __name__ == "__main__":
    if "--chunk" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=True)
        i, k = map(int, sys.argv[sys.argv.index("--chunk") + 1].split("/"))
        chunk(i, k, int(sys.argv[sys.argv.index("--round") + 1]))
    elif "--one" in sys.argv:   # timing / smoke test: one combination, nothing saved
        import time
        t0 = time.time()
        print(run(_bars(), dict(random_combos(1, random.Random(3), set())[0])), f"{time.time() - t0:.0f}s")
    else:
        main()
