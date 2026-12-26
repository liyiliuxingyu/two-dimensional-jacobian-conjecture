"""G498--511: exact polynomial models of local projections, not Keller pairs."""
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from math import gcd
from fractions import Fraction as F

R,z=ring("z",QQ)


def examples():
    # e_a=2, e_b=1/2, separation d=9/20; p=3 q=2.
    # t=s^20, m_a=1, m_b=29. After moving to x=s^40 z, put w=s^31 z-1.
    # U=t^(-2*(2+29*d)) (x^2-s^80)((x-s^9)^58-s^580)
    # V=t^(-3*(2+29*d)) (x^3+2s^120)((x-s^9)^87+s^300 (x-s^9)^57)
    # In this chart U=(z^2-1)(w^58-s^58), V=(z^3+2)(w^87+s^30 w^57).
    # The exact Euclidean quotient of V/U is checked at many s.
    # w^87+w^57*s^30 = w^29*(w^58-s^58) + w^57*s^30+w^29*s^58.
    # Divide (z^3+2)/(z^2-1) into z+(z+2)/(z^2-1).
    # The quotient of z*(w^57*s^30+w^29*s^58)/(w^58-s^58) is 1/s.
    for den in (2,3,5,7):
        s=QQ(1,den)
        w=s**31*z-1
        u=(z**2-1)*(w**58-s**58)
        v=(z**3+2)*(w**87+s**30*w**57)
        h=v//u
        expected=z*w**29+QQ.one/s+((z+2)*w**29)//(z**2-1)
        assert h==expected
        assert (z+2)*w**29% (z**2-1) != R.zero
        assert h.degree()==30
        print("two clusters 1/s",den,"quotient degree",h.degree())
    # Last quotient vanishes at s=0. Thus the divergent constant is real.
    # At s=0 the local quotient of -(z^3+2)/(z^2-1) is -z.
    assert (-(z**3+2))//(z**2-1)==-z
    print("constant pole 1/s, centered limit -z")


def exact_poles():
    # Genuine weighted differential identities on the terminal polynomials only.
    # q m=n, p m=1+n*l; here m=1. Choose Phi=z^q+1.
    # For p=q*l-1 the last included z power is q-1, so only q=2 gives a constant.
    tests=0
    for q in range(2,8):
        for l in range(2,6):
            p=q*l-1
            phi=z**q+1
            psi=R.zero
            c=QQ.one
            for i in range(l):
                psi+=c*z**(p-q*i)
                c*=QQ(p-i*q,q*(i+1))
            wr=q*phi*psi.diff(z)-p*psi*phi.diff(z)
            if q==2:
                assert wr and wr.degree()==0
                tests+=1
            else:
                assert wr.degree()==q-2
    print("constant Wronskians",tests,"positive-degree controls",20)


def maximum_tests():
    cases=early=later=0
    for q in range(2,10):
        for p in range(q+1,4*q+1):
            if gcd(p,q)>1:
                continue
            S=p+q
            for B in range(3,18):
                for C in range(1,(B-1)//2+1):
                    for A in (B+1,B+4,3*B+1):
                        for j in range(p//q+1):
                            theta=F(p-(j+1)*q,S)
                            for h in (0,1,2,B-1,q*B-1):
                                def strict(m):
                                    return max(0,(m.numerator-1)//m.denominator)
                                a=strict(h*A+theta*(A-1))
                                b=strict(h+(h+theta)*F(A-B,C))
                                f=max(0,(h-1)*A)
                                assert max(b,f)<=a
                                if h==0 and (p-(j+1)*q)*(A-B)<=S*C:
                                    assert b==0
                                cases+=1
                    if B-C<=S-1:
                        assert B-C<=S*C-1
                        early+=1
                        for m in range(1,B-C+1):
                            assert B-C-m<S*m-1
                            later+=1
    print("pole table comparisons",cases,"early",early,"late",later)


def counts():
    n=0
    for q in range(2,11):
        for p in range(q+1,5*q):
            if gcd(p,q)!=1:
                continue
            for m in range(1,40):
                for h in range(m+1):
                    # h losses on Phi, at most m-h on Psi.
                    a= q*m-h
                    b= p*m-(m-h)
                    assert a+b==(q+p-1)*m
                    assert a>0 and b>0
                    n+=1
    print("joint terminal counts",n)


if __name__=="__main__":
    examples()
    exact_poles()
    maximum_tests()
    counts()
