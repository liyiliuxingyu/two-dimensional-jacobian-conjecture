"""Local and simultaneous pole-order checks for G7108--7127, with exact coefficients."""
from fractions import Fraction
from math import gcd
from collections import Counter
import sympy as sp

tested = shorts = positive = equal = 0
multiplicity = Counter()
for U in range(2,47):
    for V in range(2,41):
        A = U+V
        for s in range(2,U+1):
            if U%s or gcd(V,s)!=1:
                continue
            R = pow(V,-1,s)
            mu, nu = U*R//s, (V*R-1)//s
            d,h = divmod(s,R)
            c = mu+nu
            assert min(mu,nu)>0 and s*c==R*A-1
            assert mu*h%R==0 and (nu*h+1)%R==0
            a,b = mu*h//R,(nu*h+1)//R
            kap = a+b-1
            assert kap==A-1-d*c>=0
            assert (mu*b-nu*a)*R==mu
            assert R*(1-A)-(R-1)-s==-s*(c+1)
            shorts += R>1
            for k in range(d+1):
                tested += 1
                defect = A-1-((d-k)*c+kap)
                assert defect == k*c
                n = s-R*k
                assert n==h+R*(d-k)
                if n:
                    positive += 1
                    multiplicity[U,V,defect,n]+=1
                else:
                    assert R==1 and k==s and defect==A-1
                    equal += 1
print("Nonunit short lengths", shorts, "horizontal cases", tested)
print("Positive drops", positive, "zero drops before obstruction", equal)
print("Equal parameter, defect and drop bins", sum(x>1 for x in multiplicity.values()))

z, p, q, v = sp.symbols("z p q v")
wronskians = lines = 0
for U,V,s in [(4,3,4),(6,5,3),(6,5,6),(7,2,7),(2,3,2),(8,3,4),(14,5,7)]:
    R = pow(V,-1,s)
    mu,nu = U*R//s,(V*R-1)//s
    d,h = divmod(s,R)
    a,b = h*mu//R,(h*nu+1)//R
    for D in (1,p-2,(p+1)**2):
        f,g = p**a*D**mu,(p**b if R>1 else p-3)*D**nu
        W = mu*f*sp.diff(g,p)-nu*sp.diff(f,p)*g
        assert sp.cancel(W-sp.Rational(mu,R)*p**(a+b-1)*D**(mu+nu))==0
        wronskians += 1
for n in range(1,8):
    for d in range(n):
        # A primitive parametrization with unequal coordinate degrees.
        if gcd(n,d)!=1:
            continue
        first,second = z**n+1,z**d
        H=sp.resultant(first-p,q-second,z)
        assert sp.degree(H,q)==n and sp.degree(H,p)==d
        assert sp.Poly(H,p,q).total_degree()==n
        for slope in (-2,0,3):
            intercept = 7
            H0 = H.subs(q,slope*p+intercept)
            assert sp.degree(H0,p)==(n if slope else d)
            assert sp.degree(second-slope*first-intercept,z)==sp.degree(H0,p)
            lines += 1
print("Symbolic short Wronskians", wronskians, "line intersections", lines)
print("These samples only check formulas, not existence of a global Keller pair.")
