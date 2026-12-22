"""G512--515: exact checks in local coordinates and integer parameter tests."""
from fractions import Fraction
from math import gcd
from sympy import symbols, Poly, QQ, expand, diff, cancel, prod

u,v,w,s=symbols("u v w s")


def order(f,parameter=u):
    return min(j for (j,),c in Poly(f,parameter).terms() if c)


def check_order():
    count=0
    for k in range(1,13):
        for j in range(1,6):
            h=u**k*(v**j+2+u*v**(j+1))
            # P=c+u, Q=v and dP wedge dQ=du wedge dv
            assert order(h)==k==order(diff(h,v))
            assert expand(diff(h,v)).coeff(u,k)==diff(expand(h).coeff(u,k),v)
            fake=u**k*(3+u**j*v)
            assert order(fake)==k and order(diff(fake,v))==k+j
            count+=1
    print("multiplicity and constant-coefficient controls",count)


def at_terminal():
    # A simple pole chart with normalized variable z^2=1+(s-c)t^2.
    # The auxiliary expansion may include a base-independent term of negative order.
    t=symbols("t")
    count=0
    for a in (2,3,5):
        for d in range(1,a):
            for power in range(1,8):
                for k in range(1,7):
                    z=(1+s*t**a)**QQ.to_sympy(QQ(1,2))
                    val=t**(-13)+t**(-d)*(z**power+3*z)
                    c=cancel(diff(val,s,k).subs(s,0))
                    if c!=0:
                        assert order(c,t)>=a*k-d>0
                    count+=1
    print("scaled terminal derivatives",count)


def pole_check():
    count=0
    for m in range(1,8):
        for b in (-2,0,3):
            numerator=1+s+(w-b)**(m+2)+s*(w-b)
            R=numerator/(w-b)**m
            derivative=cancel(diff(R,w))
            n,d=derivative.as_numer_denom()
            assert order(d.subs(w,b+u))==m+1 and order(n.subs(w,b+u))==0
            assert cancel(derivative.subs(w,b+u)).expand().coeff(u,-1)==0
            count+=1
    for k in range(1,8):
        roots=list(range(k))
        for r in roots:
            g=prod(w-i for i in roots)
            assert diff(g,w).subs(w,r)!=0
    print("rational pole derivatives",count,"simple denominator roots",sum(range(1,8)))


def count_bound():
    # Recompute (515b) through two different rearrangements.
    cases=0
    for q in range(2,9):
        for p in range(q+1,4*q+1):
            if gcd(q,p)!=1:
                continue
            for B in range(3,14):
                for A in range(B+1,5*B):
                    S=p+q
                    upper=Fraction(A*(B-2)-(B-1),A*(S*(B-1)-1))
                    assert 0 < upper < Fraction(1,S)
                    assert 1==upper+(B-1)*(1-S*upper-Fraction(1,A))
                    for h in range(1,4):
                        assert (Fraction(2*h,q*A)<=upper)==(2*h*(S*(B-1)-1)<=q*(A*(B-2)-(B-1)))
                        cases+=1
    print("arithmetic equivalences",cases)


if __name__=="__main__":
    check_order()
    at_terminal()
    pole_check()
    count_bound()
