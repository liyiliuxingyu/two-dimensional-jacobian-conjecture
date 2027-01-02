"""Exact independent coefficient recurrences for signed leading terms."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations_with_replacement, combinations
from functools import cache

# Mixed labelled monomials. For s_i=d_i/4 extract the normalized square root
# of E(1-sum_i z_i (1-s_i) exp(s_i t))^4 on a labelled square-zero algebra.
@cache
def A(T):
    k=len(T)
    if k==0:return F(1)
    if k>4:return F(0)
    r=F((-1)**k*factorial(4),factorial(4-k))
    for t in T:r*=1-t
    return r/(1-sum(T))

def sub(T,m):
    for I in combinations(range(len(T)),m):
        yield tuple(T[i] for i in I),tuple(T[i] for i in range(len(T)) if i not in I)

@cache
def exact(T):
    k=len(T)
    if k==0:return F(1)
    p=A(T)
    for j in range(1,k):
        p-=sum(exact(I)*exact(J) for I,J in sub(T,j))
    return p/2

@cache
def moment(T):
    if not T:return F(1)
    p=F(1)
    for t in T:p*=-t
    p+=sum(t*moment(T[:i]+T[i+1:]) for i,t in enumerate(T))
    return p/(1-sum(T))

def check(T):
    k=len(T)
    lead=12*factorial(k-3)*sum(moment(I) for I,J in sub(T,3))
    assert lead>0
    r=-exact(T)/lead
    assert F(1,128)<=r<=F(4,3)
    return r

for v in [12,20,24]:
    n=0
    ratios=[]
    for k in range(3, min(8, v//2)+1):
        for t in combinations_with_replacement(range(1, v//4+1), k):
            if 2*sum(t)>v:continue
            T=tuple(F(a,v) for a in t)
            ratios.append(check(T))
            n+=1
    print("denominator",v,"profiles",n,"range",min(ratios),max(ratios))

# Single support, including the boundary n*d=2. Differentiate f^2=P to
# get 2P f'=P'f, so only four terms are needed at any degree.
from flint import fmpq as Q
def single(n):
    assert n>=3
    s=Q(1,2*n)
    P=[Q((-1)**i*comb(4,i))*(1-s)**i/(1-i*s) for i in range(5)]
    f=[Q(1)]
    w=2*s**3*(1+s)/((1-2*s)*(1-3*s))
    for j in range(1,n+1):
        f.append(sum(((3*i-2*j)*P[i]*f[j-i] for i in range(1,min(4,j)+1)),Q(0))/(2*j))
        if j>=3:assert Q(1,128)*2*w<=-f[j]<=Q(4,3)*2*w
    for j in range(1,min(20,n)+1):
        assert sum((f[i]*f[j-i] for i in range(j+1)),Q(0))==(P[j] if j<=4 else 0)
    return int(-f[n]*1000000/(2*w))
for n in [3,4,5,6,8,10,20,40,100,500,2000]:
    print("single",n,"ratio floor in millionths",single(n))
