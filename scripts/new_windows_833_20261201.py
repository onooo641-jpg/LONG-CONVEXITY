"""#833: GLOBEX and PREMKT windows for the Lucid streams (docs/PREREG_833_NEW_WINDOWS_20261201.md).

    uv run python -m scripts.new_windows_833_20261201 | tee docs/jx_runs/new_windows_833_20261201.txt
"""
from __future__ import annotations

import sys

import pandas as pd

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from backtest.engine import simulate  # noqa: E402
from scripts.marketmix_20261120 import no_cross_hedge  # noqa: E402
from strategies.session_orb import SessionORBConfig, generate_orders  # noqa: E402

NEW = {"GLOBEX": (15, 30), "PREMKT": (15,)}
P5 = [("NQ", "ASIA", 30), ("NQ", "LONDON", 30), ("NQ", "NY", 15), ("ES", "NY", 15), ("ES", "LONDON", 30)]
REF = {"JUDGED": 14951.0, "HOLDOUT": 14875.0}
RULES, DLL = M.PRODUCTS["Lucid"]
CACHE = M.CACHE.parent / "own833"


def build():
    CACHE.mkdir(parents=True, exist_ok=True)
    out = {}
    for mk in ("NQ", "ES"):
        lo, hi = SP.MARKETS[mk]
        need = [(w, L) for w, Ls in NEW.items() for L in Ls if not (CACHE / f"{mk}_{w}_{L}.parquet").exists()]
        if need:
            b, c = SP.bars(mk), SP.cfg_for(mk)
            for w, L in need:
                o = generate_orders(b, SessionORBConfig(session=w, range_minutes=L, target_r=1.25, min_range=lo, max_range=hi))
                M._filled(simulate(o, b, c)).to_parquet(CACHE / f"{mk}_{w}_{L}.parquet", index=False)
                print(f"  built {mk} {w} {L}m: {len(o)} orders", flush=True)
        for w, Ls in NEW.items():
            for L in Ls:
                out[(mk, w, L)] = pd.read_parquet(CACHE / f"{mk}_{w}_{L}.parquet")
    return out


def main() -> int:
    new = build()
    pool = SP.build()
    print("#833 GLOBEX (18:00-19:55) and PREMKT (08:30-09:25) windows, NQ/ES, LucidFlex 40% rule, 1.25R\n")
    cand, flipval = {}, {}
    for key, t in {**{k: pool[k] for k in P5}, **new}.items():
        parts = []
        for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
            real, dip, fmed, fpos = M.single(M.window(t, w), RULES, DLL)
            parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>7,.0f}")
            if w == "SEARCH":
                s_real, ok = real, real > 0 and fmed > 0
            if w == "VALIDATE":
                flipval[key] = fmed
        tag = "P5 " if key in P5 else "new"
        print(f"  {tag} {key[0]:<3} {key[1]:<6} {key[2]:>2}m {len(t) / 10.83:>4.0f}/yr | " + " | ".join(parts), flush=True)
        if key in P5 or ok:
            mk, win, L = key
            if key in P5 or (mk, win) not in {(a, b) for a, b, _ in cand} or s_real > cand.get((mk, win, L), -1e18):
                cand[key] = s_real
    # best L per new (market, window)
    best = {}
    for (mk, win, L), r in cand.items():
        if (mk, win) not in best or r > best[(mk, win)][1]:
            best[(mk, win)] = (L, r)
    ranked = sorted(best.items(), key=lambda kv: -kv[1][1])
    sel, used = [], set()
    for (mk, win), (L, r) in ranked:
        if win in used:
            continue
        sel.append((mk, win, L))
        used.add(win)
        if len(sel) == 5:
            break
    print("\nSELECTED (one per window, by SEARCH real): " + ", ".join(f"{a} {b} {c}m" for a, b, c in sel))
    tr = {**{k: pool[k] for k in P5}, **new}
    acct = {f"{a}:{b}:{c}": tr[(a, b, c)] for a, b, c in sel}
    f, sk = no_cross_hedge(acct)
    print("anti-hedge skipped " + ", ".join(f"{a} {n}" for a, n in sk.items()))
    res = {}
    for w in ("JUDGED", "HOLDOUT"):
        res[w] = M.pstats(sum(M.series(f[a], RULES, DLL, w) for a in acct), w)
        print(f"  {w:<8} ${res[w][1]:>7,.0f}/yr | cash on hand ${res[w][2]:>7,.0f}  (P5 ${REF[w]:,.0f}/yr)")
    newsel = [x for x in sel if x not in P5]
    print("new streams needing the replay gate: " + (", ".join(f"{a} {b} {c}m" for a, b, c in newsel) or "none"))
    checks = {">= P5 + $2K": res["JUDGED"][1] >= REF["JUDGED"] + 2000, "holdout > P5": res["HOLDOUT"][1] > REF["HOLDOUT"],
              "cash <= $10K": res["JUDGED"][2] <= 10_000, "validate flip > 0 (new)": all(flipval[x] > 0 for x in newsel)}
    print("\nPASS checks (replay gate separate): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #833 {'PROVISIONAL PASS (replay gate next)' if all(checks.values()) else 'FAIL (keep P5)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
