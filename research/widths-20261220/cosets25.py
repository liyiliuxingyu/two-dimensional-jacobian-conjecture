"""G474--476. Enumerate actual sets and compare projected edge products."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from functools import lru_cache
from collections import Counter

def two(x):
    return x*(x-1)

def inner(M,s,S,x,y):
    return (1-F(2*(M-1)*x,s*S)
            +F((M-1)*(M-2)*y,two(s)*two(S)))

@lru_cache(None)
def samples(a,r,q,t,start):
    pieces=[]
    for c in range(start,a,a//q):
        pieces.append(tuple(sum(1<<(r*c+j) for j in js)
                            for js in combinations(range(r),t)))
    return [sum(indices) for indices in product(*pieces)]

def direct(a,r,q,t,Q,T,d):
    left=samples(a,r,q,t,0)
    right=samples(a,r,Q,T,d)
    freq=Counter((x&y).bit_count() for x in left for y in right)
    n=len(left)*len(right)
    return (F(sum(x*v for x,v in freq.items()),n),
            F(sum(two(x)*v for x,v in freq.items()),n),n)

def projected(M,r,k,q,t,Q,T):
    x=F(k*t*T,r)
    y=F(k*two(t)*two(T),two(r))+F(two(k)*t*t*T*T,r*r)
    return inner(M,q*t,Q*T,x,y)

def shifted(M,a,r,q,t,Q,T):
    m=a*r
    u=F(t-1,q*t-1)
    v=F(t,q*t-1)
    U=F(T-1,Q*T-1)
    V=F(T,Q*T-1)
    return 1-F(2*(M-1),m)+(M-1)*(M-2)*(
        u*U/(m*(r-1))+(gcd(q,Q)-1)*v*V/(m*r))

def run():
    nitems=ntests=0
    for a,r in [(2,2),(2,3),(3,2),(3,3),(4,2),(4,3),(6,2)]:
        rows=[(q,t) for q in range(1,a+1) if a%q==0
              for t in range(2,r+1)]
        for (q,t),(Q,T) in product(rows,repeat=2):
            ell=a//lcm(q,Q)
            for d in range(a//Q):
                k=len(set(range(0,a,a//q))&set(range(d,a,a//Q)))
                assert k==(gcd(q,Q) if d%ell==0 else 0)
                x,y,nn=direct(a,r,q,t,Q,T,d)
                nitems+=nn
                for M in (a*r+2,a*r+3,2*a*r):
                    real=inner(M,q*t,Q*T,x,y)
                    assert real==projected(M,r,k,q,t,Q,T)
                    gamma=shifted(M,a,r,q,t,Q,T)
                    assert real-1==(ell*(gamma-1) if k else 0)
                    if (q,t)==(Q,T) and d==0:
                        assert F(two(M-q*r),two(q*r))<=real
                        assert real<=F(two(M-q*t),two(q*t))
                    ntests+=1
    print("ordered samples",nitems,"exact comparisons",ntests)
    assert shifted(9,2,3,1,2,1,2)==3
    assert [projected(9,3,k,1,2,1,2) for k in (0,1)]==[1,5]
    cnt=improved=0
    for a,n in product(range(1,65),repeat=2):
        ell=gcd(a,n)
        for J in range(1,n+1):
            if n%J:
                continue
            H=n//J
            direct_hits=sum(1 for h in range(0,n,J) if h%ell==0)
            assert ell*direct_hits==H*gcd(ell,J)
            improved+=int(ell*direct_hits>H)
            cnt+=1
    print("layer tests",cnt,"nontrivial gcd factor",improved)

if __name__=="__main__":
    run()
