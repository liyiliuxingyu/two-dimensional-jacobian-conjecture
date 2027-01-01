"""G7048--7067. Exhaustive samples, with no assertions of global realization."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

def verify(s):
    n=len(s)
    assert all(s[i][j]<=max(s[i][k],s[k][j])
               for i,j,k in product(range(n),repeat=3))
    rows=list(map(sum,s))
    a=min(rows)
    high=max(rows)>a
    for d in range(1,n):
        best=max(min(n*sum(s[i][j] for j in I if i!=j)-d*a for i in I)
                 for I in combinations(range(n),d+1))
        assert best>=int(high), (s,d,best)
    return n-1,high*(n-1)

def tree(values):
    leaves=values[:1]
    t=[[values[0]]]
    for w in values[1:]:
        h=max(w,max(leaves))
        t=[row+[h] for row in t]+[[h]*len(t)+[w]]
        leaves+= (w,)
    return t
alltests=strict=0
for n in range(2,7):
    for w in product((-3,-1,0,2),repeat=n):
        a,b=verify(tree(w))
        alltests+=a
        strict+=b
# An uneven nested pair of subtrees with equal cross distances.
for w in product((-3,-1,1),repeat=6):
    A,B=tree(w[:3]),tree(w[3:])
    s=[row+[2]*3 for row in A]+[[2]*3+row for row in B]
    a,b=verify(s)
    alltests+=a
    strict+=b
print("Distinct-index profiles by size and d",alltests,"with strict minimum",strict)

def frac(x):
    return x-x.__floor__()
cases=0
for S,d in product(range(5,13),range(1,8)):
    for s in range(1,12):
        if (S*d-1)%s!=0:
            continue
        for z in range(1,9):
            if gcd(s,z)>1:
                continue
            g=gcd(z,d)
            b=(S*d-1)//s
            assert gcd(b,d)==1
            for K in range(1,6):
                low=set()
                high=set()
                for n in range(1,K*z+1):
                    for j in range(n*d//z+1):
                        if (n-S*z*j)%s:
                            continue
                        h,r=divmod(n*d-z*j,s)
                        assert r==0 and h>=0
                        (low if h else high).add((n,j))
                assert len(high)==K*g
                counts=sum((F(z*l,s*d)-frac(F(S*z*l,s))).__ceil__()
                           for l in range(1,K*d+1))
                T=K*d-2*sum(frac(F(S*z*l,s)) for l in range(1,K*d+1))
                assert counts==len(low)
                assert 2*counts==K*K*F(d*z,s)+K*(F(z,s)-g)+T
                assert 2*counts-K*(K+S)*F(d*z,s)-T==-K*(b*z+g)
                cases+=1
print("Exact triangle, phase, top and index checks",cases)
print("Signed matrices and arithmetic samples only. No Keller pair constructed.")
