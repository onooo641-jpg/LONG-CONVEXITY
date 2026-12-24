"""WSFunded with the bot's 60-second hold in the prices, at several position caps (docs/PREREG_CFDSWAP_20261224.md, Addendum).

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdcap3_20261224
"""
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfdcap2_20261224 as O
import scripts.cfdcap_20261224 as K
import scripts.cfdimprove_20261217 as CI
import scripts.cfdscale_20261217 as SC
import scripts.cfdswap_20261224 as S

C, G = A.C, A.G
N1, N2 = "WSFunded Ultra 100K", "WSFunded Stellar"


def held(real, mfe):
    """The same days with no stop or target acted on in the first 60 seconds."""
    old = CI.days
    CI.days = lambda c, choice, h1, sar, dirs=None: old(c, choice, True, sar, dirs)
    h = C.FP.load()[0]
    CI.days = old
    assert len(h) == len(real) and (h.ent.to_numpy() == real.ent.to_numpy()).all()
    x = h.ex.dt.tz_localize("UTC").dt.tz_convert("America/New_York")
    m = x.dt.hour * 60 + x.dt.minute
    nd = SC.NEWS_DAYS if SC.NEWS else set()
    nz = (m.between(595, 605) & (h.pts > 0) & np.array([SC.NEWS and (nd is None or d in nd) for d in h.day])).to_numpy()
    same = np.isclose(h.pts, real.pts) & np.isclose(h.mae, real.mae)
    return h.assign(mfe=np.maximum(np.where(same, mfe, h.mfe) - 1.0, h.pts)), nz, same


def main():
    C.setup()
    mfe = np.load("data/cache/cfdbig_mfe.npy")
    plain = G["real"]
    h, nz, same = held(plain, mfe)
    print(f"days changed by the hold: {(~same).sum()} of {len(same)}; loss beyond 1.5x the stop: {(h.pts < -1.5 * h.S).sum()} (without the hold {(plain.pts < -1.5 * plain.S).sum()}); average result in stops {(h.pts / h.S).mean():.4f} against {(plain.pts / plain.S).mean():.4f}")
    G["real"], G["nz"] = h, nz
    A.NZ = nz
    A.Q.reset_engine()
    A.BK, S.CD = {k: v for k, v in A.book(8).items() if v}, S.cands()
    js = [(n, q, v, .02, .0125, x) for n, vs in ((N1, (8, 12, 16)), (N2, (4, 8))) for v in vs for q in ("16-23", "24-26") for x in (0., 1., 2., 3.)]
    with mp.get_context("fork").Pool(4) as p:
        e = {j[:6]: C.stat(v) for j, v in p.imap_unordered(K.job, [(*j, 200) for j in js])}
        o = {j: r for j, *r in p.imap_unordered(O.own, [j for j in js if j[5] == 1.])}
    s = lambda n, q, v, x: e[(n, q, v, .02, .0125, x)]
    print("with the hold: account, cap | 2024-26 +0 / +1 / +2 / +3 | losing | cash typical/bad (+1) | 2016-23 +0 / +1 / +2 / +3 | against Ultra 8x (+1 new, +2 new, +1 old, +3 new; cash) | second replay +1 new / old")
    for n, v in ((N1, 8), (N1, 12), (N1, 16), (N2, 4), (N2, 8)):
        a, b = [s(n, "24-26", v, x) for x in (0., 1., 2., 3.)], [s(n, "16-23", v, x) for x in (0., 1., 2., 3.)]
        z = [a[1][0] / s(N1, "24-26", 8, 1.)[0], a[2][0] / s(N1, "24-26", 8, 2.)[0], b[1][0] / s(N1, "16-23", 8, 1.)[0], a[3][0] / s(N1, "24-26", 8, 3.)[0], a[1][3] / s(N1, "24-26", 8, 1.)[3]]
        d = [o[(n, q, v, .02, .0125, 1.)][0] / s(n, q, v, 1.)[0] - 1 for q in ("24-26", "16-23")]
        print(f"  {n:20s} {v:>2}x | " + " / ".join(f"{t[0]:,.0f}" for t in a) + f" | {a[1][2]:.1%} | {a[1][3]:,.0f}/{a[1][4]:,.0f} | " + " / ".join(f"{t[0]:,.0f}" for t in b)
              + " | " + " ".join(f"{t:.2f}x" for t in z[:4]) + f" cash {z[4]:.2f}x {'BETTER' if min(z[:3]) >= 1.1 and z[3] >= 1 and z[4] <= 1.5 else '-'} | {d[0]:+.1%} / {d[1]:+.1%}")


if __name__ == "__main__":
    main()
