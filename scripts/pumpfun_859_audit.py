"""#859 Addendum D bug checks on the Stage 1 data (no network): 10 positive trades recomputed by hand from raw GeckoTerminal
records; zero-trade coins scored as a round-trip loss at a flat price; mean without the top 1% of trades.

    uv run python -m scripts.pumpfun_859_audit | tee docs/jx_runs/pumpfun_859_audit.txt
"""
import random

import scripts.pumpfun_859_20261202 as P


def main():
    coins, gt, early = P.load(P.FIX_EPOCH)
    rows, status = P.coin_rows(coins, gt, early)
    ok = [r for r in rows if "trades" in r and "b10" in r and not r["trap"]]
    vals = [r["b10"][0] for r in ok]
    print(f"filtered 10 s trades: {len(vals)}, mean {sum(vals)/len(vals):+.2%}")
    # 1. hand recomputation of 10 random positive trades
    pos = [r for r in ok if r["b10"][0] > 0]
    rnd = random.Random(1)
    print("\n1. Ten positive trades recomputed by hand (entry VWAP of non-creator buys after the creation slot to t0+10 s; "
          "first trigger after t0+10 s; fill = next trade):")
    for r in rnd.sample(pos, min(10, len(pos))):
        tr, t0 = r["trades"], r["t0"]
        slot0 = tr[0]["slot"] if tr[0]["t"] <= t0 + 2 else None
        buys = [x for x in tr if (slot0 is None or x["slot"] > slot0) and x["t"] <= t0 + 10 and x["buy"] and x["w"] != r["creator"]]
        entry = (sum(x["sol"] for x in buys) / sum(x["tok"] for x in buys)) if buys else None
        if entry is None:
            before = [x for x in tr if x["t"] <= t0 + 10]
            entry = before[-1]["sol"] / before[-1]["tok"]
        after = [x for x in tr if x["t"] > t0 + 10]
        fill, why = None, "mark"
        for i, x in enumerate(after):
            p = x["sol"] / x["tok"]
            if p >= 2 * entry or p <= 0.5 * entry or x["t"] >= t0 + 10 + 1800:
                nx = after[i + 1] if i + 1 < len(after) else x
                fill, why = nx["sol"] / nx["tok"], ("tp" if p >= 2 * entry else "sl" if p <= 0.5 * entry else "time")
                break
        if fill is None:
            fill = (after[-1] if after else [x for x in tr if x["t"] <= t0 + 10][-1])
            fill = fill["sol"] / fill["tok"]
        hand = P.net(entry, fill)
        print(f"   {r['mint'][:10]} entry {entry:.3e} exit {fill:.3e} ({why}) x{fill/entry:5.2f} -> hand {hand:+.1%} "
              f"scorer {r['b10'][0]:+.1%} {'OK' if abs(hand - r['b10'][0]) < 1e-9 else 'MISMATCH'}")
    # 3. coins with no trades at all, scored as a flat round trip (fees + costs)
    flat = P.net(1e-7, 1e-7)
    n0 = status.get("no_trades", 0)
    print(f"\n3. Zero-trade coins excluded: {n0}. If each were a filtered trade at a flat price ({flat:+.1%}): "
          f"mean {(sum(vals) + n0 * flat) / (len(vals) + n0):+.2%}")
    # 5. without the top 1% of trades
    k = max(1, len(vals) // 100)
    trimmed = sorted(vals)[:-k]
    print(f"\n5. Without the top {k} trade(s) (top 1%): mean {sum(trimmed)/len(trimmed):+.2%} "
          f"(top trade(s): {', '.join(f'{v:+.0%}' for v in sorted(vals)[-k:])})")


if __name__ == "__main__":
    main()
