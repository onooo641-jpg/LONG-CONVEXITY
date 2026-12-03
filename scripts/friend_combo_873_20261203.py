"""#873 third combination search around W, robust by construction (docs/PREREG_873_FRIEND_COMBO_SEARCH3_20261203.md).
Every window's $/yr is the worse of (strict fills) and (strict fills + entry 1 minute late). Benchmark = W, same scoring.

    uv run python -m scripts.friend_combo_873_20261203 | tee docs/jx_runs/friend_combo_873_20261203.txt
"""
import dataclasses as dc
import random
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS, evaluate  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

FILLS = {"entry_fill_mode": "through", "exit_fill_mode": "through"}   # lesson from #868: score with strict fills
SPACE = {
    "lookback_candles": [3, 4, 5, 6, 7, 8], "min_penetration": [0.5, 1.0, 1.5, 2.0, 3.0],
    "confirm_within_bars": [30, 40, 45, 50, 60, 75], "min_fvg_size": [0.25, 0.5, 0.75, 1.0],
    "entry_at": ["mid", "shallow", "deep"], "stop_buffer_points": [0.25, 0.5, 1.0, 2.0],
    "target_r": [0.4, 0.45, 0.5, 0.55, 0.6, 0.75], "max_risk_points": [40.0, 50.0, 60.0, 75.0, 90.0],
    "min_risk_points": [1.0, 3.0, 5.0], "session_end": [14 * 60, 15 * 60], "require_choch": [True],
}
W = dict(lookback_candles=6, min_penetration=2.0, confirm_within_bars=45, min_fvg_size=0.5, entry_at="mid",
         stop_buffer_points=0.5, target_r=0.5, max_risk_points=60.0, min_risk_points=1.0, session_end=15 * 60,
         require_choch=True)
N = 1000
from pathlib import Path  # noqa: E402
OUT = Path(__file__).resolve().parent.parent / "data" / "cache" / "combo873"   # gitignored cache; resumable




def _worst(a, b):
    return {f: {w: min(a[f][w], b[f][w]) for w in a[f]} for f in a}


def run(bars, kw):
    """Lesson from #872: score the worse of strict fills and strict fills with the entry 1 minute late."""
    import pandas as pd
    o = generate_orders(bars, dc.replace(LTFSweepConfig(), **kw))
    late = o.copy()
    if len(late):
        late["valid_from"] = late["valid_from"] + pd.Timedelta(minutes=1)
    evs = []
    for oo in (o, late):
        t = M._filled(simulate(oo, bars, BacktestConfig(risk_per_trade_usd=900, **FILLS)))
        evs.append(evaluate(scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)))
    return _worst(*evs)


_EARLY, _BARS = {}, None


def _early_one(kw):
    return _early_calc(_BARS, kw)


def early_many(bars, kws):
    """Speed only: compute early() for many combinations 4 at a time (fork) and memoise; same function, same results."""
    import json
    import multiprocessing as mp
    global _BARS
    todo, keys = [], set()
    for kw in kws:
        k = json.dumps(kw, sort_keys=True)
        if k not in _EARLY and k not in keys:
            keys.add(k)
            todo.append(kw)
    _BARS = bars
    with mp.get_context("fork").Pool(4) as pool:
        for kw, e in zip(todo, pool.map(_early_one, todo, chunksize=1)):
            _EARLY[json.dumps(kw, sort_keys=True)] = e


def early(bars, kw):
    import json
    k = json.dumps(kw, sort_keys=True)
    if k not in _EARLY:
        _EARLY[k] = _early_calc(bars, kw)
    return _EARLY[k]


def _early_calc(bars, kw):
    """EARLY window (2010-06..2015-12) $/yr per firm, as #869."""
    import pandas as pd
    import scripts.portfolio_20261120 as PF
    lo, hi = "2010-06-07", "2016-01-01"
    M.WIN["EARLY"] = (lo, hi)
    saved, PF.DAYS = PF.DAYS, pd.date_range(lo, hi, freq="D", tz="UTC")
    try:
        o = generate_orders(bars, dc.replace(LTFSweepConfig(), **kw))
        late = o.copy()
        if len(late):
            late["valid_from"] = late["valid_from"] + pd.Timedelta(minutes=1)
        outs = []
        for oo in (o, late):
            t = simulate(oo, bars, BacktestConfig(risk_per_trade_usd=900, **FILLS))
            t = t[t["filled"]]
            t = t[(t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))]
            t = scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)
            outs.append({f: M.pstats(M.series(t, r, d, "EARLY"), "EARLY")[1] for f, (r, d) in FIRMS.items()})
        return {f: min(outs[0][f], outs[1][f]) for f in FIRMS}
    finally:
        PF.DAYS = saved


def score(ev):
    """Addendum C: the 2021-23 regime only."""
    return min(ev[f]["VALIDATE"] for f in FIRMS)


RANDOM_N = 250
ROUND = 250
RANDOM_DONE = set()   # round 0 is entirely prior-drawn (70%) / explore (30%)


def _prior_from_868():
    """Round-0 prior: per-value mean 2016-23 score over #872's 1,000 strict-fill results; untested values get the best score."""
    import glob
    import json
    sc = {}
    for f in glob.glob(str(Path(__file__).resolve().parent.parent / "data" / "combo872" / "combo_*.json")):
        r = json.loads(Path(f).read_text())
        s_ = min(r["ev"][x]["SEARCH"] + r["ev"][x]["VALIDATE"] for x in ("Lucid", "Topstep"))
        for k, v in r["kw"].items():
            sc.setdefault((k, str(v)), []).append(s_)
    out = {}
    for k, vals in SPACE.items():
        m = [(sum(sc[(k, str(v))]) / len(sc[(k, str(v))])) if (k, str(v)) in sc else None for v in vals]
        best = max((x for x in m if x is not None), default=0.0)
        out[k] = [best if x is None else x for x in m]   # optimism for untested values: explore past #868's grid edge
    return out


PRIOR = {k: [0.0] * len(v) for k, v in SPACE.items()}   # uniform: #872's strict-only scores favour the fragile W2 region


def key_of(kw):
    return tuple(sorted((a, b) for a, b in kw.items() if a != "_phase"))


def random_combos(n, rnd, seen):
    out = []
    while len(out) < n:
        kw = {k: rnd.choice(v) for k, v in SPACE.items()}
        key = tuple(sorted(kw.items()))
        if key not in seen:
            seen.add(key)
            out.append(kw)
    return out


def ls_score(ev):
    """Learning score: 2016-23 only (SEARCH + VALIDATE), min over firms. Never HOLDOUT."""
    return min(ev[f]["SEARCH"] + ev[f]["VALIDATE"] for f in FIRMS)


def weights(score_lists):
    """score_lists: per setting, a list of per-value scores (None = neutral). Returns probability ~ exp(z)."""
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
    """Addendum H: unevaluated one-step neighbours of the top 10 by the 2016-23 learning score, in parent-rank order."""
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
    import json
    return [json.loads((OUT / f"combo_{j:03d}.json").read_text()) for j in range(lo, hi)]


def ready(hi):
    return all((OUT / f"combo_{j:03d}.json").exists() for j in range(hi))


def all_combos(upto_round=3):
    """Addendum H. Round 0 (0-249): kept random + prior. Rounds 1, 2: re-learned guided. Round 3: refine + guided.
    Round r is built only once every result of rounds < r exists. Deterministic given the results."""
    rand = random_combos(RANDOM_N, random.Random(1), set())
    combos = [rand[j] if j in RANDOM_DONE else None for j in range(RANDOM_N)]
    seen = {key_of(kw) for kw in combos if kw}
    prior = draw(RANDOM_N - len(RANDOM_DONE), weights(PRIOR), random.Random(3), seen, "prior")
    it = iter(prior)
    combos = [kw if kw else next(it) for kw in combos]
    for r, seed in ((1, 2), (2, 4), (3, 5)):
        if r > upto_round or not ready(r * ROUND):
            break
        res = load(0, r * ROUND)
        seen = {key_of(x["kw"]) for x in res}
        new = refine(res, seen, ROUND) if r == 3 else []
        new += draw(ROUND - len(new), learned(res), random.Random(seed), seen, "guided")
        combos += new
    return combos


def chunk(i, k, only_round=None):
    """Run combos i, i+k, ... (4 parallel processes). Each result is saved as soon as it is computed and skipped on a
    restart, so a container restart loses at most the combinations in flight. The split does not change the result."""
    import json
    import time
    import pandas as pd
    bars = D.load("1m")
    bars = bars[bars.ts >= pd.Timestamp("2015-12-01", tz="UTC")].reset_index(drop=True)   # identical trades, 19% faster (checked)
    for r in (range(4) if only_round is None else [only_round]):
        if only_round is not None:
            assert ready(r * ROUND), f"round {r} needs every result before {r * ROUND}"
        while not ready(r * ROUND):
            time.sleep(60)
        combos = all_combos(r)
        for j in range(r * ROUND, (r + 1) * ROUND):
            if j % k != i:
                continue
            f = OUT / f"combo_{j:03d}.json"
            if f.exists():
                continue
            kw = dict(combos[j])
            tag = kw.pop("_phase", "random")
            f.write_text(json.dumps({"j": j, "kw": kw, "phase": tag, "ev": run(bars, kw)}))
            print(f"  chunk {i}: combo {j + 1} ({tag}) done", flush=True)


def main():
    import json
    bars = D.load("1m")
    combos = all_combos()
    bench = run(bars, W)
    print(f"#868 {N} combinations (prior / guided / refine / explore), worst of strict and 1-min-late, $1,300 risk, one account. Benchmark = W from #868\n")
    print("  benchmark SEARCH+VALIDATE min over firms: $" + f"{score(bench):,.0f}/yr (shown as the sum of two windows' $/yr)\n", flush=True)
    rows = sorted((json.loads(f.read_text()) for f in OUT.glob("combo_*.json")), key=lambda r: r["j"])
    assert [r["j"] for r in rows] == list(range(N)), "missing chunks"
    res = []
    phase_of = {json.dumps(r["kw"], sort_keys=True): r.get("phase", "random") for r in rows}
    ph = lambda kw: phase_of[json.dumps(kw, sort_keys=True)]   # noqa: E731
    for r in rows:
        kw, ev = r["kw"], r["ev"]
        res.append((score(ev), kw, ev))
        print(f"  {r['j'] + 1:>3} [{r.get('phase', 'random'):<7}] score ${score(ev):>8,.0f} | " + ", ".join(f"{k}={v}" for k, v in kw.items()), flush=True)
    res.sort(key=lambda x: -x[0])
    # speed only: precompute the EARLY figures the report will ask for (benchmark, step-1 shortlist, top 20 of Jx's list)
    _sh = [r[1] for r in res if all(r[2][f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)][:20]
    _rg = lambda ev, f: (ev[f]["VALIDATE"] * 3.0 + ev[f]["HOLDOUT"] * (2026.83 - 2024.0)) / (3.0 + 2026.83 - 2024.0)  # noqa: E731
    _jx = sorted((r for r in res if all(_rg(r[2], f) >= _rg(bench, f) and r[2][f]["SEARCH"] >= bench[f]["SEARCH"] for f in FIRMS)),
                 key=lambda r: -min(_rg(r[2], f) for f in FIRMS))[:20]
    early_many(bars, [{"target_r": 0.75}] + _sh + [r[1] for r in _jx])
    # Addendum D: shortlist on 2021-23, vet on 2016-20 and 2010-15 (no worse than the benchmark), then the holdout once.
    early_b = early(bars, {"target_r": 0.75})
    print("\nBenchmark: " + " | ".join(f"{f} SEARCH ${bench[f]['SEARCH']:,.0f} VALIDATE ${bench[f]['VALIDATE']:,.0f} "
                                      f"EARLY ${early_b[f]:,.0f}" for f in FIRMS))
    short = [r for r in res if all(r[2][f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)][:20]
    print(f"\nStep 1 shortlist (top 20 by 2021-23, at least the benchmark at both firms): {len(short)}")
    # Addendum E: plateau check -- one-step neighbours among the evaluated combinations
    bench_v = min(bench[f]["VALIDATE"] for f in FIRMS)

    def neighbours(kw):
        out = []
        for _, kw2, ev2 in res:
            diff = [k for k in SPACE if kw2[k] != kw[k]]
            if len(diff) == 1:
                k = diff[0]
                if abs(SPACE[k].index(kw2[k]) - SPACE[k].index(kw[k])) == 1:
                    out.append(min(ev2[f]["VALIDATE"] for f in FIRMS))
        return out

    flagged = []
    for r in short:
        nb = neighbours(r[1])
        lone = bool(nb) and sum(nb) / len(nb) < bench_v
        flagged.append((lone, r))
        print(f"  plateau: {len(nb)} neighbours, mean ${(sum(nb) / len(nb)) if nb else float('nan'):,.0f} -> "
              f"{'LONE PEAK' if lone else 'ok'} | {', '.join(f'{k}={v}' for k, v in r[1].items())}")
    short = [r for lone, r in sorted(flagged, key=lambda x: (x[0], -x[1][0]))]
    vetted = []
    for s_, kw, ev in short:
        e = early(bars, kw)
        ok = all(ev[f]["SEARCH"] >= bench[f]["SEARCH"] and e[f] >= early_b[f] for f in FIRMS)
        print(f"  {', '.join(f'{k}={v}' for k, v in kw.items())}")
        print("     " + " | ".join(f"{f} VALIDATE ${ev[f]['VALIDATE']:,.0f} SEARCH ${ev[f]['SEARCH']:,.0f} EARLY ${e[f]:,.0f}"
                                  for f in FIRMS) + f" -> {'vetted' if ok else 'worse than his in a past period'}", flush=True)
        if ok:
            vetted.append((s_, kw, ev))
    print(f"\nStep 3: holdout 2024-26 for the top 3 of {len(vetted)} vetted (looked at once):")
    passed = []
    for s_, kw, ev in vetted[:3]:
        ok = all(ev[f]["HOLDOUT"] >= 1.20 * bench[f]["HOLDOUT"] for f in FIRMS)
        print(f"  {', '.join(f'{k}={v}' for k, v in kw.items())}: " + " | ".join(
            f"{f} ${ev[f]['HOLDOUT']:,.0f} vs ${bench[f]['HOLDOUT']:,.0f}" for f in FIRMS) + f" -> {'PASS' if ok else 'fail'} [{ph(kw)}]", flush=True)
        if ok:
            passed.append(kw)
    # Addendum F (Jx): every combination beating the benchmark over 2021-26 at both firms and not worse in 2016-20
    def regime(ev, f):
        v, h = ev[f]["VALIDATE"], ev[f]["HOLDOUT"]
        return (v * 3.0 + h * (2026.83 - 2024.0)) / (3.0 + 2026.83 - 2024.0)   # time-weighted $/yr 2021-01..2026-10
    lst = [r for r in res if all(regime(r[2], f) >= regime(bench, f) and r[2][f]["SEARCH"] >= bench[f]["SEARCH"] for f in FIRMS)]
    lst.sort(key=lambda r: -min(regime(r[2], f) for f in FIRMS))
    from collections import Counter
    print("\n  phases in Jx's list: " + str(dict(Counter(ph(r[1]) for r in lst))) + " of " + str(dict(Counter(phase_of.values()))))
    print(f"\nADDENDUM F (Jx's list): {len(lst)} of {len(res)} combinations beat the benchmark over 2021-26 at both firms "
          "and are no worse in 2016-20")
    print("  benchmark 2021-26 $/yr: " + ", ".join(f"{f} ${regime(bench, f):,.0f}" for f in FIRMS))
    for n, (s_, kw, ev) in enumerate(lst, 1):
        held = all(ev[f]["VALIDATE"] >= bench[f]["VALIDATE"] and ev[f]["HOLDOUT"] >= 1.20 * bench[f]["HOLDOUT"] for f in FIRMS)
        nb = neighbours(kw)
        lone = bool(nb) and sum(nb) / len(nb) < bench_v
        extra = ""
        if n <= 20:
            e = early(bars, kw)
            extra = " | 2010-15 " + ", ".join(f"{f} ${e[f]:,.0f}" for f in FIRMS)
        print(f"  {n:>3}. [{ph(kw)}] " + ", ".join(f"{k}={v}" for k, v in kw.items()))
        print("       2021-26 " + ", ".join(f"{f} ${regime(ev, f):,.0f}" for f in FIRMS) + " | "
              + " | ".join(f"{f} {ev[f]['SEARCH']:,.0f}/{ev[f]['VALIDATE']:,.0f}/{ev[f]['HOLDOUT']:,.0f}" for f in FIRMS)
              + f" | held-out pass: {'YES' if held else 'no'} | {'LONE PEAK' if lone else 'plateau ok'}{extra}", flush=True)
    print(f"\nVERDICT #873: {'combination(s) beating W by >= 20% at both firms: ' + str(passed) if passed else 'no combination beats W by the registered margin'}")


if __name__ == "__main__":
    if "--chunk" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=True)
        i, k = map(int, sys.argv[sys.argv.index("--chunk") + 1].split("/"))
        rd = int(sys.argv[sys.argv.index("--round") + 1]) if "--round" in sys.argv else None
        chunk(i, k, rd)
    else:
        main()
