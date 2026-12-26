"""Exact algebraic checks on (673)-(674), including the delicate endpoint."""
from sympy import (symbols, binomial, diff, cancel, expand, Poly, gcd,
                   factor, QQ)
x, s, z, r, T = symbols("x s z r T")
tests=0
for h in range(1,10):
    for k in range(4):
        # Degree two function x+1/x with nonzero simple-pole residues.
        for g in (3, -2):
            f=x+1/x-g
            assert cancel(x**(-k-1)*(x-r)**(2*k+2)/f**(k+1) -
                          (x-r)**(2*k+2)/(x**2-g*x+1)**(k+1))==0
            assert factor((x**2-g*x+1).subs(x,0))==1
        for p in range(1,(h+1)//2):
            # Odd case rho=-1. Integrate directly in z, then differentiate.
            d=sum(h*binomial(k,j)*4**(k-j)*z**(p+h*j)/(p+h*j) for j in range(k+1))
            D=expand(diff(d,z))
            assert expand(D-h*z**(p-1)*(z**h+4)**k)==0
            # The ratio W/z**(p+h*k) as a rational function of x.
            ratio=cancel(D*z*(x+1)/(h*(x-1)*z**(p+h*k)))
            rel=z**h*x-(x-1)**2
            num=cancel(ratio-((x+1)/(x-1))**(2*k+1)).as_numer_denom()[0]
            assert Poly(num,z,domain=QQ.frac_field(x)).rem(Poly(rel,z,domain=QQ.frac_field(x))).is_zero
            tests+=1
print("Invariant odd-case polynomial primitives:",tests)
for n in range(1,14,2):
    # alpha=1/2, x=s^2, z=s-1/s. Deck involution sends s to -1/s.
    d=sum(2*binomial(n,j)*(-r)**(n-j)*s**(2*j-n)/(2*j-n) for j in range(n+1))
    assert cancel(s*diff(d,s)/2-(s**2-r)**n/s**n)==0
    other=d.subs(s,-1/s)
    assert cancel((d-other).subs(r,-1))==0
    # Cancellation of both leading Laurent coefficients for every r^n=-1.
    diffnum=Poly(expand(cancel((d-other)*s**n)),s)
    assert Poly(diffnum.nth(2*n),r).rem(Poly(r**n+1,r)).is_zero
    assert Poly(diffnum.nth(0),r).rem(Poly(r**n+1,r)).is_zero
    # Check exactly which roots give the same endpoint values.
    gap=expand(d.subs(s,1)-d.subs(s,-1))
    common=gcd(Poly(gap,r,domain=QQ),Poly(r**n+1,r,domain=QQ)).monic()
    assert common.as_expr()==r+1
    if n==3:
        print("Endpoint gap for n=3 modulo r^2-r+1:",
              Poly(gap,r,domain=QQ).rem(Poly(r**2-r+1,r,domain=QQ)).as_expr())
print("Half-order endpoint cases n=1,3,5,7,9,11,13: gcd=r+1.")
# G681, upper bound in the split degree-two case.
for h in (2,4,6,8):
    L=(T-1)**2*z**h-(2*T+3)**2
    U=Poly(L,T)
    assert expand(U.discriminant()-100*z**h)==0
print("Split leading quadratics tested for h=2,4,6,8.")
