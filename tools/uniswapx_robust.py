"""Robust stats for a #820 shadow window (median, positive share, 5%-trimmed mean) at each margin. Read-only.

    python3 tools/uniswapx_robust.py data/uniswapx_shadow2
"""
import statistics as S
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import tools.uniswapx_shadow as U  # noqa: E402


def main(d):
    U.B.set_dir(d)
    rows = U.load_rows()
    print(f"{d}: robust post-fill profit per won order (bps)")
    for m in U.MARGINS:
        p = []
        for r in rows:
            if not r.get("q0") or r.get("settled_out") is None:
                continue
            q = r["q0"][0] * (1 - m / 1e4)
            if q >= r["settled_out"] and r.get("qpost"):
                p.append((r["qpost"][0] - q) / r["settled_out"] * 1e4)
        if not p:
            continue
        p.sort()
        trim = p[len(p) // 20: len(p) - len(p) // 20]
        print(f"  margin {m:>2}: n={len(p):>3} mean {S.mean(p):+7.2f} median {S.median(p):+6.2f} positive "
              f"{sum(x > 0 for x in p) / len(p):5.1%} trimmed5% {S.mean(trim):+7.2f} min {p[0]:+7.1f} max {p[-1]:+7.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
