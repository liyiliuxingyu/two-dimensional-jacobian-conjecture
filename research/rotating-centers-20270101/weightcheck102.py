"""Face equations, valuation inequalities and limits of the symmetry test."""
from fractions import Fraction as F
from math import gcd, comb
import sympy as S

Y,Z=S.symbols("Y Z")
forms=0
for e in range(2,13):
    P=1+Y**e
    for n in range(10):
        Q=sum(comb(n,i)*P**(n-i)*(-1)**i*Y**(e*i+1)/(e*i+1) for i in range(n+1)).expand()
        r=S.Rational(e*n+1,e)
        assert S.expand(P*Q.diff(Y)-r*P.diff(Y)*Q)==1
        assert S.degree(Q,Y)==e*n+1
        assert all(not Q.coeff(Y,i) or i%e==1 for i in range(e*n+2))
        forms+=1
print("Coprime first faces with the normalized area equation",forms)

# Simultaneous chart integrality is sharp even without a target mate.
s,y=S.symbols("s y")
def valuation(expr):
    p=S.Poly(expr,s,y)
    return min(a for (a,b) in p.monoms())
count=0
for e in range(2,8):
    for n in range(1,16):
        q,k=divmod(n,e)
        for t in [2,3,5]:
            # F=(s^t y-1)^k (((s^t y-1)^e-(-1)^e)/s^t)^q
            # A rotated chart sends s^t y-1 to a root multiple of itself.
            B=(s**t*y-1)
            C=S.cancel((B**e-(-1)**e)/s**t)
            f=S.Poly(B**k*C**q,y)
            assert f.degree()==n and valuation(f.LC())==t*(n-q)
            count+=1
print("Sharp simultaneous regularity tests",count)
# A finite list of necessary conditions, intentionally omitting all
# existence conditions for the global polynomial pair.
seen=0
for e in range(2,7):
    for p in range(e,18,e):
        for q in range(2,13):
            if gcd(p,q)>1:
                continue
            for B in range(e+1,17):
                if q*B%e!=1:
                    continue
                for d in [1,2,5]:
                    lower=B+d*F((p+q)*B-1,p)
                    A=lower.numerator//lower.denominator+1
                    assert F(A,B)>1+d
                    for D in range(e,21,e):
                        for E in range(1,21,e):
                            W=1+d*(1+F(E,D))
                            if p*B*W-p*A<d:
                                continue
                            assert F(E,D)>F(q,p)
                            if F(A,B)<=W-F(d,D):
                                assert E!=1
                            seen+=1
print("Strict weight comparisons in relaxed integer tables",seen)
