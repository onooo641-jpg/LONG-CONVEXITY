import numpy as np, scripts.cfdspeed_20261224 as X
cells=(("16-23",(1,2)),("24-26",(1,2)),("16-23",(5,6)),("24-26",(5,6)))
def avg(tag,i,zi=None):
    r=[]
    for q,ss in cells:
        a=np.concatenate([np.load(X.FILE.format(tag,q,s)) for s in ss],1)[i]
        r.append(X.row(a if zi is None else a[:,zi]))
    return X.show(np.mean(np.array(r,float),0))
E=lambda k,v:next(i for i,j in enumerate(X.JE) if j==(k,v))
for m in ((.02,.03),(.04,.04)):
    i=E("wsf",(.02,.0125,*m,None))
    for zi,z in ((1,5),(2,2.5)): print("WSFunded",z,"K first/later payout from",m,avg("e",i,zi))
print("Finotive 1P 2.5K",avg("e",E("fin1",(.02,.01,.01,.01,None)),2))
print("FundingPips 5K  ",avg("e",E("fp1",(.015,.009,.01,.03,.05)),1))
print("Blueberry Flex 5K",avg("e",E("flex",(.0075,.0075,.01,.03,None)),1))
print("Bright 2-Step 5K",avg("e",E("bright2",(.015,.0125,.01,.03,None)),1))
print("FXIFY 10K",avg("t",X.J5.index(("fxify",None))))
print("FTMO 10K",avg("t",X.J5.index(("ftmo",(.01,.03,.01,.03)))))
