"""CFDOTHER context (after the first run, cannot make a pass): Vanta upper bound, straight to a 300K Pro account at promotion.
Same env as cfdother_20261223; uv run python -u -m scripts.cfdotherv_20261223"""
import multiprocessing as mp

import scripts.cfdother_20261223 as O


def main():
    import scripts.cfdaudit_20261218 as A
    import scripts.cfdimprove_20261217 as CI
    names = [n for n in O.PROG if n.startswith("Vanta")]
    for n in names:
        r = O.PROG[n][0]
        r["live"]["funded"]["split"] = r["funded"]["split"] * 3.0
    O.F3.P.update({n: (O.PROG[n][0], 8, .01, "ctx") for n in names})
    base = CI.choices
    CI.choices = lambda: {**base(), **{n: (("OD", 575), 0.125, 8) for n in names}}
    for n in names:
        A.SET[n] = (False, .01, 0)
        CI.LEV[n] = 8
    O.K2.setup()
    jobs = [(n, er, rf, None, x, True) for n in names for er, rf in ((.0075, .005), (.015, .01)) for x in (0.0, 2.0, 5.0)]
    with mp.get_context("fork").Pool(4) as p:
        for (n, er, rf, _, x, _), (o, fp) in p.map(O.run, jobs, chunksize=1):
            y, cash = o["2024-26"][:2]
            print(f"  {n:26s} {er:.2%}/{rf:.2%} +{x:.0f}pt | " + " ".join(f"{o[w][0]:>9,.0f}" for w in O.SB.WINS)
                  + f" | cash {cash:>7,.0f} ratio {y / cash:>5.1f} bought {o['2024-26'][2]:>3d}")


if __name__ == "__main__":
    main()
