"""CFDMIX4 (context, not a pass test): per-firm accounts and bigger mixes on confirmed rules, by max allocation."""
import scripts.cfdbest_20261217 as B, scripts.cfdverify_replay_20261217 as R
B.setup_rules()
p=R.PROGRAMS["FundingPips 1-Step Flex"]; R.PROGRAMS["FundingPips 1-Step Flex"]=(p[0],5,p[2],p[3])
ch={}
for line in open("docs/jx_runs/cfdbest_steady_choice.txt"):
    n,fam,T,f,k=line.strip().split("|"); ch[n]=((fam,int(T)),float(f),int(k))
c=B.mcache(B.bars("NQ","2015-01-01","2026-10-29"))
P=["FundingPips 1-Step Flex","Funded Squad 1-Step Lite","Goat Premium 2-Step","Finotive 2-Phase Pro"]
trs=B.mixed(c,{n:ch[n] for n in P})
res={n:{w:R.run_program(trs[n],R.PROGRAMS[n][0],lo,hi) for w,(lo,hi) in R.WIN.items()} for n in P}
R.WINS_NOW=dict(R.WIN)
for n in P: print(f"{n:26s}"+" / ".join(f"{res[n][w][0]:>8,.0f}" for w in R.WIN)+f"  cash24-26 {res[n]['24-26'][1]:,.0f} fee {R.PROGRAMS[n][0]['fee']:.0f}")
for mix in [(3,2,1,0),(4,2,1,0),(4,2,0,1),(4,3,0,0),(4,2,1,1),(4,3,1,1),(4,8,1,1)]:
    R.BOOKS["x"]={n:m for n,m in zip(P,mix) if m}
    L={w:R.book_line(res,"x",w) for w in R.WIN}
    print(mix,"  "+" / ".join(f"{L[w][0]:>9,.0f}" for w in R.WIN)+"  cash "+" / ".join(f"{L[w][1]:,.0f}" for w in R.WIN))
