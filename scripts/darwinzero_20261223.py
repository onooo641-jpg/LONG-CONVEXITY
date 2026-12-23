"""OTHERTYPES B: what Darwinex Zero would pay for the bot (docs/PREREG_OTHERTYPES_20261223.md).

    uv run --with numba python -u -m scripts.darwinzero_20261223
"""
import numpy as np
import pandas as pd

import scripts.cfdother2_20261223 as X

X.MK = "NQ"
b = X.setup()
for f, k in ((.1, 8.), (.1, 5.), (.2, 5.)):
    tr = X.trades(("DRIVE0930+5", 1, f, k, 390))
    r = tr[:, 2] - 1e-4 / tr[:, 5]                      # R net of 1 bp
    m = pd.Series(r, index=pd.to_datetime(b.ts.to_numpy()[tr[:, 0].astype(int)])).resample("MS").sum()
    for lab, lo, hi in (("2016-20", "2016", "2020"), ("2021-23", "2021", "2023"), ("2024-26", "2024", "2026")):
        x = m[lo:hi]
        past = m[:lo].iloc[:-1] if lo != "2016" else x   # scale from earlier months only (first window: itself, context)
        s = .065 / 1.645 / past.std()
        eq = (x * s).cumsum()
        hw = np.maximum.accumulate(np.r_[0, eq.to_numpy()])[-1] * 12 / len(x)       # high-water profit per year, share of allocation
        sh = x.mean() / x.std() * 12 ** .5
        print(f"f{f} k{k:g} {lab}: Sharpe {sh:.2f}, scaled return {x.mean() * s * 12:.1%}/yr | minimum allocations EUR {hw * .15 * 9e4 - 456:,.0f}/yr | maximum allocations EUR {hw * .15 * 1.125e6 - 456:,.0f}/yr")
