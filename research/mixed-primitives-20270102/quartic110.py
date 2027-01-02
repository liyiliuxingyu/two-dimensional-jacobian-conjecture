"""Mixed quartic: verify the integer table directly and regenerate it over Q.
Use --multiply to verify without elimination or Groebner bases.
"""
from pathlib import Path
from hashlib import sha256
from math import prod,factorial
import sys
import sympy as sy
from functools import lru_cache
from fractions import Fraction as Q
from math import gcd,lcm
from collections import defaultdict

@lru_cache(None)
def vs(w,n=1):
    if w<0:return ()
    if n==4:return ((w//4,),) if w%4==0 else ()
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
unit=(0,)*4
basis={i:{tuple(int(j==i) for j in range(1,5)):1} for i in range(1,5)}
basis[0]={unit:1}
def power(a,n):
    U=[basis[0].copy()]
    for w in range(1,n+1):
        v={}
        for j in range(1,min(w,4)+1):
            acc(v,mul(U[w-j],basis[j]),((a+1)*j-w)/w)
        U.append(v)
    l=lcm(*(i.denominator for u in U for i in u.values()))
    return [{u:int(i*l) for u,i in M.items()} for M in U]
def rem(A):
    # indexed by increasing x-degree
    for j in range(len(A)-1,3,-1):
        t=A.pop()
        for k in range(1,5):acc(A[j-k],mul(t,basis[k]),-1)
    return A
def ring(A,B):
    C=[{} for _ in range(len(A)+len(B)-1)]
    for i,F in enumerate(A):
        for j,G in enumerate(B):
            acc(C[i+j],mul(F,G))
    return rem(C)
gap=power(Q(5,3),10)
P=rem(power(Q(7,3),9)[::-1])
der=[{m:v*(4-j) for m,v in basis.get(j,{}).items()} for j in range(3,-1,-1)]
V=ring(der,ring(P,ring(P,P)))
eqs=[(j,primitive(gap[j])) for j in range(7,10)]+[(30-j,primitive(V[j])) for j in [3,2,1]]
z=primitive(gap[10])
def weight(u):
    return sum(i*j for i,j in zip(range(1,5),u))
for w,t in eqs+[(10,z)]:
    assert all(weight(u)==w for u in t)

def rels(w):
    cols={u:i for i,u in enumerate(vs(w))}
    assert w in (32,34)
    t=10 if w==34 else 0
    m=(w-t)//4
    target=z if t else basis[0]
    for j,P in eqs:
        for u in vs(w-j):
            yield {cols[add(u,v)]:a for v,a in P.items()},(j,u)
    yield {cols[add((0,0,0,m),u)]:a for u,a in target.items()},(t,(0,0,0,m))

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

def as_text(tab):
    return "weight\ta\tb\tc\td\tcoefficient\n"+"".join("\t".join(map(str,(w,*u,a)))+"\n" for (w,u),a in tab)
def by_binomial(a,n):
    def entry(row):
        return Q(prod(a-j for j in range(sum(row))))/prod(factorial(i) for i in row)
    return [{r:Q(entry(r)) for r in vs(w)} for w in range(n+1)]

def check_expansions():
    for a,n in ((Q(5,3),10),(Q(7,3),9)):
        t=power(a,n)
        ref=by_binomial(a,n)
        scale=t[0][unit]
        assert all({v:Q(j,scale) for v,j in row.items()}==ref[w]
                   for w,row in enumerate(t))
    print("two formulas for the expansions through weights 10 and 9 agree")
    print("weights and support sizes",[(i,len(g)) for i,g in eqs+[(10,z)]])

def multiply(wt):
    path=Path(__file__).resolve().with_name(f"certificate{wt}.tsv")
    data=path.read_text(encoding="ascii")
    line=data.splitlines()
    assert line[0]=="weight\ta\tb\tc\td\tcoefficient"
    # Interpret the certificate without constructing the elimination matrix.
    target=10 if wt==34 else 0
    polys=dict(eqs+[(target,z if target else basis[0])])
    total=defaultdict(int)
    mult=[]
    for s in line[1:]:
        w,*v,a=map(int,s.split("\t"))
        assert len(v)==4 and w in polys and w+weight(v)==wt and min(v)>=0 and a
        mult.append(((w,tuple(v)),a))
        for m,t in polys[w].items():
            total[tuple(x+y for x,y in zip(m,v))]+=a*t
    assert len(mult)=={32:337,34:390}[wt]
    assert [u for (w,u),a in mult if w==target]==[(0,0,0,(wt-target)//4)]
    assert set(total.values())=={0}
    print("TSV multipliers",len(mult),"monomials checked",len(total),"out of",len(vs(wt)))
    print("normalized SHA256",sha256(data.encode("ascii")).hexdigest())
    print("multipliers by input",[(i,sum(w==i for (w,u),a in mult)) for i in polys])
    return data

a,b,c,d=sy.symbols("a b c d")
variables=[a,b,c,d]
def sym(D):
    return sum(a*prod(y**j for y,j in zip(variables,u)) for u,a in D.items())


def chart():
    E=[sym(g).subs(d,1) for w,g in eqs]
    Z=sym(z).subs(d,1)
    def gb(fs):
        return sy.groebner(fs,a,b,c,order="grevlex",domain=sy.QQ)
    M=gb(E[:3])
    rems=[M.reduce(r)[1] for r in [Z]+E[3:5]]
    J=gb([p.as_expr() for p in M.polys]+rems[1:])
    assert list(J)==[1]
    print("d=1 bases",len(M),len(J),"remainder of weight ten",J.reduce(rems[0])[1])

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check_expansions()
    for wt in [32,34]:
        print("weight",wt)
        cert=multiply(wt)
        if "--multiply" not in sys.argv:
            print("rows, columns",len(list(rels(wt)))-1,len(vs(wt)))
            assert as_text(eliminate(wt))==cert
    if "--multiply" not in sys.argv:
        chart()
    print("PASS - no high quartic with this low root under the stated equations")
