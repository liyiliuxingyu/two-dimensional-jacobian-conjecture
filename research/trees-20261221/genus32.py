"""Exact algebra for G722, G729 to G744. Synthetic profiles only."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as sy

if not __debug__:
    raise RuntimeError("Enable assertions")

count = 0
for B in range(2,18):
    for a,b in product(range(1,2*B+1),range(1,3*B+1)):
        # Two roots, total degree at least B, at least one high value.
        if max(a,b)<=B or B in (a,b):
            continue
        high = [a>B,b>B,False]
        total = a+b
        g = [gcd(B,t) for t in [a,b,total]]
        G = gcd(B,a,b)
        M = sum(high)
        g2 = 2+B//G-sum(x//G for x in g)
        assert g2>=0 and g2%2==0
        for q in (2,3,5):
            E = [1 if v else q*(x+1) for v,x in zip(high,g)]
            T = [(2-q*x if v else q*x)-2*e for v,x,e in zip(high,g,E)]
            direct = 2+q*B-sum(T)
            split = 2*(M-1)*(q*G-1)+q*G*(g2+2*sum(
                x//G-1 for x,v in zip(g,high) if v))+2*sum(E)
            assert direct==split and split%2==0
            count += 1
print("Genus identities with two finite roots:",count)

x = sy.Symbol("x")
# P=x(x**r-1), one rotation orbit plus zero. Test the first split of G738.
accepted = []
for d in range(3,22):
    R = d-1
    D,s = F(2,d),F(1,R)
    c = s/(d*(D-s))
    assert c==F(1,d-2)
    P = x*(x**R-1)
    if c.denominator==1:
        L = sy.integrate(P**int(c),x)/P**int(c)
        assert sy.cancel(sy.diff(L,x)+c*sy.diff(P,x)*L/P-1)==0
        accepted.append(d)
    else:
        # In the absence of allowed poles only a linear L could work.
        u,v = sy.symbols("u v")
        rel = (u-1)*P+c*sy.diff(P,x)*(u*x+v)
        assert sy.linsolve(sy.Poly(rel,x).all_coeffs(),(u,v))==sy.EmptySet
assert accepted==[3]
print("Low local degree 2, d=3..21, not excluded:",accepted)

count = 0
for n in range(3,11):
    for r in range(1,n):
        P = x**r*(x-1)**(n-r)
        for ell in range(2,n):
            c = -F(ell,n)
            u = sy.symbols("u0:"+str(ell+1))
            L = sum(y*x**i for i,y in enumerate(u))
            eq = (sy.diff(L,x)-1)*P+c*sy.diff(P,x)*L
            sol = sy.linsolve(sy.Poly(eq,x).all_coeffs(),u)
            if sol!=sy.EmptySet:
                coeff, = sol
                assert coeff[-1]!=0 and ell*r!=n and ell*(n-r)!=n
                assert sy.expand(eq.subs(dict(zip(u,coeff))))==0
                count += 1
print("Solvable two-centre polynomial equations (n<=10):",count)

count = multi = 0
for B in range(3,24):
    for l,k,S in product(range(2,B),range(1,B),(5,7,8,11)):
        if l*k<=B:
            continue
        first = F(l*k-B,B*(l-1)*(S*k-1))
        bound = F((B-1)**2-B,B*(B-2)*(S*(B-1)-1))
        assert first<=bound<F(1,S*B-1)
        assert B*(l-1)*(S*k-1)-(l*k-B)*(S*B-1)==(B-k)*(B*S-l)
        count += 1
        # Two transitions, ending in a terminal pair.
        for j in range(1,k):
            m = max(l*k//B+1,k//j+1)
            if m>=S*k:
                continue
            eta = F(m,k)
            rho1 = (F(l,B)-F(1,k))/(eta-F(1,k))/(l-1)
            rho2 = rho1*(eta-F(1,j))/(S-F(1,j))
            assert 0<rho2<first
            s1,s2 = -rho1*eta,-rho2*S
            assert rho2==rho1-j*(s2-s1) and rho1+k*s1==F(1,l-1)-k*F(l,B*(l-1))
            assert rho2+j*s2==rho1+j*s1 and -F(l,B*(l-1))<s1<s2<0
            multi += 1
print("Strict terminal estimates:",count,"two-step comparisons:",multi)
print("All genus and splitting checks passed.")
