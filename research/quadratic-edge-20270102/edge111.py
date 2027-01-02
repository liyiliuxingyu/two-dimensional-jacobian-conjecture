"""Leading polynomials of degrees 8 and 5. Four integer identities over Z.
Run --multiply for an independent check of the supplied table without elimination.
"""
from pathlib import Path
from hashlib import sha256
from math import prod,factorial
import sys
from functools import lru_cache
from fractions import Fraction as Q
from math import gcd,lcm
from collections import defaultdict

@lru_cache(None)
def vs(w,n=1):
    if w<0:return ()
    if n==5:return ((w//5,),) if w%5==0 else ()
    return tuple((i,)+z for i in range(w//n+1) for z in vs(w-n*i,n+1))
def add(u,v):
    return tuple(x+y for x,y in zip(u,v))
def mul(E,F):
    d=defaultdict(int)
    for u,i in E.items():
        for v,j in F.items():
            d[add(u,v)]+=i*j
    return {u:i for u,i in d.items() if i}
def acc(P,Q,m=1):
    for u,i in Q.items():
        P[u]=P.get(u,0)+i*m
        if not P[u]:del P[u]
def primitive(D):
    t=gcd(*D.values())
    return {u:i//t for u,i in D.items() if i}
unit=(0,)*5
basis={i:{tuple(int(j==i) for j in range(1,6)):1} for i in range(1,6)}
basis[0]={unit:1}
def power(a,n):
    U=[basis[0].copy()]
    for w in range(1,n+1):
        v={}
        for j in range(1,min(w,5)+1):
            acc(v,mul(U[w-j],basis[j]),((a+1)*j-w)/w)
        U.append(v)
    l=lcm(*(i.denominator for u in U for i in u.values()))
    return [{u:int(i*l) for u,i in M.items()} for M in U]

target={
    1:{(5,0,0,0,0):-177957,(3,1,0,0,0):478872,(0,0,0,0,1):-60236288},
    2:{(5,0,0,0,0):-20007,(2,0,1,0,0):319248,(0,0,0,0,1):-28274176},
    3:{(5,0,0,0,0):-7371,(1,0,0,1,0):1702656,(0,0,0,0,1):-30908416},
    4:{(10,0,0,0,0):597051,(5,0,0,0,1):-808258176,(0,0,0,0,2):4628074479616}}
H=power(Q(3,2),12)
inputs={j:primitive(H[j]) for j in range(9,13)}
ep=(0,0,0,0,3)
def weight(v):return sum(i*j for i,j in enumerate(v,1))
def rels(n):
    W=25 if n==4 else 20
    cols={v:i for i,v in enumerate(vs(W))}
    for j,P in inputs.items():
        for u in vs(W-j):
            yield {cols[add(u,v)]:c for v,c in P.items()},(j,u)
    yield {cols[add(ep,v)]:c for v,c in target[n].items()},(0,ep)
def eliminate(w,rev=False):
    rows=list(rels(w))
    pivots={}
    ops={}
    def reduce(row,idx):
        # combine primitive integral rows, recording each step for the reverse solve
        rec=[]
        while row:
            u=max(row) if rev else min(row)
            if u not in pivots:break
            j=pivots[u]
            pj=ops[j][0]
            a,b=pj[u],row[u]
            c=gcd(a,b)
            a,b=a//c,b//c
            if a!=1:row={u:i*a for u,i in row.items()}
            acc(row,pj,-b)
            t=gcd(*row.values()) or 1
            if t>1:row={u:i//t for u,i in row.items()}
            rec.append((j,a,b,t))
        if row:
            u=max(row) if rev else min(row)
            pivots[u]=idx
            ops[idx]=(row,rec)
        return row,rec
    for i,(r,key) in enumerate(rows[:-1]):
        reduce(r.copy(),i)
    print('rank',len(pivots),'pivot length',max(len(p) for p,r in ops.values()),'bits',max(max(abs(i).bit_length() for i in p.values()) for p,r in ops.values()))
    idx=len(rows)-1
    r,steps=reduce(rows[-1][0].copy(),idx)
    print('remainder length',len(r),'steps',len(steps))
    if r:return None
    ops[idx]=(r,steps)
    sol={idx:Q(1)}
    for i in sorted(ops,reverse=True):
        if not sol.get(i):continue
        p,rec=ops[i]
        v=sol[i]
        for j,a,b,t in reversed(rec):
            sol[j]=sol.get(j,0)-v*b/t
            v=v*a/t
        sol[i]=v
    common=lcm(*(c.denominator for c in sol.values()))
    ans=primitive({i:int(c*common) for i,c in sol.items() if c})
    check={}
    for i,c in ans.items():acc(check,rows[i][0],c)
    assert not check and ans[idx]
    print('size',len(ans),'max bits',max(abs(i).bit_length() for i in ans.values()),'last',ans[idx])
    return [(rows[i][1],c) for i,c in sorted(ans.items())]

def by_binomial(a,n):
    def entry(row):
        return Q(prod(a-j for j in range(sum(row))))/prod(factorial(i) for i in row)
    return [{r:Q(entry(r)) for r in vs(w)} for w in range(n+1)]


def as_table():
    out=["case\tinput\ta\tb\tc\td\te\tcoefficient"]
    for n in target:
        print("case",n,"rows",len(list(rels(n)))-1,"cols",len(vs(25 if n==4 else 20)))
        tab=eliminate(n)
        assert tab and tab[-1][0]==(0,ep)
        for (j,v),a in tab:
            out.append("\t".join(map(str,[n,j,*v,a])))
    return "\n".join(out)+"\n"
def check(data):
    assert data.splitlines()[0]=="case\tinput\ta\tb\tc\td\te\tcoefficient"
    total={i:defaultdict(int) for i in target}
    last={}
    count={n:0 for n in target}
    for line in data.splitlines()[1:]:
        n,j,*u,a=map(int,line.split("\t"))
        assert n in target and len(u)==5 and min(u)>=0 and a
        if not j:
            assert n not in last and tuple(u)==ep
            P=target[n]
            last[n]=a
        else:P=inputs[j]
        count[n]+=1
        for v,b in P.items():
            m=tuple(x+y for x,y in zip(u,v))
            assert weight(m)==(25 if n==4 else 20)
            total[n][m]+=a*b
    assert set(last)==set(target)
    for n in target:
        assert set(total[n].values())=={0}
        print("product",n,"terms",count[n],"columns",len(total[n]),"target coefficient",last[n])
    print("normalized SHA256",sha256(data.encode("ascii")).hexdigest())
def verify_inputs():
    ref=by_binomial(Q(3,2),12)
    assert all({v:Q(j,H[0][unit]) for v,j in row.items()}==ref[w] for w,row in enumerate(H))
    print("two expansions agree; supports",[(j,len(P)) for j,P in inputs.items()])
    a=4628074479616
    b=-808258176
    c=597051
    assert b*b-4*a*c<0
    print("quadratic discriminant",b*b-4*a*c)
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    verify_inputs()
    path=Path(__file__).resolve().with_name("edgecert.tsv")
    text=path.read_text(encoding="ascii")
    check(text)
    if "--multiply" not in sys.argv:assert as_table()==text
    print("PASS - polynomial consequences only; e nonzero is needed for cancellation")
