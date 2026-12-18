"""Check (CFDFWD prereg): the standalone forward code reproduces the backtest trades on NQ 2026-10-20..28.

    uv run python -u -m scripts.forward_cfd_check
"""
import numpy as np
import pandas as pd

import scripts.cfdbest_20261217 as B
import scripts.cfdfirms3_20261217 as F3
import scripts.cfdimprove_20261217 as CI
import scripts.forward_cfd as FC

F3.setup()
full = B.bars("NQ", "2026-06-01", "2026-10-29")
c = B.mcache(full)
days7 = sorted(pd.to_datetime(full.trading_date).dt.date.astype(str).unique())[-8:-1]
got = pd.DataFrame(FC.trades(full[full.trading_date.astype(str).isin(days7)], c["M"], set(days7)))
CI.EMERG = float("inf")
exp = []
for fam, T, h2 in FC.RULES:
    for ent, S, px, legs, ts in CI.days(c, ((fam, T), .125, 8), h2, False):
        d = str(pd.Timestamp(ent).tz_localize("UTC").tz_convert("America/New_York").date())
        if d in days7:
            exp.append((d, f"{fam}{T}", "H2" if h2 else "plain", round(legs[0]["pts"], 2), legs[0]["kind"]))
e = pd.DataFrame(exp, columns=["date", "rule", "hold", "pts", "kind"])
m = got.merge(e, on=["date", "rule", "hold"], suffixes=("", "_bt"))
print("rows forward", len(got), "backtest", len(e), "matched", len(m), "pts equal", int((m.pts == m.pts_bt).sum()),
      "exit kind equal", int((m.exit_kind == m.kind).sum()))
b5 = full.set_index("ts")[["open", "high", "low", "close"]].resample("5min").agg(
    {"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
m5, m1 = FC.prior_median(FC.rth_ranges(b5)), FC.prior_median(FC.rth_ranges(full))
k = [x for x in m1 if np.isfinite(m1[x]) and x in m5 and np.isfinite(m5[x])]
diff = np.array([m5[x] / m1[x] - 1 for x in k])
print(f"median range 5m vs 1m: mean {diff.mean():+.2%}, max abs {np.abs(diff).max():.2%} over {len(k)} days")
