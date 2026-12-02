"""#863 addendum A robustness: Lucid with its funded scaling plan, grid extension, coin flip and dip, cap binding.

    uv run python -m scripts.prop_config_863_robust | tee docs/jx_runs/prop_config_863_robust.txt
"""
import sys

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402

LADDER = ((1000.0, 20), (2000.0, 30), (float("inf"), 40))
lr, ldll = M.PRODUCTS["Lucid"]
M.PRODUCTS["Lucid+ladder"] = (M.R(lr, funded_ladder=LADDER), ldll)
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")


def capped_mae(t, dll):
    """Lucid's soft DLL closes a position once the open loss reaches the limit: a trade whose worst open loss (mae_usd)
    reaches the DLL ends at -DLL, even if it later recovered to a win. (marketmix's `capped` only clipped the final
    P&L, which keeps those recoveries; harmless at $900 risk, optimistic once risk exceeds the DLL.)"""
    if not dll:
        return t
    import numpy as np
    net = t["net_pnl"].to_numpy().copy()
    hit = t["mae_usd"].to_numpy() >= dll
    net[hit] = -dll
    return t.assign(net_pnl=np.maximum(net, -dll), gross_pnl=np.where(hit, -dll, t["gross_pnl"].to_numpy()))


if "--mae-dll" in sys.argv:
    M.capped = capped_mae


def main():
    fr = M.all_trades()[M.FRIEND]
    print("#863 addendum A: friend's strategy, risk per trade, one account"
          + (" -- Lucid DLL applied on open loss (mae_usd)" if "--mae-dll" in sys.argv else "") + "\n")
    for prod in (("Lucid+ladder",) if "--mae-dll" in sys.argv else ("Topstep", "Lucid+ladder")):
        rules, dll = M.PRODUCTS[prod]
        for r in (900, 1100, 1300, 1500, 1700, 2000):
            t = scaled(fr, r / 900)
            s = {w: M.pstats(M.series(t, rules, dll, w), w) for w in WINS}
            line = " | ".join(f"{w[:4]} ${s[w][1]:>7,.0f}/yr" for w in WINS)
            extra = ""
            if r in (900, 1300):
                real, dip, fmed, fpos = M.single(t, rules, dll)
                extra = f" | full 2016-26: real ${real:>8,.0f}, coin flip ${fmed:>8,.0f} ({fpos:.0%}), dip ${dip:>7,.0f}"
            cap = (t["contracts"] >= 40).mean()
            print(f"  {prod:<12} ${r:>5,}{' [info]' if r > 1300 else '       '} {line}{extra} | trades >= 40 micros {cap:.0%}",
                  flush=True)
        print()


if __name__ == "__main__":
    main()
