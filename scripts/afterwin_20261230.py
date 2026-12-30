"""Description only: is the bot's next clean-morning trade better after a win than after losses? 2016 to Nov 2026, NQ 1-minute bars, after costs.
uv run python -W ignore scripts/afterwin_20261230.py"""
import sys

import numpy as np

sys.path.insert(0, "scripts")
from cfdadapt_20261230 import Day, days

D = [x for x in map(Day, days("2015-10-01")) if str(x.d) >= "2016"]
r = np.array([x.fixed(576, False)[0] for x in D])                             # every morning, as in the trial
c = np.array([(k := x.at(576)) is not None and k[1] != 0 and k[2] >= .5 for x in D])
w = r > 0
print(f"every morning {w.mean():.1%} win; clean {w[c].mean():.1%}, {r[c].mean():+.3f} a trade")
i = np.arange(len(r))
prev, prev2, prev3 = np.r_[False, w[:-1]], np.r_[False, False, w[:-2]], np.r_[False, False, False, w[:-3]]
ok = i >= 3
for name, k in (("the night before won", prev), ("the last two nights lost", ~prev & ~prev2), ("the last three nights lost", ~prev & ~prev2 & ~prev3)):
    q = ok & c & k
    # the next 10 clean trades after such a night
    s = [r[z[:10]].sum() for j in i[ok & k] if len(z := j + np.flatnonzero(c[j:j + 60])) >= 10]
    print(f"{name}: next clean trade {w[q].sum()} of {q.sum()} = {w[q].mean():.1%}, {r[q].mean():+.3f} stops (error {r[q].std() / np.sqrt(q.sum()):.3f}); next 10 clean trades {np.mean(s):+.2f} stops")
g = np.diff(np.flatnonzero(w))
print("nights until the next win: middle", int(np.median(g)), "average", round(g.mean(), 1), "| more than 10 nights", f"{np.mean(g > 10):.0%}")
