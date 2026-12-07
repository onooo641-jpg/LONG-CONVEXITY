"""#820 audit: profit per won order at 3 bps with and without OpenOcean quotes, and OpenOcean vs the best other source.

    python3 tools/uniswapx_source_audit.py data/uniswapx_shadow2
"""
import sys, json, statistics as S
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
import tools.uniswapx_shadow as U
d=sys.argv[1]; U.B.set_dir(d)
byh={}
for e in (json.loads(x) for x in open(U.B.LOG)):
    h=e.get("hash")
    if not h: continue
    r=byh.setdefault(h,{})
    if e["event"]=="new": r["legs"],r["exclusive"]=e.get("legs"),e.get("exclusive")
    elif e["event"] in("q0","qpost"): r[e["event"]+"_raw"]=e.get("src")
    elif e["event"]=="final": r["status"],r["settled"]=e.get("status"),e.get("settledAmounts")
for excl in (None, "openocean"):
    p=[]
    for h,r in byh.items():
        if r.get("status")!="filled" or not r.get("legs") or not r.get("settled") or not r.get("exclusive") or r["exclusive"]==U.ZERO: continue
        k=(r.get("q0_raw") or {}).get("kyber") or {}
        upu=(k.get("out_usd")/k["out"]) if k.get("out_usd") and k.get("out") else None
        so=float(sum(int(s["amountOut"]) for s in r["settled"]))
        f=lambda s:{a:b for a,b in (s or {}).items() if a!=excl}
        q0=U.best_net(f(r.get("q0_raw")),upu,True); qp=U.best_net(f(r.get("qpost_raw")),upu,False)
        if not q0 or not qp: continue
        q=q0[0]*(1-3e-4)
        if q>=so: p.append((qp[0]-q)/so*1e4)
    p.sort()
    print(d, "without", excl, f"n={len(p)} mean {S.mean(p):+.2f} median {S.median(p):+.2f} pos {sum(x>0 for x in p)/len(p):.1%} max {p[-1]:+.1f}")
# where openocean is best at qpost: gap vs 2nd best
gaps=[]
for h,r in byh.items():
    s=r.get("qpost_raw") or {}
    oo=(s.get("openocean") or {}).get("out"); oth=[v.get("out") for k,v in s.items() if k!="openocean" and v.get("out")]
    if oo and oth: gaps.append((oo/max(oth)-1)*1e4)
gaps.sort(); print("openocean vs best other at qpost (bps): median %+.1f, p90 %+.1f, max %+.1f, n=%d"%(S.median(gaps),gaps[int(.9*len(gaps))],gaps[-1],len(gaps)))
