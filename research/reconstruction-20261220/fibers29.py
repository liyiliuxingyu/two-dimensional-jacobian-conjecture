"""G595, G597, G602--607. Exact symbolic checks and small integer tests."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as S

def zero(f):
    assert S.cancel(f)==0

a,r,m,s,d,D,B,h,u,N,b=S.symbols("a r m s d D B h u N b")
m=2*a+1
b=m*r
ratio=(1/s-1-a*r)/(b+2)
zero(s*(a*r+ratio*b)-r*(m-s)/(b+2))
zero(1+a*r-a*(b+2)/m-1/m)
zero(a*((B/h)*(s+1))-m*((N+1)*(s+1)-1)/h - ((a*B-m*N)*(s+1)-m*s)/h)
zero(m*(a*(B-2*N)**2-2*(B-2*N)*N+u)-2*(a*B-m*N)**2-(m*(u-2*(B-N)*N)+a*B**2))
print("leading multiplier, contact, variance: symbolic OK")

def partitions(n,lim=None):
    if not n:
        yield ()
    for k in range(1,min(n,lim or n)+1):
        for rem in partitions(n-k,k):
            yield (k,)+rem

def calc(mode,a,ks,ds):
    m=2*a+1
    b=sum(k*d for k,d in zip(ks,ds))
    l=([0]+list(ks[1:])) if mode=="mix" else [k//2 for k in ks]
    z=[d for t,d in zip(l,ds) for _ in range(t)]
    nr=sum(z)
    if mode=="mix":
        q=sum(k*d*d for k,d in zip(ks[1:],ds[1:]))-2*ds[0]*nr
        pole=(a+1,)+(1,)*(len(ds)-1)
    else:
        q=F(sum(k*d*d for k,d in zip(ks,ds))-b*b,2)
        pole=(1,)*len(ds)
    assert len(z)==a
    assert sum(k*d for k,d in zip(ks,pole))==m
    assert sum(t*d for t,d in zip(l,pole))==a
    assert q==sum(v*v for v in z)-2*(b-nr)*nr
    v=[b-2*nr-d for d in z]
    delta=a*b-m*nr
    tot=sum(t*t for t in v)+sum((t-w)**2 for t in v for w in v)
    assert delta==sum(v) and tot==m*q+a*b*b and tot>=delta
    if delta>0:
        assert (tot==delta)==all(c==1 for c in v)
        if tot==delta:
            assert b%m==1 and all(d==b//m for d in z)
            if mode=="odd":
                assert ks[0]==1
    return int(delta>0), int(delta>0 and tot==delta)

for mode in ("mix","odd"):
    count=positive=equal=0
    for a in range(1,6):
        for u0 in range(a if mode=="odd" else 1):
            for parts in partitions(a-u0):
                ks=(2*u0+1,)+tuple(k*(1 if mode=="mix" else 2) for k in parts)
                for ds in product(range(1,6),repeat=len(ks)):
                    p,e=calc(mode,a,ks,ds)
                    positive+=p
                    equal+=e
                    count+=1
    print(mode,"profiles",count,"positive",positive,"equality",equal)

count=0
for a in range(1,60):
    for r in range(1,60):
        B=(2*a+1)*r+1
        for h in range(1,a+1):
            if B%h or a*r%h:
                continue
            assert a%h==0 and gcd(h,B-a*r-1)==1
            H=F(a,h)-a-1
            if h>=2:
                assert 2*(-H)>=a+2
            assert (H==-a)==(h==a)
            count+=1
print("integral contact cases",count)
