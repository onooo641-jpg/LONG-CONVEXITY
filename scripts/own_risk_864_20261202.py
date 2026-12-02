"""#864 risk per trade for the #829 own streams at Lucid (docs/PREREG_864_OWN_STREAMS_RISK_20261202.md).

    uv run python -m scripts.own_risk_864_20261202 | tee docs/jx_runs/own_risk_864_20261202.txt
"""
import sys

sys.argv += ["--lucid-cons", "0.40", "--mae-dll"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
from ict import data as D  # noqa: E402
from scripts.es_test import bars_for  # noqa: E402
from scripts.prop_config_863_robust import LADDER, capped_mae  # noqa: E402
from scripts.radar_price import scaled  # noqa: E402

M.capped = capped_mae
lr, ldll = M.PRODUCTS["Lucid"]
RULES, DLL = M.R(lr, funded_ladder=LADDER), ldll
WINS = ("SEARCH", "VALIDATE", "HOLDOUT")


def port(book, r, w):
    return sum(M.series(scaled(t, r / 900), RULES, DLL, w) for t in book.values())


def flips(book, r):
    out = [M.single(scaled(t, r / 900), RULES, DLL) for t in book.values()]
    return sum(x[0] for x in out), sum(x[2] for x in out)


def main():
    book = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    print("#864 own five streams at Lucid (scaling plan, DLL on open loss), risk per trade, 5 accounts\n")
    res = {}
    for r in (500, 700, 900, 1100, 1300, 1500, 2000):
        res[r] = {w: M.pstats(port(book, r, w), w) for w in WINS}
        info = " [info]" if r > 1300 else ""
        print(f"  ${r:>5,}{info:<7} " + " | ".join(f"{w[:4]} ${res[r][w][1]:>8,.0f}/yr cash ${res[r][w][2]:>6,.0f}" for w in WINS),
              flush=True)
    base = res[900]
    ok = [r for r in (500, 700, 900, 1100, 1300) if res[r]["VALIDATE"][2] <= 1.5 * base["VALIDATE"][2]]
    pick = max(ok, key=lambda r: res[r]["VALIDATE"][1])
    f900, fpick = flips(book, 900), flips(book, pick)
    adopt = (pick != 900 and res[pick]["HOLDOUT"][1] >= 1.15 * base["HOLDOUT"][1]
             and res[pick]["SEARCH"][1] >= base["SEARCH"][1] and fpick[1] >= f900[1])
    print(f"\n  full 2016-26 real / coin-flip median (sum of 5): $900 ${f900[0]:,.0f} / ${f900[1]:,.0f}; "
          f"${pick} ${fpick[0]:,.0f} / ${fpick[1]:,.0f}")
    print(f"VERDICT #864: pick ${pick} on VALIDATE -> {'ADOPT' if adopt else 'keep $900'}")


if __name__ == "__main__":
    main()
