"""Necessary polar moments for m=5, d=6, deg C=2. Exact arithmetic."""
from math import comb
from functools import lru_cache
from flint import fmpq as q, fmpq_mpoly_ctx as ctx
R=ctx.get(("C","T"))
C,T=R.gens()
K=q(1660753125,2)
D=T*T-K
P=[-111375,12825,-450,5]
Q=[q(422364375,2),-22416750,850500,-12150,0,1]
crit=[-q(1,3),-15,-720,-37125,45,2700,170100,T/3+q(22325625,2)]
@lru_cache(None)
def val(i,j):
    # Top coefficient of X^i Y^j.
    if j>=3:
        return (T*val(i,j-3)+sum(3*a*val(i+l,j-2) for l,a in enumerate(P))
                 +sum(a*val(i+l,j-3) for l,a in enumerate(Q) if a))
    if i>=4:
        return (C*jval(i-4,j)-sum(3*l*P[l]*val(i+l-5,j+1) for l in range(1,4))
                 -sum(l*Q[l]*val(i+l-5,j) for l in range(1,4)))/5
    return R.constant(int(i==3 and j==2))
@lru_cache(None)
def jval(i,j):
    return 3*(val(i,j+2)-sum(a*val(i+l,j) for l,a in enumerate(P)))
@lru_cache(None)
def lval(i,j):
    # Use LJ=D and LFx=-CD with the eight initial values.
    if j>=2:
        return sum(a*lval(i+l,j-2) for l,a in enumerate(P))+D*val(i,j-2)/3
    if i>=4:
        return (C*D*val(i-4,j)-sum(3*l*P[l]*lval(i+l-5,j+1) for l in range(1,4))
                -sum(l*Q[l]*lval(i+l-5,j) for l in range(1,4)))/5
    return 0*C+crit[4*j+i]
@lru_cache(None)
def mom(fn,i,w):
    return sum(comb(w,k)*(-C)**k*fn(i+k,w-k) for k in range(w+1))
assert mom(jval,0,2)==3 and mom(lval,0,1)==15*C+45
assert mom(jval,1,2)==12*C**2/25+117*C/5+378

N=8
S=ctx.get(("a","b","v"))
a,b,v=S.gens()
zero=S.constant(0)
one=S.constant(1)
beta=q(72,125*323)
def convolution(u,w):
    r=[zero]*(N+1)
    for i,t in enumerate(u):
        if not t:continue
        for j,y in enumerate(w[:N+1-i]):
            if y:r[i+j]=r[i+j]+t*y
    return r
def add(u,w):
    return [x+y for x,y in zip(u,w)]
def inv(u):
    assert u[0]==1
    r=[one]
    for j in range(1,N+1):
        r.append(-sum(u[i]*r[j-i] for i in range(1,j+1)))
    return r
unit=[one]+[zero]*N
@lru_cache(None)
def cp(k):
    if k==0:return unit
    return convolution(cp(k-1),[one,a,b])
@lru_cache(None)
def up(k):
    if k==0:return unit
    return convolution(up(k-1),[2*one,a])
@lru_cache(None)
def basic(h,n,i):
    # i is the power of T B'/B. The other derivative is T C'.
    out=[zero]*(N+1)
    def append(p,j,tz,mu,delta):
        for (k,l),co in p.to_dict().items():
            s=6*n+4*h-2*(k+j)-l-tz
            w=3*n+2*h-k-j
            if s>N:continue
            assert s>=0 and w>=0
            term=convolution(cp(k),up(j))
            scale=co*mu*beta**(-n)*v**w
            for r in range(N+1-s):
                if term[r]:
                    z=term[r]*scale
                    out[s+r]+=z
                    if delta and s+r+2<=N:out[s+r+2]-=K*z
    append(mom(jval,h+2-i,n+i),2-i,0,comb(2,i),True)
    if i<=1:append(mom(val,h+1-i,n+i),1-i,1,-2,True)
    if i==0:append(mom(lval,h,n),0,0,1,False)
    return out
def evalmom(h,B):
    z=inv(B)
    sb=convolution([(6-j)*t for j,t in enumerate(B)],z)
    terms=[unit,sb,convolution(sb,sb)]
    acc=[zero]*(N+1)
    for n in reversed(range(N+2)):
        acc=convolution(acc,z)
        for i in range(3):acc=add(acc,convolution(basic(h,n,i),terms[i]))
    return acc
B=unit[:]
for k in range(1,7):
    t=evalmom(0,B)
    assert not any(t[:k])
    B[k]=one
    slope=evalmom(0,B)[k]-t[k]
    assert slope.is_constant() and slope
    B[k]=-t[k]/slope
    print("B",k,"slope",slope,"terms",len(B[k]))
m0=evalmom(0,B)
m1=evalmom(1,B)
assert m1[0]==q(12,25) and not any(m0[:7])
H=[one,(m1[0]*B[1]-m1[1])/m1[0]]
H.append((m1[0]*B[2]-m1[2]-H[1]*m1[1])/m1[0])
U=[d-m1[0]*y for d,y in zip(convolution(H,m1),B)]
assert not any(U[:3])

import sympy as sp
r,t,z=sp.symbols('r t z')
def change(p,i):
    out=sp.S.Zero
    for (u,l,k),coef in p.to_dict().items():
        u,l,k=map(int,(u,l,k))
        assert u%2==i%2
        out+=sp.Rational(str(coef))*r**(u//2)*t**l*z**k
    return out
def primitive(p):
    return sp.Poly(p,r,t,z,domain=sp.QQ).clear_denoms()[1].primitive()[1].as_expr()
for even in (False,True):
    pol=[]
    for j in range(3,9):
        if even and j%2: continue
        p=change(U[j],j)
        pol.append(primitive(p.subs(r,0) if even else p))
    if not even:
        p0=pol[0]
        assert sp.degree(p0,r)==1 and p0.coeff(r).is_number and p0.coeff(r)!=0
        pol=[primitive(p.subs(r,-p0.subs(r,0)/p0.coeff(r)).expand()) for p in pol[1:4]]
    print("a=0",even,"degrees",[sp.total_degree(p) for p in pol])
    g=sp.groebner(pol,t,z,domain=sp.QQ,order="grevlex")
    assert list(g)==[sp.S.One]
    r1,r2=(sp.Poly(sp.resultant(pol[0],p,t),z,domain=sp.QQ) for p in pol[1:])
    print("basis",list(g),"resultant degrees",r1.degree(),r2.degree(),"gcd degree",r1.gcd(r2).degree())
    assert r1.gcd(r2).degree()==0
print("m=5, d=6, c=2 excluded by the two necessary moments")
