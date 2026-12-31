"""Enumerate cycle selections and compare the exponents used in the proof."""
import sympy as sp
from math import gcd
from collections import Counter
from itertools import product

v=sp.Symbol("v")
for h in (2,4,8):
    n=h//2
    count=Counter()
    for row in product(range(2),repeat=h):
        if row[:n]==row[n:]:
            continue
        count["minimal"]+=1
        def S(k):
            return tuple(sum(a*((-1)**((i*k)//n)) for i,a in enumerate(row)
                             if (i*k)%n==b) for b in range(n))
        assert all(any(S(k)) for k in range(1,h,2))
        if h==8 and not any(S(2)):
            assert not any(S(6))
            count["zero second"]+=1
    print("mask size",h,dict(count))

data=Counter()
border=Counter()
for j in range(2,241,2):
    mu=5*j-2
    for z in range(2*j-1,2001):
        s=j+z
        if gcd(s,mu)!=1:continue
        t=2*z+1-j//2
        h=gcd(t,8*s)
        assert h==gcd(t,8)
        assert 0<mu//2<s and 2*s-1<=3*z and 4*s-mu>=2*s
        data[h]+=1
        if h%2==0:
            l=t//2
            assert 1<l<s and 2*l>s
            assert max(4*l-20*z-5,3-16*s)<1-6*j-8*z
        if h%4==0:
            l=t//4
            assert max(4*l-4*z-1,3-18*s)<2*s-4*z-1<0
        if h==8:
            l=t//8
            d=mu//4
            assert j%8==6 and d>=7 and s==4*l+d and z>4*l
            if s<2*mu:
                L=s-4*z-1
                ep=L%4-2 if L%4==2 else 2
                assert (L-ep)%4==2 and L<0
                assert max(-4*z-1,4*l-4*z-1,3-19*s,-6*s,-2*s-4*mu)<L-ep
                if L-ep== -2*s:
                    border[ep]+=1
                    assert max(s-4*mu,-s-4*mu,-3*s,8*l-4*z-1,3-18*s,L)<-s-2
                    assert 2*s-4*z-1== -s+ep<0
                    if ep==0:assert 4*z-2*s!=s
            else:
                assert s>2*mu and l>d and 4*(l+d)-4*z-1< -s
                assert -s<s-4*mu<s and (s-4*mu)%2
print("admissible arithmetic pairs",sum(data.values()),sorted(data.items()))
print("borderlines",sorted(border.items()))

u,c=sp.symbols("u c")
def corr(a):
    return sp.series((1-u**2/c)**sp.Rational(a),u,0,4).removeO().coeff(u,2)
for j,z in [(6,17),(14,39),(6,53)]:
    s=j+z
    R=sp.Rational(s,4)
    L=s-4*z-1
    assert sp.simplify(corr(R-z)-corr(sp.Rational(L,4))+1/(4*c))==0
    if 4*z+1==3*s:
        assert sp.simplify(corr(2*R-z)-corr(-R)+1/(4*c))==0
print("three independent binomial series checked")
y=sp.Symbol("y")
g=y/sp.sqrt(1-y*y)
assert sp.simplify(g.diff(y)*(1-y*y)**sp.Rational(3,2))==1
for j in (6,14,22,30):
    d=(5*j-2)//4
    l=2*d+1
    t=8*l
    k=l+d
    D=sp.Symbol("D",nonzero=True)
    H=sp.Function("H")(y)
    # W^t=D(1-y^2), hence W'/W= -2y/(t*(1-y^2)).
    lp=(3*y-y**3).diff(y)/2
    f=k*(-2*y/(t*(1-y**2)))*(-1/lp)*H**(k+12*l-d)
    assert sp.simplify(f/H**(13*l)-4*k*y/(3*t*(1-y**2)**2))==0
print("four mixed leading terms and normalized derivative checked")
