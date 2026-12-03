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
    return min(ev[f]["SEARCH"] + ev[f]["VALIDATE"] for f in FIRMS)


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
    print("\nTop 3 (selected without the holdout), then HOLDOUT looked at once:")
    passed = []
    for s, kw, ev in res[:3]:
        ok = all(ev[f]["HOLDOUT"] >= 1.20 * bench[f]["HOLDOUT"] and ev[f]["SEARCH"] >= bench[f]["SEARCH"]
                 and ev[f]["VALIDATE"] >= bench[f]["VALIDATE"] for f in FIRMS)
        print(f"  {', '.join(f'{k}={v}' for k, v in kw.items())}")
        for f in FIRMS:
            print(f"     {f}: SEARCH ${ev[f]['SEARCH']:>7,.0f} VALIDATE ${ev[f]['VALIDATE']:>7,.0f} HOLDOUT ${ev[f]['HOLDOUT']:>7,.0f}"
                  f"  | benchmark ${bench[f]['SEARCH']:>7,.0f} / ${bench[f]['VALIDATE']:>7,.0f} / ${bench[f]['HOLDOUT']:>7,.0f}")
        print(f"     -> {'PASS' if ok else 'fail'}", flush=True)
        if ok:
            passed.append(kw)
    print("\nAddendum B: 2010-06..2015-12 (EARLY) for the benchmark and the top 3:")
    early_b = early(bars, {"target_r": 0.75})
    print(f"  benchmark EARLY: " + ", ".join(f"{f} ${early_b[f]:,.0f}/yr" for f in FIRMS))
    final = []
    for s_, kw, ev in res[:3]:
        e = early(bars, kw)
        ok_e = all(e[f] >= early_b[f] for f in FIRMS)
        print(f"  {', '.join(f'{k}={v}' for k, v in kw.items())}: " + ", ".join(f"{f} ${e[f]:,.0f}/yr" for f in FIRMS)
              + f" -> {'ok' if ok_e else 'fails EARLY'}")
        if kw in passed and ok_e:
            final.append(kw)
    passed = final
    print(f"\nVERDICT #868: {'combination(s) beating the benchmark by >= 20% at both firms: ' + str(passed) if passed else 'no combination beats the original rules at 0.75R by the registered margin'}")


if __name__ == "__main__":
    if "--chunk" in sys.argv:
        OUT.mkdir(parents=True, exist_ok=True)
        i, k = map(int, sys.argv[sys.argv.index("--chunk") + 1].split("/"))
        chunk(i, k)
    else:
        main()
