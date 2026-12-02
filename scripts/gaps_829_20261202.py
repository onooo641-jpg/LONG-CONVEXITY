"""Longest gaps between trades per #829 stream since 2021 (TTP inactivity breach at 21 days; Lucid deletes after 30 days).

    uv run python -m scripts.gaps_829_20261202 | tee docs/jx_runs/gaps_829_20261202.txt
"""
import sys

sys.argv += ["--lucid-cons", "0.40"]
import pandas as pd  # noqa: E402

import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402

book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
for k, t in book.items():
    t = t[t.entry_ts >= pd.Timestamp("2021-01-01", tz="UTC")].sort_values("entry_ts")
    g = t.entry_ts.diff().dt.total_seconds() / 86400
    print(f"{k:<10} trades {len(t):>4}  max gap {g.max():5.1f} days  gaps >14d: {(g > 14).sum():>2}  >21d: {(g > 21).sum():>2}  >30d: {(g > 30).sum():>2}")
