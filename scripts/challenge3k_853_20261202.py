"""#853: #829's streams on Topstep's $3K Challenge, net per $49 attempt (docs/PREREG_853_TOPSTEP_3K_CHALLENGE_OWN_20261202.md).

    uv run python -m scripts.challenge3k_853_20261202 | tee docs/jx_runs/challenge3k_853_20261202.txt
"""
from __future__ import annotations

import sys

import numpy as np

sys.argv += ["--lucid-cons", "0.40"]
import scripts.own_portfolio_822_20261201 as M  # noqa: E402
import scripts.p5_robust_829_20261201 as P  # noqa: E402
import scripts.stream_pool_832_20261201 as SP  # noqa: E402
from scripts.radar_price import flip  # noqa: E402

PRICE, TARGET, MLL, CAP, PAY = 49.0, 3000.0, 1000.0, 10, 3000.0


def attempts(t):
    """Same rule as prop_search2_c2.challenge(); returns (attempts, passes, net, trades used)."""
    k = np.minimum(1.0, CAP / np.maximum(t["contracts"].to_numpy(), 1))
    pnl, mae = t["net_pnl"].to_numpy() * k, t["mae_usd"].to_numpy() * k
    n_att, n_pass, net, bal, rnd = 1, 0, -PRICE, 0.0, 1
    for x, m in zip(pnl, mae):
        if bal - m <= -MLL or bal + x <= -MLL:
            net -= PRICE
            n_att += 1
            bal, rnd = 0.0, 1
            continue
        bal += x
        if bal >= TARGET:
            if rnd == 1:
                bal, rnd = 0.0, 2
            else:
                net += PAY - PRICE
                n_pass += 1
                n_att += 1
                bal, rnd = 0.0, 1
    return n_att, n_pass, net, len(t)


def sizes_main() -> int:
    """Addendum A: $1.5K and $6K Challenges, same per-attempt test."""
    global PRICE, TARGET, MLL, CAP, PAY
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#853 addendum A: other Topstep Challenge sizes, #829 streams, per attempt\n")
    for name, p_, tgt, mll, cap, pay in (("$1.5K ($39, 2 micros)", 39.0, 1500.0, 500.0, 2, 1500.0),
                                         ("$6K ($149, 10 micros)", 149.0, 6000.0, 2000.0, 10, 6000.0)):
        PRICE, TARGET, MLL, CAP, PAY = p_, tgt, mll, cap, pay
        out = []
        for w in ("JUDGED", "HOLDOUT"):
            a_s = p_s = n_s = 0
            for t in book.values():
                a, pz, n, _ = attempts(M.window(t, w))
                a_s, p_s, n_s = a_s + a, p_s + pz, n_s + n
            out.append(f"{w} {a_s} attempts, {p_s} paid, ${n_s / a_s:,.0f}/attempt")
        rng = np.random.default_rng(1)
        meds = []
        for _ in range(200):
            a_s = n_s = 0
            for t in book.values():
                x = M.window(t, "VALIDATE")
                g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
                a, pz, n, _ = attempts(flip(x, g, c, rng.choice([-1, 1], len(x))))
                a_s, n_s = a_s + a, n_s + n
            meds.append(n_s / a_s)
        print(f"  {name:<22}: " + " | ".join(out) + f" | coin flip ${np.median(meds):,.0f}/attempt ({np.mean(np.array(meds) > 0):.0%} positive)",
              flush=True)
    return 0


def main() -> int:
    if "--sizes" in sys.argv:
        return sizes_main()
    book = P.book({"NQ": SP.bars("NQ"), "ES": SP.bars("ES")})
    print("#853 Topstep $3K Challenge ($49, two rounds of +$3,000 before -$1,000 static, 10 micros), #829 streams\n")
    for w in ("JUDGED", "HOLDOUT"):
        tot_a = tot_p = tot_n = 0
        for k, t in book.items():
            a, p, n, nt = attempts(M.window(t, w))
            tot_a, tot_p, tot_n = tot_a + a, tot_p + p, tot_n + n
            print(f"  {w:<7} {k:<10}: {a:>4} attempts, {p:>3} paid ({p / a:.1%}), net ${n:>8,.0f} = ${n / a:>6,.0f}/attempt, "
                  f"{nt / a:.1f} trades/attempt", flush=True)
        print(f"  {w:<7} pooled    : {tot_a} attempts, {tot_p} paid ({tot_p / tot_a:.1%}), ${tot_n / tot_a:,.0f} per attempt\n")
    rng = np.random.default_rng(1)
    meds = []
    for _ in range(200):
        a_s = n_s = 0
        for t in book.values():
            x = M.window(t, "VALIDATE")
            g, c = x["gross_pnl"].to_numpy(), (x["gross_pnl"] - x["net_pnl"]).to_numpy()
            a, p, n, _ = attempts(flip(x, g, c, rng.choice([-1, 1], len(x))))
            a_s, n_s = a_s + a, n_s + n
        meds.append(n_s / a_s)
    print(f"  VALIDATE coin flips: median ${np.median(meds):,.0f} per attempt ({np.mean(np.array(meds) > 0):.0%} positive)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
