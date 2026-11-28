"""Batch D2 #678-#679: prop recycling with evaluations bought at sale prices (docs/PREREG_BATCH_D2_20261128.md).

    uv run python -m scripts.batch_d2_20261128 | tee docs/jx_runs/batch_d2_20261128.txt
"""
import contextlib
import dataclasses as dc
import io

with contextlib.redirect_stdout(io.StringIO()):
    import scripts.audit_all_prop_20261126 as A

R = dc.replace


def main():
    t = A.trades(A.orders, A.bars, 0)
    ref = A.price(t, A.BOT[0][1], A.BOT[0][2])
    bar_real, bar_dip = 0.5 * ref[0], 1.5 * ref[1]
    print(f"Bar (Topstep 50K Standard at list): real >= ${bar_real:,.0f}, coin flip >= $5,000, dip >= ${bar_dip:,.0f}\n")
    base = {}
    for d, num in ((0.0, "list"), (0.5, "#678 50% off"), (0.7, "#679 70% off")):
        print(f"{num}:")
        for name, rules, dll in A.VERIFIED:
            r = R(rules, one_time_price=rules.one_time_price * (1 - d)) if rules.one_time_price is not None else rules
            real, dip, fmed, fpos, _ = A.price(t, r, dll)
            ok = real >= bar_real and fmed >= 5000 and dip >= bar_dip
            if d == 0.0:
                base[name] = real
            gain = real - base.get(name, real)
            print(f"  {name:<62} real ${real:>8,.0f} ({gain:+,.0f} vs list) | coin flip ${fmed:>8,.0f} ({fpos:.0%}) | dip ${dip:>7,.0f} | "
                  f"{'QUALIFIES' if ok else 'fails'}", flush=True)
        print()


if __name__ == "__main__":
    main()
