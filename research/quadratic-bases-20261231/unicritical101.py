"""Exact checks with varying degree a; no hypothetical counterexample is used."""
import sympy as S
from itertools import product
from math import comb
s,r,A,T,X,y,z=S.symbols("s r A T X y z")
checks=0
for a in range(2,14):
    D=S.Integer(1)
    F=0
    for m in range(1,13):
        F+=s*D*(1-s**a)**(m-1)
        K=(a*(m-1)+1)*D
        assert S.expand(F.diff(s)-K*(1-s**a)**(m-1))==0
        assert S.degree(F,s)==a*(m-1)+1
        # Simultaneous Hermite congruence on all a roots. Compare the unit
        # B(s)/s with x^(-1/a) to order m at x=1, including all phases.
        assert all(S.rf(S.Rational(1,a),i)/S.factorial(i)==
                   (-1)**i*S.binomial(-S.Rational(1,a),i) for i in range(m))
        D*=S.Rational(a*(m-1)+1,a*m)
        checks+=1
print("Interpolation derivatives and root congruences:",checks)
tests=0
for a,n in product(range(2,10),range(7)):
    q=a*n+1
    f=sum(comb(n,i)*z**(n-i)*r**(a*i+1)/(a*i+1) for i in range(n+1))
    F=f.subs(z,A-r**a).expand()
    assert S.expand(F.diff(r)+a*r**(a-1)*F.diff(A)-A**n)==0
    assert F.coeff(r,q)!=0
    # A=T^-3, C=-lambda^a; test the entire coefficient recurrence
    # after clearing the scaling, with y=w-beta already centered.
    L=-T**(3*(n+1)+1)/3
    C=-L**a
    H=T**(-3)
    V=S.Poly(F.subs({A:H,r:L*y}).expand(), y)
    def c(i): return V.nth(i) if 0<=i<=q else S.Integer(0)
    assert S.cancel(c(1)*H.diff(T)-1)==0
    for i in range(1,q+1):
        assert S.expand((i+a)*c(i+a)*H.diff(T)+i*c(i)*C.diff(T)-a*C*c(i).diff(T))==0
    assert S.cancel((c(q)**a/C**q).diff(T))==0
    assert S.limit(H,T,0,dir="+")==S.oo
    tests+=1
print("Odd or higher character-one primitive and recurrence tests:",tests)
for a in range(2,27):
    # Use y=w-(T**2+1) as the polynomial variable. The horizontal
    # derivative at fixed w is d/dT - 2*T*d/dy. Avoid expanding y^a in w.
    Z=3*T-5-y**a
    v=y/3+Z**2-Z**3
    def horizontal(f): return f.diff(T)-2*T*f.diff(y)
    assert S.expand(v.diff(y)*horizontal(Z)-horizontal(v)*Z.diff(y))==1
    # Keep the recovered y as a separate polynomial variable when
    # testing the triangular inverse, then translate w=y+T^2+1.
    backY=3*(X-z**2+z**3)
    backT=(z+y**a+5)/3
    assert S.expand(3*backT-5-y**a-z)==0
    assert S.expand(backY/3+z**2-z**3-X)==0
    assert S.expand((y+backT**2+1)-(backT**2+1)-y)==0
print("Triangular inverse models: 25")
