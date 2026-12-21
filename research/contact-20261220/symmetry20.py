"""Exact support test in G346 (rational coefficients by default).
Under the normalized Keller assumptions this computes the automorphism order.
For other inputs it tests only the centered diagonal symmetry of one polynomial.
"""
from math import gcd
from functools import reduce
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")


def centered_order(F,x,y):
    """Return d, c and H(X), where the output H uses x as the shifted variable."""
    f=s.Poly(F,y)
    n=f.degree()
    assert n>0
    top=s.Poly(f.nth(n),x)
    D=top.degree()
    if D<=n:
        raise ValueError("Expected deg_x(lc_y) > deg_y")
    c=-top.nth(D-1)/(D*top.LC())
    h=s.cancel((-f.nth(n-1)/(n*top.as_expr())).subs(x,x+c))
    # Clear the common denominator before computing the coefficients.
    num,den=s.fraction(h)
    out=[]
    for j in range(n+1):
        val=sum(f.nth(i).subs(x,x+c)*s.binomial(i,j)*num**(i-j)*den**(n-i)
                for i in range(j,n+1))
        num1,den1=s.fraction(s.cancel(val/den**(n-j)))
        if num1==0:
            continue
        orders=[]
        for g in (num1,den1):
            powers=[a for (a,) in s.Poly(g,x).monoms()]
            k=min(powers)
            orders.append(k)
            out.extend(a-k for a in powers)
        out.append(orders[0]-orders[1]-j)
    d=reduce(gcd,out,0)
    assert d>0 and (D-n)%d==0
    return d,c,h


def test():
    x,y,z=s.symbols("x y z")
    # Synthetic examples, NOT Keller pairs.
    for d in (1,2,3,4,5,6,7,8,9):
        t=x-3
        F=(t**(d+1)*y-t**(d-1))**3+t**d
        order,c,h=centered_order(F,x,y)
        assert order==d and c==3 and h==x**-2
        F0=F.subs(x,x+c)
        changed=F0.subs({x:z*x,y:y/z+h.subs(x,z*x)-h/z}, simultaneous=True)
        diff,den=s.fraction(s.cancel(changed-F0))
        assert s.rem(diff,z**d-1,z)==0 and s.gcd(den,z**d-1,z)==1
        print("test",order,"center",c,"shift",h)
    # A non-monomial denominator. The two centered lower coefficients
    # in x^4 must not be tested as polynomials before cancellation.
    H=1/(1+x**4)
    F=s.cancel(x**10*(1+x**4)**2*(y-H)**2+x**4)
    assert centered_order(F,x,y)==(4,0,H)
    assert centered_order(F+x**6,x,y)==(2,0,H)
    assert centered_order(F+x**7,x,y)==(1,0,H)
    print("non-monomial denominator orders",4,2,1)
    # Additional orbits of poles and nonzero coefficients of odd index.
    H=(1+x)/(1+x**3)
    F=s.cancel(x**7*(1+x**3)**3*((y-H)**3+1))
    assert centered_order(F,x,y)[0]==1
    print("odd-index test",1)


if __name__=="__main__":
    test()
