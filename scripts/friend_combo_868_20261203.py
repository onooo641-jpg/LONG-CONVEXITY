"""#868 random combination search over the friend's ltf_sweep settings (docs/PREREG_868_FRIEND_COMBO_SEARCH_20261202.md).

    uv run python -m scripts.friend_combo_868_20261203 | tee docs/jx_runs/friend_combo_868_20261203.txt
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

SPACE = {
    "lookback_candles": [2, 3, 4, 6, 8], "min_penetration": [0.25, 0.5, 1.0, 2.0],
    "confirm_within_bars": [10, 20, 30, 45, 60], "min_fvg_size": [0.25, 0.5, 1.0, 2.0],
    "entry_at": ["mid", "shallow", "deep"], "stop_buffer_points": [0.5, 1.0, 2.0],
    "target_r": [0.5, 0.6, 0.75, 1.0, 1.25], "max_risk_points": [60.0, 90.0, 120.0, 200.0],
}
N = 1000
from pathlib import Path  # noqa: E402
OUT = Path(__file__).resolve().parent.parent / "data" / "cache" / "combo868"   # gitignored cache; resumable




def run(bars, kw):
    t = M._filled(simulate(generate_orders(bars, dc.replace(LTFSweepConfig(), **kw)), bars, BacktestConfig(risk_per_trade_usd=900)))
    return evaluate(scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900))


def early(bars, kw):
    """EARLY window (2010-06..2015-12) $/yr per firm, as #869."""
    import pandas as pd
    import scripts.portfolio_20261120 as PF
    lo, hi = "2010-06-07", "2016-01-01"
    M.WIN["EARLY"] = (lo, hi)
    saved, PF.DAYS = PF.DAYS, pd.date_range(lo, hi, freq="D", tz="UTC")
    try:
        t = simulate(generate_orders(bars, dc.replace(LTFSweepConfig(), **kw)), bars, BacktestConfig(risk_per_trade_usd=900))
        t = t[t["filled"]]
        t = t[(t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))]
        t = scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)
        return {f: M.pstats(M.series(t, r, d, "EARLY"), "EARLY")[1] for f, (r, d) in FIRMS.items()}
    finally:
        PF.DAYS = saved


def score(ev):
    """Addendum C: the 2021-23 regime only."""
    return min(ev[f]["VALIDATE"] for f in FIRMS)


def all_combos():
    rnd = random.Random(1)
    combos, seen = [], set()
    while len(combos) < N:
        kw = {k: rnd.choice(v) for k, v in SPACE.items()}
        key = tuple(sorted(kw.items()))
        if key not in seen:
            seen.add(key)
            combos.append(kw)
    return combos


def chunk(i, k):
    """Run combos i, i+k, ... (4 parallel processes). Each result is saved as soon as it is computed and skipped on a
    restart, so a container restart loses at most the combinations in flight. The split does not change the result."""
    import json
    import pandas as pd
    bars = D.load("1m")
    bars = bars[bars.ts >= pd.Timestamp("2015-12-01", tz="UTC")].reset_index(drop=True)   # identical trades, 19% faster (checked)
    for j, kw in enumerate(all_combos()):
        if j % k != i:
            continue
        f = OUT / f"combo_{j:03d}.json"
        if f.exists():
            continue
        f.write_text(json.dumps({"j": j, "kw": kw, "ev": run(bars, kw)}))
        print(f"  chunk {i}: combo {j + 1} done", flush=True)


def main():
    import json
    bars = D.load("1m")
    combos = all_combos()
    bench = run(bars, {"target_r": 0.75})
    print(f"#868 {N} random combinations, $1,300 risk, one account. Benchmark = original rules at 0.75R\n")
    print("  benchmark SEARCH+VALIDATE min over firms: $" + f"{score(bench):,.0f}/yr (shown as the sum of two windows' $/yr)\n", flush=True)
    rows = sorted((json.loads(f.read_text()) for f in OUT.glob("combo_*.json")), key=lambda r: r["j"])
    assert [r["j"] for r in rows] == list(range(N)), "missing chunks"
    res = []
    for r in rows:
        kw, ev = r["kw"], r["ev"]
        res.append((score(ev), kw, ev))
        print(f"  {r['j'] + 1:>3} score ${score(ev):>8,.0f} | " + ", ".join(f"{k}={v}" for k, v in kw.items()), flush=True)
    res.sort(key=lambda x: -x[0])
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
            f"{f} ${ev[f]['HOLDOUT']:,.0f} vs ${bench[f]['HOLDOUT']:,.0f}" for f in FIRMS) + f" -> {'PASS' if ok else 'fail'}", flush=True)
        if ok:
            passed.append(kw)
    # Addendum F (Jx): every combination beating the benchmark over 2021-26 at both firms and not worse in 2016-20
    def regime(ev, f):
        v, h = ev[f]["VALIDATE"], ev[f]["HOLDOUT"]
        return (v * 3.0 + h * (2026.83 - 2024.0)) / (3.0 + 2026.83 - 2024.0)   # time-weighted $/yr 2021-01..2026-10
    lst = [r for r in res if all(regime(r[2], f) >= regime(bench, f) and r[2][f]["SEARCH"] >= bench[f]["SEARCH"] for f in FIRMS)]
    lst.sort(key=lambda r: -min(regime(r[2], f) for f in FIRMS))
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
        print(f"  {n:>3}. " + ", ".join(f"{k}={v}" for k, v in kw.items()))
        print("       2021-26 " + ", ".join(f"{f} ${regime(ev, f):,.0f}" for f in FIRMS) + " | "
              + " | ".join(f"{f} {ev[f]['SEARCH']:,.0f}/{ev[f]['VALIDATE']:,.0f}/{ev[f]['HOLDOUT']:,.0f}" for f in FIRMS)
              + f" | held-out pass: {'YES' if held else 'no'} | {'LONE PEAK' if lone else 'plateau ok'}{extra}", flush=True)
    print(f"\nVERDICT #868: {'combination(s) beating the benchmark by >= 20% at both firms: ' + str(passed) if passed else 'no combination beats the original rules at 0.75R by the registered margin'}")


if __name__ == "__main__":
    if "--chunk" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=True)
        i, k = map(int, sys.argv[sys.argv.index("--chunk") + 1].split("/"))
        chunk(i, k)
    else:
        main()
