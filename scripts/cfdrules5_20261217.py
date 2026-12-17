"""CFDRULES5: steady CFD book re-priced on confirmed rules (FundingPips Master ~1:5, TFW out)."""
import scripts.cfdbest_20261217 as B, scripts.cfdverify_replay_20261217 as R
B.setup_rules()
choice={}
for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
    n,fam,T,f,k=line.strip().split("|"); choice[n]=((fam,int(T)),float(f),int(k))
c=B.mcache(B.bars("NQ","2015-01-01","2026-10-29"))
for lev in (20,5):
    p=R.PROGRAMS["FundingPips 1-Step Flex"]; R.PROGRAMS["FundingPips 1-Step Flex"]=(p[0],lev,p[2],p[3])
    bk,res=B.book(B.mixed(c,choice),dict(R.WIN))
    R.PROGRAMS["FundingPips 1-Step Flex"]=p
    print("FP lev",lev)
    for n in R.BOOKS["$15K book"]: print(f"  {n:28s}"+" / ".join(f"{res[n][w][0]:>9,.0f}" for w in R.WIN)+f"  cash {res[n]['24-26'][1]:,.0f}")
    print("  book"+" / ".join(f"{bk[w][0]:>9,.0f}" for w in R.WIN)+f" cash {bk['24-26'][1]:,.0f}")
R.BOOKS["$15K book"].pop("TFW Rapid PRO")
for lev in (20,5):
    p=R.PROGRAMS["FundingPips 1-Step Flex"]; R.PROGRAMS["FundingPips 1-Step Flex"]=(p[0],lev,p[2],p[3])
    bk,res=B.book(B.mixed(c,choice),dict(R.WIN))
    R.PROGRAMS["FundingPips 1-Step Flex"]=p
    print("NO TFW, FP lev",lev," book "+" / ".join(f"{bk[w][0]:>9,.0f}" for w in R.WIN)+f" cash {bk['24-26'][1]:,.0f}")
