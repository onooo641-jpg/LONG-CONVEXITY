"""#522 alone vs the #389/#522 engine merge on Hyperliquid and dYdX (R12 100-order cap), harsh fills, $15K pot
(docs/PREREG_529_EXECUTOR_20261201.md v3 restatement; ledger EX4).

    uv run python -m scripts.restate_529_522only_20261201 | tee docs/jx_runs/restate_529_522only_20261201.txt
"""
import scripts.batch_nf35_20261128 as N35
import scripts.batch_r12_20261129 as R12
import scripts.batch_r1_20261128 as R1
import scripts.batch_r9_20261129 as R9
import scripts.batch_wk_20261128 as WK


def main():
    hl = WK.load_hl("uncharted_385_candles", "coin")
    v = N35.venues()
    for name, d, costs, k in (("hyperliquid", hl, R9.HL_COST, None), ("dydx (cap 100 orders)", v["dydx"], R9.VENUE_COST, 100)):
        merged = R12.raw(d, costs, 0.02, 3.0)
        only = R1._fills(d, "522", costs, 0.02, 3.0)
        if k:
            o = R12.orders(d)
            merged = R12.capped(merged, o, k)
            only = R12.capped(only, o.assign(n=1), k)   # #522-only places one order per coin-day
        a, b = R12.usd(R12.book(merged)), R12.usd(R12.book(only))
        print(f"{name}: engine merge ${a:,.0f}/yr; #522 alone ${b:,.0f}/yr ({b / a:.0%})")


if __name__ == "__main__":
    main()
