"""Second replay of WSFunded Ultra / Stellar at the bigger position cap, written from the firm's pages without the shared engine
(docs/PREREG_CFDSWAP_20261224.md Part 2). Information per account life: challenges per pass, biggest position in lots.

CFDAUDIT4=AC CFDUS100=1 CFDLEVER_QUOTE=prev CFDLEVER_OUT=data/public/cfdlever_us100_eaquote_path.csv uv run python -u -m scripts.cfdcap2_20261224
"""
import multiprocessing as mp

import numpy as np

import scripts.allfirms_20261223 as A
import scripts.cfdcap_20261224 as K
import scripts.cfdswap_20261224 as S

C, G, S0, DAY = A.C, A.G, 1e5, np.timedelta64(1, "D")
RULE = {"WSFunded Ultra 100K": dict(fee=529., tg=(.10, .05), daily=.05, dd=.10, first=15, every=10, fdays=4),
        "WSFunded Stellar": dict(fee=659., tg=(.08, .05), daily=.04, dd=.12, first=30, every=15, fdays=0)}


def own(j):
    n, q, lev, er, rf, x = j
    F, d = RULE[n], G["real"]
    a = {k: d[k].to_numpy() for k in ("S", "px", "pts", "mae", "mfe")}
    ent, ys, cs, tries = d.ent.to_numpy(), [], [], []
    for i, sh in G["paths"][q]:
        flow, ph, bal, nd, due, bought = [-F["fee"]], 0, 0.0, 0, None, 1
        def review(now):
            nonlocal bal, nd, due
            while due is not None and due <= now:
                if bal > 0 and nd >= F["fdays"]:
                    flow.append(.8 * bal)
                    bal, nd = 0.0, 0
                due = due + F["every"] * DAY
        for t, sft in zip(i, sh):
            now = ent[t] + int(sft) * DAY
            if ph == 2:
                if due is None:
                    due = now + F["first"] * DAY
                review(now)
            if ph < 2 and bal >= (F["tg"][ph] + .0005) * S0 - 1e-6:   # target reached, bot stopped: one tiny trade a day until 4 days are done
                nd += 1
                if nd >= 4:
                    ph, bal, nd = ph + 1, 0.0, 0
                    if ph == 2:
                        tries.append(bought)
                        bought = 0
                continue
            u = min((rf if ph == 2 else er) * S0 / a["S"][t], lev * S0 / a["px"][t])
            c = u * (7.5e-5 * a["px"][t] + x)
            if u * a["mae"][t] >= F["daily"] * S0 or bal - u * a["mae"][t] <= -F["dd"] * S0:
                flow.append(-F["fee"])
                ph, bal, nd, due, bought = 0, 0.0, 0, None, bought + 1
                continue
            pnl = u * a["pts"][t] - c
            if G["nz"][t] and pnl > 0:
                pnl = 0.0
            nd += 1
            if ph < 2:
                need = (F["tg"][ph] + .0005) * S0 - bal
                bal += need if u * a["mfe"][t] >= need + c else pnl
                if bal >= F["tg"][ph] * S0 and nd >= 4:
                    ph, bal, nd = ph + 1, 0.0, 0
                    if ph == 2:
                        tries.append(bought)
                        bought = 0
            else:
                bal += pnl
        review(np.datetime64(C.HI))
        s = np.concatenate([[0.0], np.cumsum(flow)])
        y = s[-1] / ((np.datetime64(C.HI) - np.datetime64(C.LO)) / DAY / 365.25)
        ys.append(y * .985 if y > 0 else y)
        cs.append(max(0.0, float((np.maximum.accumulate(np.maximum(s, 0)) - s).max())))
    return j, np.mean(ys), np.median(cs), np.mean(tries)


def main():
    C.setup()
    A.NZ = G["nz"]
    A.Q.reset_engine()
    G["real"] = G["real"].assign(mfe=np.maximum(np.load("data/cache/cfdbig_mfe.npy") - 1.0, G["real"].pts))
    A.BK, S.CD = {k: v for k, v in A.book(8).items() if v}, S.cands()
    js = [(n, q, v, .02, .0125, x) for n, vs in (("WSFunded Ultra 100K", (8, 12, 16)), ("WSFunded Stellar", (8,))) for v in vs for q in ("16-23", "24-26") for x in (0., 1., 2.)]
    with mp.get_context("fork").Pool(4) as p:
        o = {j: r for j, *r in p.imap_unordered(own, js)}
        e = {j[:6]: C.stat(v) for j, v in p.imap_unordered(K.job, [(*j, 200) for j in js])}
    print("account, cap, years, extra points | second replay $/yr | shared engine | difference | cash typical own / engine | challenges bought per funded account")
    for j in js:
        print(f"  {j[0]:20s} {j[2]:>2}x {j[1]} +{j[5]:.0f} | {o[j][0]:,.0f} | {e[j][0]:,.0f} | {o[j][0] / e[j][0] - 1:+.1%} | {o[j][1]:,.0f} / {e[j][3]:,.0f} | {o[j][2]:.1f}")
    d = G["real"][G["real"].day.astype(str) >= "2024"]
    for v in (8, 12, 16):
        u = np.minimum(.02 * S0 / d.S, v * S0 / d.px)
        print(f"  cap {v}x: challenge position in contracts of $1 a point, typical {u.median():.0f}, biggest {u.max():.0f}; at index 30,000 at most {v * S0 / 30000:.0f} (firm limit 70 lots)")


if __name__ == "__main__":
    main()
