"""#823: #822's own strategies at DayTraders Static (docs/PREREG_823_OWN_STRATEGIES_DAYTRADERS_20261201.md).

    uv run python -m scripts.own_dt_823_20261201 | tee docs/jx_runs/own_dt_823_20261201.txt
"""
from __future__ import annotations

import contextlib
import io

import scripts.own_portfolio_822_20261201 as M
from scripts.marketmix_20261120 import no_cross_hedge

with contextlib.redirect_stdout(io.StringIO()):
    from scripts.prop_search3_p2_20261126 import dt_static

OWN5 = ["silver_bullet", "turtle_soup", "ob_retest", "breaker_retest", "sfp_reversal"]
DT = {"DayTraders 150K Static $90+$5": (dt_static(150, 90.0), None), "DayTraders 100K Static $75+$5": (dt_static(100, 75.0), None)}


def main() -> int:
    tr = M.all_trades()
    print("#823 own strategies at DayTraders Static\n")
    chosen = {}
    for prod, (rules, dll) in DT.items():
        print(f"(1) SINGLE ACCOUNTS, {prod}")
        chosen[prod] = []
        for n in [M.FRIEND] + OWN5:
            parts = []
            for w in ("SEARCH", "VALIDATE", "HOLDOUT"):
                real, dip, fmed, fpos = M.single(M.window(tr[n], w), rules, dll)
                parts.append(f"{w[:4]} real ${real:>8,.0f} flip ${fmed:>8,.0f} ({fpos:.0%}) dip ${dip:>7,.0f}")
                if w == "SEARCH" and n != M.FRIEND and real > 0 and fmed > 0:
                    chosen[prod].append(n)
            print(f"  {n:<16} " + " | ".join(parts), flush=True)
        print(f"  SELECTED on SEARCH: {chosen[prod] or 'none'}\n")

    res = {}
    for prod, (rules, dll) in DT.items():
        members = chosen[prod]
        if not members:
            continue
        f, sk = no_cross_hedge({n: tr[n] for n in members})
        print(f"(2) P-own at {prod}: {len(members)} accounts; anti-hedge skipped " + ", ".join(f"{k} {v}" for k, v in sk.items()))
        for w in ("JUDGED", "HOLDOUT"):
            net, py, cash = M.pstats(sum(M.series(f[n], rules, dll, w) for n in members), w)
            res[(prod, w)] = (net, py, cash)
            print(f"     {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>8,.0f} | net per $ cash {net / max(cash, 1):.2f}")

    # plan F: Topstep 5 x friend + Lucid 5 own + DayTraders 150K P-own, anti-hedge across all
    p150 = "DayTraders 150K Static $90+$5"
    if chosen[p150]:
        names = [M.FRIEND] + OWN5
        f, sk = no_cross_hedge({n: tr[n] for n in names})
        (tl, td), (ll, ld) = M.PRODUCTS["Topstep"], M.PRODUCTS["Lucid"]
        dr, dd = DT[p150]
        print("\n(3) Plan F = Topstep 5 x friend + Lucid 5 own + DayTraders 150K one per selected own strategy "
              "(anti-hedge across all; skipped " + ", ".join(f"{k} {v}" for k, v in sk.items()) + ")")
        for w in ("JUDGED", "HOLDOUT"):
            s = 5 * M.series(f[M.FRIEND], tl, td, w) + sum(M.series(f[n], ll, ld, w) for n in OWN5) \
                + sum(M.series(f[n], dr, dd, w) for n in chosen[p150])
            net, py, cash = M.pstats(s, w)
            print(f"     {w:<8} net ${net:>9,.0f} (${py:>7,.0f}/yr) | cash on hand ${cash:>8,.0f} | net per $ cash {net / max(cash, 1):.2f}")

    if (p150, "JUDGED") not in res:
        print("\nVERDICT #823 FAIL: nothing selected")
        return 0
    n_j, py_j, c_j = res[(p150, "JUDGED")]
    checks = {"3+ strategies": len(chosen[p150]) >= 3, "net >= $5K/yr": py_j >= 5000, "cash on hand <= $10K": c_j <= 10_000,
              "holdout net > 0": res[(p150, "HOLDOUT")][0] > 0}
    print("\nPASS checks (P-own, DayTraders 150K Static, 2021-26): " + ", ".join(f"{k} {'yes' if v else 'NO'}" for k, v in checks.items()))
    print(f"VERDICT #823 {'PASS (forward log shared with #822)' if all(checks.values()) else 'FAIL'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
