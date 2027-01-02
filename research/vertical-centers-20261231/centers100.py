"""Exact ordinary-root and rotation tests for the two-chart model."""
from itertools import combinations
from math import gcd
from sympy import QQ, Poly, binomial, symbols, expand, diff, cancel, simplify

X, b, Y, Z = symbols("X b Y Z")
for m in range(2,32):
    R = Poly(sum(binomial(2*i,i)/4**i * Z**i for i in range(m)), Z, domain=QQ)
    B = Poly(b*R.eval(1-b*b), b, domain=QQ)
    T = Poly(1-b**2, b, domain=QQ)
    F = (1-B**2).exquo(T**m)
    k = (2*m-1)*binomial(2*m-2,m-1)/4**(m-1)
    assert B.diff() == T**(m-1)*k
    assert F.degree()==2*m-2 and F.gcd(F.diff()).degree()==0
    assert all(F.eval(t)!=0 for t in (0,1,-1))
    assert F.gcd(B.diff()).degree()==0
    assert (F.gcd(B+1).degree(),F.gcd(B-1).degree()) == (m-1,m-1)
print("30 polynomials: ordinary roots, two signs, square-free factors")

count = 0
for m in range(2,10):
    k = (2*m-1)*binomial(2*m-2,m-1)/4**(m-1)
    B = expand(b*sum(binomial(2*i,i)/4**i*(1-b*b)**i for i in range(m)))
    for a in (1,2,5,8):
        h = (m-1)*a+1
        z = X**a*(1-b**2)
        # Equality of Laurent forms after removing the exact differential.
        assert cancel(z**(1-m)*diff(B,b)-k*X**(1-h)) == 0
        assert cancel(-X**h*diff(B,b)*diff(z,X)/z**m+a*k)==0
        j = a//2
        beta = X**(-j)+2*X**(h-1)+3*X**h
        assert expand(diff(beta+X**h*Y,X)*X**(1-h)).coeff(X,-1)==2*(h-1)
        count += 1
print(f"{count} residue and two-form identities")

count = 0
for a in range(1,14):
    m=2
    h=a+1
    for support in combinations(range(-(a//2),h-1),3):
        for mult in (1,2):
            n = mult*a
            g = gcd(n,*(i-a for i in support))
            zero = []
            for r in range(n):
                active = [i for i in support if (r*(i+a))%n]
                if not active:
                    zero.append(r)
                else:
                    assert h-min(active)>=2
            assert len(zero)==g
            count += 1
print(f"{count} ordinary and signed rotation supports checked")

z = symbols("z")
L, R, n = z**9*(z-1)**3, -2*z*(1-z), 6
assert cancel(diff(R,z)-diff(L,z)*R/(n*L)-1)==0
for s in range(1,17):
    f = X**s
    Ln = L.subs(z,f)*X**(-n*(s-1))
    Rn = R.subs(z,f)/diff(f,X)
    assert cancel(diff(Rn,X)-diff(Ln,X)*Rn/(n*Ln)-1)==0
    assert cancel(Rn**6*L.subs(z,f)*s**6-R.subs(z,f)**6*Ln)==0
print("16 auxiliary ODE and residual composition tests (no Keller pair assumed)")
