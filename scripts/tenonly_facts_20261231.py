"""TENONLY, two facts about the bot's own trades that FXC's rules need: SOCKET=.. python3 -I scripts/simrun.py scripts.tenonly_facts_20261231
1. lots if they may never be raised after a losing trade (rule 50), as a share of the lots the bot wants; 2. share of clean mornings held at least 10 minutes (a "qualifying day", rule 03)."""
import numpy as np

import scripts.split_20261230 as Q
from scripts.simready import init

if __name__ == "__main__":
    G = init()
    P = G.N._P
    t = P["t"]["66"]
    print("fields:", sorted(P)[:60], sorted(t))
    S, pts, eff = (np.array(x, float) for x in (t["S"], t["pts"], P["eff"]))
    ent, ex = (np.array(P[k], float) if k in P else None for k in ("ent", "ex"))
    Q.G = Q.A.G = G
    for n, m in P["per"].items() if "per" in P else {"all": np.ones(len(S), bool)}.items():
        k = np.flatnonzero(np.asarray(m, bool) & (eff >= .5) & (S > 0))
        want, last, lots, lost = 1 / S[k], np.inf, [], False
        for w, p in zip(want, pts[k]):
            x = min(w, last) if lost else w
            lots.append(x)
            last, lost = x, p < 0
        r = np.array(lots) / want
        print(n, len(k), "clean mornings | lots kept:", f"average {r.mean():.3f}, lowest tenth {np.quantile(r, .1):.3f}", "| held 10 min:", None if ex is None or ent is None else f"{np.mean((ex - ent)[k] >= 10):.0%}, of the losing ones {np.mean((ex - ent)[k][pts[k] < 0] >= 10):.0%}")
