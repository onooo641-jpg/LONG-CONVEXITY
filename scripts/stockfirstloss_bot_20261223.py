"""STOCKFIRSTLOSS context: the bot's exact setting (NQ +5m follow, stop 0.125, target 8), and its timing against the tick replay.

    uv run --with numba python -u -m scripts.stockfirstloss_bot_20261223
"""
import numpy as np
import pandas as pd

import scripts.stockfirstloss_20261223 as X


def main():
    X._G["NQ"] = A, u, M = X.days("NQ")
    a, out = X.job(("NQ", 5, 1, .125, 8.))
    for n, v in out.items():
        X.show(n, a, v)
    print("Own $10K deposit, keep 100%, every risk size:")
    tr = X.walk(*A, u, M, 5, 1, 0, 385, .125, 8.)
    for r in X.OWN:
        print(f"  risk {r:.1%}: " + " ".join(f"{w} {(z := X.call(X.own, w, tr, 1e4, r, 1., 1.5e-4))[0]:>7,.0f} (most put in {z[1]:,.0f})" for w in X.WIN))
    z = tr[:, 1] - 1.5e-4 / tr[:, 4]
    for w, (lo, hi) in X.WIN.items():
        q = z[(tr[:, 0] >= lo) & (tr[:, 0] < hi)]
        print(f"  {w}: {len(q)} trades, {q.mean():+.3f} R after cost, t {q.mean() / q.std() * len(q) ** .5:.1f}, deepest losing stretch {(np.maximum.accumulate(np.cumsum(q)) - np.cumsum(q)).max():.0f} R")
    c = pd.read_csv("data/public/cfdlever_us100_eaquote_path.csv")
    c = c[(c.rule == "OD575") & (c.h2 == 0)]
    i = {str(np.datetime64(int(d), "D")): q for q, d in enumerate(u)}
    c = c[c.date.isin(i)]
    q = np.array([i[d] for d in c.date])
    for nm, m in (("09:35:00", 4), ("09:36:00", 5)):
        print(f"  tick replay direction equals the futures direction at {nm}: {(np.sign(A[3][q, m] - A[0][q, 0]) == c.d.to_numpy()).mean():.1%} of {len(c)} days")


if __name__ == "__main__":
    main()
