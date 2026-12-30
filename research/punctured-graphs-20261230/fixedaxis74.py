"""Reciprocal charts, sign of the volume quotient, and finite axis branches."""
from itertools import product
import sympy as s


def check():
    cases=[(w,t,n,e) for w,t,n,e in product(range(2),range(1,22),range(32),range(1,15))
           if e==t-n+w==3*t-2-2*n]
    assert cases==[(0,1,0,1),(1,2,1,2),(1,3,3,1)]
    print("Finite comparison of the three tuples",cases)
    A,B,z,S=s.symbols("A B z v",nonzero=True)
    Z=1+A**3*B
    for w,t,n,e in cases:
        h=(z+1)**n
        V=z**t+h*A
        Ap=-z**(n-t)*A/V
        assert s.cancel(z**(-t)+h.subs(z,1/z)*Ap-1/V)==0
        assert s.cancel(Ap.xreplace({A:Ap,z:1/z})-A)==0
        Bp=z**(3*(t-n)-1)*V**3*B
        assert s.cancel((1+Ap**3*Bp-1/z).subs(B,(z-1)/A**3))==0
        # Compare the Jacobian in (A,z), then return to (A,B).
        J=s.cancel((A/Ap)**3*s.diff(Ap,A)*(-1/z**2))
        assert s.cancel(J+z**e*V)==0
        fixed=A*(z+1)**w
        assert s.cancel(fixed.xreplace({A:Ap,z:1/z})*J-fixed)==0
        assert Bp.subs(z,Z).subs(A,0)==B
        SS=-z**(2+w)*S-z**(t-n)*h
        assert s.cancel(SS.xreplace({z:1/z,S:SS})-S)==0
        assert s.cancel(-s.diff(SS,S)/z**2-z**w)==0
        for h0 in range(1,16):
            d=2+w
            m=3*h0+1
            lead=(z-1)**h0-z**w*(-z**d)**m*(1/z-1)**h0
            assert s.cancel(lead-(z-1)**h0*(1+z**(w+d*m-h0)))==0
    print("Reciprocal charts, fixed factors and 45 top coefficients")
    for k in range(2,31):
        # V(0,B)=B^k. For V=B^k the k branches above z=1 are finite.
        # V=B^k+A*B^(k+1) has one more branch with B unbounded.
        for i in (0,1):
            V=B**k+i*A*B**(k+1)
            P=s.Poly(s.cancel(V.xreplace({A:1/S,B:(z-1)*S**3})),S)
            assert P.degree()==3*k+2*i
            assert s.cancel(P.LC()/(z-1)**(k+i))==1
            assert s.diff(V,B,k).subs(A,0)==s.factorial(k)
    print("58 finite versus escaping examples")
    for k,j,m in product(range(2,16),range(80),range(30)):
        if (j+m)%2==1:
            assert 3*k*m!=j*k
    print("Parity comparison for the leading Jacobian")
    print("Local identities only; no Keller map assumed.")


if __name__=="__main__":
    check()
