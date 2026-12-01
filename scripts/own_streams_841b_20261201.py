"""#841 information only (after the verdict, not a test): DayTraders S2F 50K and TTP Instant 50K price grid for #829's streams.

    uv run python -m scripts.own_streams_841b_20261201 | tee docs/jx_runs/own_streams_841b_20261201.txt
"""
from __future__ import annotations

import scripts.own_streams_841_20261201 as S  # noqa: I001  (sets --lucid-cons before M is imported)
from scripts.own_streams_841_20261201 import M, P, D, bars_for, MODELS2, R, port


def main() -> int:
    book = P.book({"NQ": D.load("1m"), "ES": bars_for("ES")})
    s2f, s2f_risk = MODELS2["dt_s2f50"][1][0][1:]
    s2f = R(s2f, payout_goal=(3500.0, 3000.0), payout_buffer=0.0)
    ttp, ttp_risk = S.rows("ttp_instant50")[0][1:]
    print("#841 information only: price grid, 5 accounts, real-time model (2021-26 $/yr | holdout $/yr | cash)\n")
    for label, base, risk, dll in (("DayTraders S2F 50K", s2f, s2f_risk, 1250.0), ("TTP Instant 50K", ttp, ttp_risk, None)):
        for p_ in (149.0, 199.0, 249.0, 299.0, 342.0):
            rr = R(base, one_time_price=p_, reset=p_)
            j = M.pstats(port(book, rr, risk, dll, "JUDGED"), "JUDGED")
            h = M.pstats(port(book, rr, risk, dll, "HOLDOUT"), "HOLDOUT")
            print(f"  {label:<20} ${p_:>4.0f}: ${j[1]:>7,.0f}/yr | ${h[1]:>7,.0f}/yr | cash ${j[2]:>6,.0f}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
