"""Mixed coefficients via ordinary power series on repeated weights."""
from fractions import Fraction as F
from math import factorial as fac, prod
from collections import Counter
from itertools import product, combinations
from functools import cache

def partitions(n, k=1):
    if n==0:
        yield ()
    for a in range(k,n+1):
        for T in partitions(n-a, a):
            yield (a,)+T

@cache
def series(T):
    if not T:
        return F(1)
    m=Counter(T)
    n=len(T)
    d=F(0)
    if n<=4:
        d=F((-1)**n*fac(4),fac(4-n)*prod(fac(x) for x in m.values()))
        d*=prod(1-x for x in T)/(1-sum(T))
    for cut in product(*(range(v+1) for v in m.values())):
        if sum(cut) in (0,n):
            continue
        J=tuple(x for x,k in zip(m,cut) for _ in range(k))
        K=tuple(x for x,k in zip(m,cut) for _ in range(m[x]-k))
        d-=series(J)*series(K)
    return d/2

@cache
def moment(T):
    # Integrate the product by direct inclusion-exclusion.
    return sum((-1)**(len(T)-j)*prod(1-u for u in Q)/(F(1)-sum(Q))
        for j in range(len(T)+1) for Q in combinations(T,j))

def profile(T):
    n=len(T)
    scale=12*fac(n-3)
    unlabelled=-series(T)
    m3=sum(moment(Q) for Q in combinations(T,3))
    v=unlabelled*prod(fac(x) for x in Counter(T).values())/(scale*m3)
    assert isinstance(v,F)
    assert F(7,256)<=v<=F(4,3)
    return v

@cache
def loss(T):
    b=sum(T)
    e=sum(F(7,2)*(F(1,2)-b+x)*x for x in T)
    e+=4*sum(moment(Q) for Q in combinations(T,2))
    assert isinstance(e,F)
    assert 0<=e<=F(249,256)
    return e

for h in (16,24,32):
    vals=[]
    broad=[]
    costs=[]
    for n in range(1,h//2+1):
        for p in partitions(n):
            T=tuple(F(t,h) for t in p)
            costs.append(loss(T))
            if len(T)<3:
                continue
            v=profile(T)
            vals.append(v)
            if 4*max(T)>1:
                broad.append(v)
    print('grid',h,'profiles',len(vals),'larger individual weights',len(broad))
    print('ratio',min(vals),max(vals),'max joint loss',max(costs))
    print('new domain',min(broad),max(broad))
for n in range(3,15):
    assert 2*fac(3)*fac(n-3)==12*fac(n-3)
    if n>=4:
        assert fac(4)//2*fac(n-3)==12*fac(n-3)
        assert 9*2*fac(2)**2==3*fac(4)
    if n>=5:
        assert 6*fac(2)*fac(3)*fac(n-3)//fac(2)==36*fac(n-3)
    if n>=6:
        assert 2*fac(3)**2*fac(n-3)//fac(3)==12*fac(n-3)
print('ordered and unordered factorials verified through size 14')
