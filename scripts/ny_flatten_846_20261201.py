"""#846: NY streams closed when the friend's model enters opposite (docs/PREREG_846_NY_FLATTEN_ON_FRIEND_20261201.md).

    uv run python -m scripts.ny_flatten_846_20261201 | tee docs/jx_runs/ny_flatten_846_20261201.txt
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import scripts.lucid_live_843_20261201 as L
from scripts.lucid_live_843_20261201 import M, P, T, SP, DLL

PV = {"NQ": 2.0, "ES": 5.0}
P5_843 = {"JUDGED": 13259.0, "HOLDOUT": 13096.0}


def rewrite(t, mk, friend, bars):
    close = bars[mk].set_index("ts")["close"]
    f_in, f_out, f_dir = friend["entry_ts"].to_numpy(), friend["exit_ts"].to_numpy(), friend["direction"].to_numpy()
    rows, n_cut, n_skip = [], 0, 0
    for r in t.itertuples(index=False):
        open_opp = (f_in <= np.datetime64(r.entry_ts)) & (f_out > np.datetime64(r.entry_ts)) & (f_dir != r.direction)
        if open_opp.any():
            n_skip += 1
            continue
        hits = (f_in > np.datetime64(r.entry_ts)) & (f_in < np.datetime64(r.exit_ts)) & (f_dir != r.direction)
        d = r._asdict()
        if hits.any():
            fts = pd.Timestamp(f_in[hits].min()).tz_localize("UTC") if pd.Timestamp(f_in[hits].min()).tzinfo is None else pd.Timestamp(f_in[hits].min())
            px = float(close.get(fts, np.nan))
            if np.isnan(px):
                px = float(close[close.index <= fts].iloc[-1])
            comm = float(r.gross_pnl - r.net_pnl)
            gross = r.direction * (px - r.entry_fill) * PV[mk] * r.contracts
            d.update(exit_ts=fts, exit_price=px, exit_reason="friend_opposite", gross_pnl=gross, net_pnl=gross - comm,
                     mae_usd=min(float(r.mae_usd), max(0.0, -gross)) if gross < 0 else min(float(r.mae_usd), float(r.mae_usd)))
            n_cut += 1
        rows.append(d)
    return pd.DataFrame(rows), n_cut, n_skip


def main() -> int:
    bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
    friend = M.all_trades()[M.FRIEND]
    print("#846 NY streams closed/skipped against the friend's model, #843 move-live model, 5 Lucid accounts\n")
    res = {}
    for fill, book in (("touch", P.book(bars)), ("through", T.book(bars, "through"))):
        b = dict(book)
        for k in ("NQ:NY", "ES:NY"):
            b[k], cut, skip = rewrite(book[k], k.split(":")[0], friend, bars)
            print(f"  {fill:<7} {k}: closed early {cut}, skipped {skip} of {len(book[k])}")
        for w in ("JUDGED", "HOLDOUT"):
            st = [M.capped(M.window(t, w), DLL) for t in b.values()]
            rows, n, _ = L.plan(st, False, True, True)
            res[(fill, w)] = M.pstats(L.series(rows, w), w)
            print(f"  {fill:<7} {w:<7} ${res[(fill, w)][1]:>7,.0f}/yr (cash ${res[(fill, w)][2]:>6,.0f}, events {n})", flush=True)
    j, h = res[("touch", "JUDGED")][1], res[("touch", "HOLDOUT")][1]
    checks = {"JUDGED >= 0.9 x P5": j >= 0.9 * P5_843["JUDGED"], "HOLDOUT >= 0.9 x P5": h >= 0.9 * P5_843["HOLDOUT"]}
    print(f"\n  vs P5 under #843: JUDGED {j / P5_843['JUDGED'] - 1:+.1%}, HOLDOUT {h / P5_843['HOLDOUT'] - 1:+.1%}")
    print("PASS checks: " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #846 {'PASS (adopt: shadow the friend model in the bot)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
