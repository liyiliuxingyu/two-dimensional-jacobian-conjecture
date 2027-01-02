"""Verify the seven equations and the weight 49 identity of G7388--7407.

Run from this directory with Python and SymPy. By default the program
checks the TSV relation, reconstructs it by rational elimination and
checks the A=0 cases. Option --multiply skips the row reduction and
the optional independent calculation on the A=1 chart.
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
def vs(w,n=2):
    if w<0:return ()
    if n==6:return ((w//6,),) if w%6==0 else ()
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
basis={i:{tuple(int(j==i) for j in range(2,7)):1} for i in range(2,7)}
basis[0]={unit:1}
def power(a,n):
    U=[basis[0].copy()]
    for w in range(1,n+1):
        v={}
        for j in range(2,min(w,6)+1):
            acc(v,mul(U[w-j],basis[j]),((a+1)*j-w)/w)
        U.append(v)
    l=lcm(*(i.denominator for u in U for i in u.values()))
    return [{u:int(i*l) for u,i in M.items()} for M in U]
def rem(A):
    # indexed by increasing x-degree
    for j in range(len(A)-1,5,-1):
        t=A.pop()
        for k in range(2,7):acc(A[j-k],mul(t,basis[k]),-1)
    return A
def ring(A,B):
    C=[{} for _ in range(len(A)+len(B)-1)]
    for i,F in enumerate(A):
        for j,G in enumerate(B):
            acc(C[i+j],mul(F,G))
    return rem(C)
gap=power(Q(5,3),15)
P=rem(power(Q(7,3),14)[::-1])
der=[{m:v*(6-j) for m,v in basis.get(j,{}).items()} for j in range(5,-1,-1)]
V=ring(der,ring(P,ring(P,P)))
eqs=[(j,primitive(gap[j])) for j in range(11,15)]+[(47-j,primitive(V[j])) for j in [5,4,3]]
z=primitive(gap[15])
def weight(u):
    return sum(i*j for i,j in zip(range(2,7),u))
for w,t in eqs+[(15,z)]:
    assert all(weight(u)==w for u in t)

def rels(w):
    cols={u:i for i,u in enumerate(vs(w))}
    assert w%2==1
    m=(w-15)//2
    for j,P in eqs:
        for u in vs(w-j):
            yield {cols[add(u,v)]:a for v,a in P.items()},(j,u)
    yield {cols[add((m,0,0,0,0),u)]:a for u,a in z.items()},(15,(m,0,0,0,0))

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
    return "weight\tA\tb\tc\td\te\tcoefficient\n"+"".join("\t".join(map(str,(w,*u,a)))+"\n" for (w,u),a in tab)

def by_binomial(a,n):
    def entry(row):
        return Q(prod(a-j for j in range(sum(row))))/prod(factorial(i) for i in row)
    return [{r:Q(entry(r)) for r in vs(w)} for w in range(n+1)]

def check_expansions():
    for a,n in ((Q(5,3),15),(Q(7,3),14)):
        t=power(a,n)
        ref=by_binomial(a,n)
        scale=t[0][unit]
        assert all({v:Q(j,scale) for v,j in row.items()}==ref[w]
                   for w,row in enumerate(t))
    print("two formulas for the expansions through weights 15 and 14 agree")
    print("weights and support sizes",[(i,len(g)) for i,g in eqs+[(15,z)]])

def multiply():
    path=Path(__file__).resolve().with_name("certificate49.tsv")
    data=path.read_text(encoding="ascii")
    line=data.splitlines()
    assert line[0]=="weight\tA\tb\tc\td\te\tcoefficient"
    # Interpret the certificate without constructing the elimination matrix.
    polys=dict(eqs+[(15,z)])
    total=defaultdict(int)
    mult=[]
    for s in line[1:]:
        w,*v,a=map(int,s.split("\t"))
        assert len(v)==5 and w in polys and w+weight(v)==49 and min(v)>=0 and a
        mult.append(((w,tuple(v)),a))
        for m,t in polys[w].items():
            total[tuple(x+y for x,y in zip(m,v))]+=a*t
    assert len(mult)==662
    assert [u for (w,u),a in mult if w==15]==[(17,0,0,0,0)]
    assert set(total.values())=={0}
    print("TSV multipliers",len(mult),"monomials checked",len(total),"out of",len(vs(49)))
    print("normalized SHA256",sha256(data.encode("ascii")).hexdigest())
    print("multipliers by input",[(i,sum(w==i for (w,u),a in mult)) for i in polys])
    return data

A,b,c,d,e,t=sy.symbols("A b c d e t")
variables=[A,b,c,d,e]
def sym(D):
    return sum(a*prod(y**j for y,j in zip(variables,u)) for u,a in D.items())

def remaining():
    F=[sym(g).subs(A,0) for w,g in eqs[:4]]
    expected=[-27*b**2*d-27*b*c**2+162*d*e,
        27*b**4-243*b**2*e-486*b*c*d-81*c**3+729*e**2,
        36*b**3*c-162*b*c*e-81*b*d**2-81*c**2*d,
        324*b**3*d+486*b**2*c**2-1458*b*d*e-729*c**2*e-729*c*d**2]
    assert all(f==g or f==-g for f,g in zip(F,expected))
    F=expected
    # b=1 and c nonzero. F11=0 gives t*d=c^2.
    sub={b:1,d:c**2/t,e:(t+1)/6}
    Y=c**3
    J=-12*Y*t-72*Y+3*t**3+t
    K=9*Y*t+9*Y+3*t**3-t**2
    L=18*Y+3*t**3-3*t**2-2*t
    for f,g in zip(F,[0,27*J/(4*t),-9*c*K/t**2,-81*c**2*L/(2*t**2)]):
        assert sy.cancel(f.subs(sub)-g)==0
    U=6*t**3+39*t**2-40*t-21
    W=3*t**3-6*t**2-3*t-2
    assert sy.expand(3*J+(2*t+12)*L-t*U)==0
    assert sy.expand(2*K-(t+1)*L+t*W)==0
    assert sy.expand((-21*t**2+57*t-6)*U+(42*t**2+243*t-481)*W)==1088
    print("A=0, b=1, c nonzero: Bezout constant 1088, resultant",sy.resultant(U,W,t))
    assert sy.expand(F[1].subs({b:1,c:0,d:0})-27*(27*e**2-9*e+1))==0
    print("remaining shapes x^6+d*x and x^6+x^3+e with 27*e^2-9*e+1=0")

def chart():
    # Independent ideal-membership computation on the normalized A=1 chart.
    E=[sym(g).subs(A,1) for w,g in eqs]
    Z=sym(z).subs(A,1)
    def gb(fs):
        return sy.groebner(fs,b,c,d,e,order="grevlex",domain=sy.QQ)
    M=gb(E[:4])
    rems=[M.reduce(r)[1] for r in [Z]+E[4:]]
    J=gb([p.as_expr() for p in M.polys]+rems[1:])
    assert J.reduce(rems[0])[1]==0
    print("A=1, rational basis sizes",len(M),len(J),"remainder of weight 15 = 0")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check_expansions()
    cert=multiply()
    remaining()
    if "--multiply" not in sys.argv:
        print("rows, columns",len(list(rels(49)))-1,len(vs(49)))
        assert as_text(eliminate(49))==cert
        chart()
    print("PASS - necessary sextic equations and exact integer identity")
