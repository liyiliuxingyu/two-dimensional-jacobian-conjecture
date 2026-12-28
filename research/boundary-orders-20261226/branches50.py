"""G2136–G2140. Exact finite checks of labels, orders and a local integration.
The local data are formal models. They do not define global Keller maps.
"""
from fractions import Fraction as Q
from math import gcd
from collections import Counter
from itertools import product
from sympy import symbols, Rational, Poly, expand, diff, integrate, factor

def cycles(m, step):
    seen=set()
    sizes=[]
    for i in range(m):
        if i in seen:
            continue
        u=i
        n=0
        while u not in seen:
            seen.add(u)
            u=(u+step)%m
            n+=1
        assert u==i
        sizes.append(n)
    return sizes

charts=marks=0
for e,a,F in product(range(2,29),range(1,14),range(1,8)):
    if a>=e or gcd(e,a)!=1:
        continue
    E=e*F
    # t^(-A/(aE)) sigma, sigma labelled by i modulo aE.
    # omega is forced by sigma^e omega = 1. The chart
    # quotient rotates sigma by E steps and omega by -e F.
    preimages=Counter()
    for i in range(a*E):
        om=(-i)%(a*F)
        assert (-(i+E))%(a*F)==(om-e*F)%(a*F)
        preimages[(-i)%E]+=1
    assert len(preimages)==E and set(preimages.values())=={a}
    for k in range(1,1+(e-1)//a):
        w=F*(e-a*k)
        assert w>0 and w+a*F*k==E
        assert {i*E//gcd(E,k) for i in range(gcd(E,k))}=={
            i for i in range(E) if (i*k)%E==0}
        assert gcd(E,k)==gcd(w,k)
        for extra in range(3):
            cross=k*(w-1)+extra
            assert w+cross-1+(k+1)*a*F*k==(k+1)*(E-1)+extra
        marks+=E
        charts+=1
print("G2137 charts",charts,"labels counted including the original line",marks)
ne=0
for E,w,L in product(range(2,27), range(1,16), range(1,14)):
    q=L//gcd(w,L)
    i=0
    orbit=[]
    while i not in orbit:
        orbit.append(i)
        i=(i+w)%L
    assert i==0 and len(orbit)==q
    for numer in range(1,7):
        B=Q(numer,q)
        A=q*(Q(w,L)+B)
        assert A.denominator==1
        A=int(A)
        g=gcd(E,A)
        # Full orbit at infinity with a fixed labelling on each of q levels.
        perm={(j,i): ((j+1)%q,(i+(A if j+1==q else 0))%E)
              for j in range(q) for i in range(E)}
        sizes=[]
        while perm:
            start=next(iter(perm))
            key=start
            n=0
            while key in perm:
                key=perm.pop(key)
                n+=1
            assert key==start
            sizes.append(n)
        assert sorted(sizes)==[q*E//g]*g
        assert cycles(E,A)==[E//g]*g
        assert Q(A,g)/Q(sizes[0])==(Q(w,L)+B)/E
        ne+=1
print("G2140 lifted permutations",ne)
# G2139: formal local perturbation A(r,v)=v^3+v+r*v^2+r^3*v^4.
# r = x*z, t=1/x, v=W/x. The original line has z=1, W=-1.
# U fixed, x^3 U = W^3+x^2(W+z W^2+z^3 W^4).
x,z,H=symbols("x z H")
A=H**3+x**2*(H+z*H**2+z**3*H**4)
L=expand(A.subs({z:1,H:-1}))
def trunc(expr,p=x,n=7):
    return sum(c*p**i for (i,),c in Poly(expand(expr),p).terms() if i<n)
def compose(poly,sub):
    out=0
    for c in Poly(poly,H).all_coeffs():
        out=trunc(out*sub+c)
    return out
W=-1
for n in (2,4,6):
    W-=x**n*expand(compose(A,W)-L).coeff(x,n)/3
assert expand(compose(A,W)-L)==0
assert expand(W.subs(z,1)+1)==0
d=compose(diff(A,H),W)
R=Rational(1,3)
for n in (2,4,6):
    R-=x**n*expand(d*R-1).coeff(x,n)/3
assert trunc(R*d-1)==0
# Compare the fixed-U primitive at z and 1, removing its common x^4 factor.
J=integrate(trunc(z*R),z)
J=expand(J-J.subs(z,1))
assert factor(J.subs(x,0))==(z-1)*(z+1)/6
Z=-1
coefs=Poly(J,z).all_coeffs()
def evalJ(v):
    out=0
    for c in coefs:
        out=trunc(out*v+c)
    return out
for n in (2,4,6):
    Z+=x**n*expand(evalJ(Z)).coeff(x,n)*3
assert evalJ(Z)==0
# (x_source-b) = r*(r + r^2*v) in the local chart.
assert expand((z**2+z**3*W).subs({x:0,z:-1}))==2
print("G2139 fixed-U local equation, scaled second root through order 6:",Z)
print("All branch checks passed.")
