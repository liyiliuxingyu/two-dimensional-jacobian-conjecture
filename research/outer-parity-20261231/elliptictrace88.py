"""Exact elliptic trace matrix and a spanning minor for the eight-node model."""
import sympy as s
from functools import lru_cache
from itertools import combinations_with_replacement

x,t=s.symbols('x t')
P=5*x**3-450*x**2+12825*x-111375
Q=x**5-12150*x**3+850500*x**2-22416750*x+s.Rational(422364375,2)
assert s.degree(s.gcd(P,s.diff(P,x)),x)==0
# z^2=P, t=-Q-2P*z; D(x)=2z, D(z)=P'.
A=-6*P*P.diff(x)
B=-2*Q.diff(x)
p=s.Poly(P,x)
q=s.Poly(Q-x**5+t,x)
basis=[(i,j) for j in range(2) for i in range(5)]

@lru_cache(None)
def reduce_monomial(i,j):
    if i<5 and j<2:
        return s.eye(10)[:,i+5*j]
    v=s.zeros(10,1)
    if j>=2:
        for (k,),c in p.terms():
            v+=c*reduce_monomial(i+k,j-2)
    else:
        for (k,),c in q.terms():
            v-=c*reduce_monomial(i-5+k,j)
        for (k,),c in p.terms():
            v-=2*c*reduce_monomial(i-5+k,j+1)
    return v.applyfunc(s.expand)

@lru_cache(None)
def trmon(i,j):
    return s.expand(sum(reduce_monomial(i+k,j+l)[r] for r,(k,l) in enumerate(basis)))

def tr(u,v):
    return s.expand(sum(c*trmon(e,j) for j,f in enumerate([u,v])
                        for (e,),c in s.Poly(f,x).terms()))

def mul(e,f):
    u,v=e
    r,z=f
    return s.expand(u*r+v*z*P),s.expand(u*z+v*r)

def col(i):
    uv=(x**(i//2),0) if i%2==0 else (0,x**((i-3)//2))
    H,K=mul(uv,(A,B))
    return [tr(H,K),tr(x*H,x*K),tr(*mul(uv,(0,2)))]

ids=[0]+list(range(2,16))
cols=[col(i) for i in ids]
assert all(s.degree(c,t)<=k for row in cols for c,k in zip(row,[2,2,1]))
M=s.Matrix([[e[i].coeff(t,j) for e in cols] for i in range(3) for j in range(3 if i<2 else 2)])
def pair(v):
    return tuple(s.factor(sum(c*x**(i//2 if r==0 else (i-3)//2) for i,c in zip(ids,v) if i%2==r)) for r in (0,1))
ns=[pair(v) for v in M.nullspace()]
h=x**2-85*x+1755
N=h*h-4*P
def divh(e):
    u,v=e
    r=s.cancel((u*h-2*P*v)/N)
    z=s.cancel((v*h-2*u)/N)
    assert s.denom(r).is_number and s.denom(z).is_number
    return r,z
def mul(e,f):
    u,v=e
    r,z=f
    return (s.expand(u*r+v*z*P),s.expand(u*z+v*r))
ds=[divh(v) for v in ns]
def Mcols(V,n):
    return s.Matrix([[s.expand(f[r]).coeff(x,i) for f in V] for r in range(2) for i in range((n-3*r)//2+1)])

assert M.rank()==8 and len(ns)==7
assert M.rref()[1]==(0,1,2,3,4,6,7,8)
assert M* s.Matrix.hstack(*M.nullspace())==s.zeros(8,7)
def wt(u,v):
    return max(2*s.degree(u,x),3+2*s.degree(v,x))
assert [wt(*z) for z in ns]==[6,10,11,12,13,14,15]
assert [wt(*z) for z in ds]==[2,6,7,8,9,10,11]
assert all(mul((h,2),w)==(s.expand(e[0]),s.expand(e[1])) for w,e in zip(ds,ns))
vs=[mul(ds[i],ds[j]) for i,j in combinations_with_replacement(range(6),2)]
U=Mcols(vs,20)
def mod(c):
    return int(s.numer(c))*pow(int(s.denom(c)),-1,1009)%1009

def pivots(M):
    a=M.applyfunc(mod).tolist()
    n,m=M.shape
    r=0
    for i in range(m):
        k=next((j for j in range(r,n) if a[j][i]),None)
        if k is None:
            continue
        a[r],a[k]=a[k],a[r]
        for j in range(r+1,n):
            x0=a[j][i]*pow(a[r][i],-1,1009)%1009
            a[j]=[(z-x0*w)%1009 for z,w in zip(a[j],a[r])]
        r+=1
        yield i
S=list(pivots(U))
assert len(S)==20
D=U[:,S].det(method='domain-ge')
assert mod(D)!=0 and D!=0
print("trace matrix",M.shape,"pivots",M.rref()[1])
print("kernel orders",[wt(*z) for z in ns])
print("orders after dividing by x^2-85x+1755+2z",[wt(*z) for z in ds])
print("product matrix",U.shape,"omitted column",list(set(range(21))-set(S))[0])
print("exact determinant",D)
print("determinant modulo 1009",mod(D))

import hashlib
data="\n".join(" ".join(map(str,row)) for row in M.tolist())+"\n"
print("trace matrix SHA256",hashlib.sha256(data.encode("ascii")).hexdigest())
