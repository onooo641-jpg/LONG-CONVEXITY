"""#867 the friend's rules varied one at a time, judged on prop results (docs/PREREG_867_FRIEND_RULES_ONE_AT_A_TIME_20261202.md).

    uv run python -m scripts.friend_rules_867_20261202 | tee docs/jx_runs/friend_rules_867_20261202.txt
"""
import dataclasses as dc
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.better_865_20261202 import FIRMS, WINS, evaluate  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies.ltf_sweep import LTFSweepConfig, generate_orders  # noqa: E402

FAMILIES = {
    "1 levels (lookback candles)": [("lookback_candles", v) for v in (2, 3, 6, 8)],
    "2 fake-out size (points)": [("min_penetration", v) for v in (1.0, 2.0)],
    "3 confirmation": [("confirm_within_bars", v) for v in (10, 20, 45, 60)] + [("require_choch", False)],
    "4 gap / entry": [("min_fvg_size", v) for v in (0.25, 1.0, 2.0)] + [("entry_at", v) for v in ("shallow", "deep")],
    "7 timing": [("entry_deadline", 14 * 60 + 30), ("entry_deadline", 15 * 60), ("exit_minute", 15 * 60 + 30)],
    "8 stop distance limits": [("max_risk_points", v) for v in (60.0, 90.0, 200.0)] + [("min_risk_points", v) for v in (5.0, 10.0)],
}


def run(bars, **kw):
    cfg = dc.replace(LTFSweepConfig(), **kw)
    t = M._filled(simulate(generate_orders(bars, cfg), bars, BacktestConfig(risk_per_trade_usd=900)))
    return evaluate(scaled(t.sort_values("exit_ts").reset_index(drop=True), 1300 / 900)), len(t)


def line(ev):
    return " | ".join(f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS)


def main():
    bars = D.load("1m")
    print("#867 friend's rules one at a time, NQ, $1,300 risk, one account; $/yr SEARCH / VALIDATE / HOLDOUT\n")
    base, n0 = run(bars)
    print(f"  original                          n={n0:>5} | {line(base)}\n", flush=True)
    adopted = []
    for fam, variants in FAMILIES.items():
        res = {}
        for field, v in variants:
            res[(field, v)], n = run(bars, **{field: v})
            print(f"  {fam:<28} {field}={v!s:<8} n={n:>5} | {line(res[(field, v)])}", flush=True)
        pick = max(res, key=lambda k: sum(res[k][f]["VALIDATE"] for f in FIRMS))
        ok = all(res[pick][f]["HOLDOUT"] >= 1.15 * base[f]["HOLDOUT"] and res[pick][f]["SEARCH"] >= base[f]["SEARCH"]
                 for f in FIRMS)
        print(f"   -> pick {pick[0]}={pick[1]}: {'PASS' if ok else 'keep original'}\n", flush=True)
        if ok:
            adopted.append(f"{pick[0]}={pick[1]}")
    print(f"VERDICT #867: {'variants passing (possible improvements, Jx decides): ' + ', '.join(adopted) if adopted else 'no rule change beats the original at both firms out of sample'}")


if __name__ == "__main__":
    main()
