"""#865 better-than-friend strategy search (docs/PREREG_865_BETTER_STRATEGY_SEARCH_20261202.md).

Frozen strategies x NQ/ES/YM, $1,300 risk, one account per candidate, Lucid (scaling plan, DLL on open loss) and Topstep
50K Consistency. A candidate is "better" only if it beats the friend's ltf_sweep NQ in VALIDATE and HOLDOUT at both firms,
is positive in >= 2 of 3 windows at both, and beats its own coin flip at both.

    uv run python -m scripts.better_865_20261202 | tee docs/jx_runs/better_865_20261202.txt
"""
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import pandas as pd  # noqa: E402

import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from backtest.engine import COMMISSION_MNQ, BacktestConfig, simulate  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for, config_for  # noqa: E402
from scripts.prop_config_863_robust import LADDER, capped_mae  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402
from strategies import ltf_sweep, or5_retest, registry  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders as orb_orders  # noqa: E402

M.capped = capped_mae
lr, ldll = M.PRODUCTS["Lucid"]
FIRMS = {"Lucid": (M.R(lr, funded_ladder=LADDER), ldll), "Topstep": M.PRODUCTS["Topstep"]}
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")
RISK = 1300.0


def market(mk):
    if mk in ("NQ", "ES"):
        bars, cfg = bars_for(mk), config_for(mk)
    else:
        bars = D.add_time_columns(D.load_raw("YM_v_0_1m_*.parquet"))
        cfg = BacktestConfig(risk_per_trade_usd=900.0, tick_value=0.50 * 0.25, commission_per_round_turn=COMMISSION_MNQ,
                             exit_slippage_ticks=1.0 / 0.25)
    return bars, cfg


def candidates(mk, bars):
    df5 = D.load("5m") if mk == "NQ" else D.add_time_columns(D.resample_1m_to_5m(bars[["ts", "open", "high", "low", "close", "volume"]]))
    for n in registry.NAMES:
        yield n, lambda n=n: registry.generate(n, df5)
    yield "or5_retest", lambda: or5_retest.generate_orders(bars)
    yield "ltf_sweep", lambda: ltf_sweep.generate_orders(bars)
    kw = {"min_range": 8.0, "max_range": 60.0} if mk == "ES" else {}
    for s, L in (("NY", 15), ("LONDON", 30), ("ASIA", 30)):
        yield f"session_orb_{s}", lambda s=s, L=L: orb_orders(bars, SessionORBConfig(session=s, range_minutes=L, target_r=1.25, **kw))


def evaluate(t):
    out = {}
    for f, (rules, dll) in FIRMS.items():
        out[f] = {}
        for w in WINS:
            lo, hi = M.WIN[w]
            n = ((t.entry_ts >= pd.Timestamp(lo, tz="UTC")) & (t.entry_ts < pd.Timestamp(hi, tz="UTC"))).sum()
            try:
                out[f][w] = M.pstats(M.series(t, rules, dll, w), w)[1] if n >= 5 else 0.0   # too few trades: $0
            except AttributeError:     # recycle produced no account events in the window (addendum B): $0
                out[f][w] = 0.0
                print(f"    note: no account events for {f} {w}; scored $0", flush=True)
    return out


def main():
    print("#865 frozen strategies x markets, $1,300 risk, one account; $/yr per account (SEARCH 2016-20 | VALIDATE 2021-23 | HOLDOUT 2024-26)\n")
    rows, friend = [], None
    for mk in ("NQ", "ES", "YM"):
        bars, cfg = market(mk)
        for name, gen in candidates(mk, bars):
            try:
                o = gen()
                t = M._filled(simulate(o, bars, cfg)) if len(o) else o
            except Exception as exc:  # noqa: BLE001
                print(f"  {mk}:{name:<20} error {exc.__class__.__name__}: {exc}", flush=True)
                continue
            if len(t) < 50:
                print(f"  {mk}:{name:<20} only {len(t)} trades, skipped", flush=True)
                continue
            t = scaled(t.sort_values("exit_ts").reset_index(drop=True), RISK / 900)
            ev = evaluate(t)
            rows.append((mk, name, t, ev))
            if mk == "NQ" and name == "ltf_sweep":
                friend = ev
            print(f"  {mk}:{name:<20} n={len(t):>5} | " + " | ".join(
                f"{f} " + " / ".join(f"${ev[f][w]:>7,.0f}" for w in WINS) for f in FIRMS), flush=True)
    print("\nBenchmark (friend, ltf_sweep NQ): " + " | ".join(f"{f} " + " / ".join(f"${friend[f][w]:,.0f}" for w in WINS) for f in FIRMS))
    winners = []
    for mk, name, t, ev in rows:
        if mk == "NQ" and name == "ltf_sweep":
            continue
        c1 = all(ev[f][w] > friend[f][w] for f in FIRMS for w in ("VALIDATE", "HOLDOUT"))
        c2 = all(sum(ev[f][w] > 0 for w in WINS) >= 2 for f in FIRMS)
        if not (c1 and c2):
            continue
        c3 = True
        for f, (rules, dll) in FIRMS.items():
            real, dip, fmed, fpos = M.single(t, rules, dll)
            print(f"  candidate {mk}:{name} {f}: full real ${real:,.0f} vs coin flip ${fmed:,.0f} ({fpos:.0%}), dip ${dip:,.0f}", flush=True)
            c3 = c3 and real > fmed
        if c3:
            winners.append(f"{mk}:{name}")
    print(f"\nVERDICT #865: {'BETTER than the friend: ' + ', '.join(winners) if winners else 'no frozen strategy beats the friend on both firms and both unseen windows'}")


if __name__ == "__main__":
    main()
