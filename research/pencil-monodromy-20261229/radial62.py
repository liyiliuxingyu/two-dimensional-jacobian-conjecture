"""Exact checks for G3571-72, G3577 and G3581. No global map is claimed."""
from sympy import binomial, Rational, symbols, diff, expand, Poly
from itertools import combinations
from math import gcd

w=symbols("w")
for p in range(3,20,2):
    q=2
    K=w*w+1
    H=-sum(binomial(Rational(p,2),j)*w**(p-2*j) for j in range(p//2+1))
    det=expand(p*H*diff(K,w)-q*diff(H,w)*K)
    assert det.is_Rational and det>0
    assert Poly(H,w).is_sqf and Poly(K,w).is_sqf
    assert Poly(H,w).gcd(Poly(K,w)).degree()==0
    factors=[Poly(H,w),Poly(K,w)]
    for eta in [1,2,-1,Rational(1,2)]:
        d=Poly(H**q-eta*K**p,w)
        assert d.is_sqf and d.degree()==(p-1 if eta==1 else 2*p)
        factors.append(d)
    for r,s in combinations(factors,2):
        assert r.gcd(s).degree()==0
    print("p",p,"det",det,"third finite roots",factors[2].degree())

count=0
for p in range(3,32):
    for q in range(2,p):
        if gcd(p,q)!=1:
            continue
        a=pow(q,-1,p)
        b=(q*a-1)//p
        assert q*a-p*b==1
        for i in range(-7,8):
            for j in range(-7,8):
                wt=p*i+q*j
                exponent=a*i+b*j
                assert (q*exponent-b*wt,a*wt-p*exponent)==(i,j)
                count+=1
print("Laurent exponent pairs",count)
# An invariant conjugate subset need not be invariant under the generator.
for n in range(3,41):
    for m in range(1,n+1):
        orbit={(i*m)%n for i in range(n)}
        assert all((z+m)%n in orbit for z in orbit)
        assert (1 in orbit)==(gcd(n,m)==1)
        for j in range(-3,4):
            assert all((z+j*m)%n in orbit for z in orbit)
print("restricted cyclic actions for degrees 3..40 verified")
