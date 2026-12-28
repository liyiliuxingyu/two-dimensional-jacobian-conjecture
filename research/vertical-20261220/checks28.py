"""Symbolic identities for the new plane and the cubic elimination."""
import sympy as S
from math import gcd


def arithmetic():
    tried = allow = nonzero = 0
    for r in range(1, 650):
        K = 3*r+1
        for R in S.divisors(K):
            tried += 1
            A = (R*R+R+1)*K//R
            B = R*K
            assert R*A == (R+1)*B+K
            shift = A*(R*r+1)-B*(S.Rational(A, 3)+1)
            assert 3*shift == A*(3-R)-3*B
            assert (shift>0) == (R == 1)
            if R == 1:
                assert shift==K and A//shift == 3
                allow += 1
        for k in range(1,r+1):
            C=K-3*k
            g=gcd(k,K)
            assert (K//g-C//g)==3*(k//g)
            assert C-1==3*(r-k)
            assert (C//g==1) == (K%C == 0 and k%C == 0)
            if C==g and C!=1:
                assert K>=16
                nonzero += 1
    print("G552--557 pole orders, R=1 survivors, C>1 arithmetic survivors",tried,allow,nonzero)


def chart():
    s,z,w,t,b,c,h,x,y,Q,L,u,v = S.symbols("s z w t b c h x y Q L u v")
    jac = lambda a,d,X,Y: S.diff(a,X)*S.diff(d,Y)-S.diff(a,Y)*S.diff(d,X)
    assert S.expand(jac(1/s,s*s*(c+s*z),s,z)+s)==0
    assert S.factor(jac(v/u,u**3,u,v)+3*u)==0
    for r in range(1,14):
        P=b+z**r
        H=s+P
        W=H**3*z+c*H**2+c*b*H
        assert S.cancel(jac(W,1/H,s,z)-H)==0
        assert S.cancel(W/H**3-c/H-c*b/H**2-z)==0
        z0=x**3*y-c*x
        H0=1/x+b+z0**r
        # Only coefficients through order 2 of 1 + x P(z0) are needed.
        P0=b-c*x if r==1 else b
        V0=(1+x*P0)**3*(x*x*y-c)+c*(1+x*P0)**2+c*b*x*(1+x*P0)
        assert S.Poly(V0,x).nth(0)==0 and S.Poly(V0,x).nth(1)==0
        assert S.Poly(V0,x).nth(2).diff(y)==1
        assert S.expand(x*H0-1-x*(b+z0**r)) == 0
    print("G556--559 coordinate changes and low coefficients",13)


def cubic():
    w,Q,b,L = S.symbols("w Q b L")
    A,B,F,C,D=[S.Function(s)(w) for s in "ABFCD"]
    U=w*Q**2+2*B*Q+F
    V=w*Q**3+A*Q**2+C*Q+D
    rhs=w*Q**4-b*Q**3-Q**2+b*Q-1
    det = lambda U,V,y: S.expand(U.diff(w)*V.diff(y)-U.diff(y)*V.diff(w))
    J=det(U,V,Q)
    assert S.expand(J.coeff(Q,3) - (2*A+6*w*B.diff(w)-2*w*A.diff(w)-2*B)) == 0
    assert S.expand(J.coeff(Q,2) - (C+4*A*B.diff(w)+3*w*F.diff(w)-2*w*C.diff(w)-2*B*A.diff(w))) == 0
    uc,vc,rc=[S.expand(p.subs(Q,L-B/w)) for p in (U,V,rhs)]
    assert S.expand(det(uc,vc,L)-J.subs(Q,L-B/w))==0
    T=3*B**2-2*A*B+w*C
    assert S.expand(vc.coeff(L,1)*w-T)==0
    error=S.expand(det(uc,vc,L)-rc)
    res=error.coeff(L,2)*w*T-3*w**3*error.coeff(L,0)
    prior=3*T*T-w*S.diff(T*T,w)-(6*B*B+3*b*B-w)*T+3*(B**4+b*B**3-w*B*B-b*w*w*B-w**3)
    assert S.expand(res-prior)==0
    print("G560 determinant, translated coefficients and elimination checked")
    u,v,a,H = S.symbols("u v a H")
    B0=u*w**2-b/2
    D0=H*u**2*w**4+v*w**3+a*w**2-w-b**2/4
    eq=S.Poly(3*D0**2-w*S.diff(D0**2,w)-(6*B0**2+3*b*B0-w)*D0+
              3*(B0**4+b*B0**3-w*B0**2-b*w**2*B0-w**3),w)
    for n,term in [(8,(-5*H**2-6*H+3)*u**4),(7,(-8*H-6)*u**2*v)]:
        assert S.expand(eq.nth(n)-term)==0
    assert S.expand(eq.nth(5).subs(v,0)-(5*H+3)*u**2)==0
    pol=S.Poly(-5*H**2-6*H+3,H)
    print("G560c incompatible evaluations",pol.eval(-S.Rational(3,4)),pol.eval(-S.Rational(3,5)))


if __name__ == "__main__":
    arithmetic()
    chart()
    cubic()
