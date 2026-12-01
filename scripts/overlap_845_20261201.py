"""#845 measurement: how often each #829 stream is opposite a friend trade at the same time (2021+).

    uv run python -m scripts.overlap_845_20261201 | tee docs/jx_runs/overlap_845_20261201.txt
"""
import sys
sys.argv += ["--lucid-cons", "0.40"]
import pandas as pd
import scripts.own_portfolio_822_20261201 as M
import scripts.p5_robust_829_20261201 as P
import scripts.stream_pool_832_20261201 as SP
bars = {"NQ": SP.bars("NQ"), "ES": SP.bars("ES")}
book = P.book(bars)
f = M.all_trades()[M.FRIEND]
f = f[(f.entry_ts >= pd.Timestamp("2021-01-01", tz="UTC"))]
for k, t in book.items():
    t = t[t.entry_ts >= pd.Timestamp("2021-01-01", tz="UTC")]
    n_opp = n_first_own = 0
    for r in t.itertuples():
        o = f[(f.entry_ts < r.exit_ts) & (f.exit_ts > r.entry_ts) & (f.direction != r.direction)]
        if len(o):
            n_opp += 1
            n_first_own += int((o.entry_ts > r.entry_ts).any())
    print(f"{k:<10} own trades {len(t):>4} | overlap opposite to a friend trade {n_opp:>4} ({n_opp/len(t):.0%}); own entered first in {n_first_own}")
print("friend trades 2021+:", len(f))
