"""G608--609. Exact tests for arbitrary root sets; none is a Keller example."""
from sympy import Poly, Symbol, symbols, diff, cancel, expand, div, degree
x,y,z,Z,u,w,Q,f= symbols("x y z Z u w Q f")
def jac(F,G,X,Y):
    return diff(F,X)*diff(G,Y)-diff(F,Y)*diff(G,X)

def polynomial(p,X,Y):
    return Poly(cancel(p),X,Y,domain="QQ").as_expr()

def case(D,P):
    # D is a polynomial in z, P is a polynomial in Z.
    D0=D.subs(z,0)
    assert D0!=0 and P.subs(Z,0)==0
    b=-D0*diff(P,Z).subs(Z,0)
    Df=D.subs(z,f)
    H=D.subs(z,f-P.subs(Z,Q*Df))
    J=polynomial(H/Df,f,Q)
    assert expand(J*Df-H)==0
    Jw=polynomial(J.subs(f,w*Q**2-b*Q),w,Q)
    assert Jw.subs(Q,0)==1
    # Source change and its determinant, before composing in the two charts.
    zx=x*x*y
    Zx=x*D.subs(z,zx)
    fx=zx+P.subs(Z,Zx)
    T=polynomial(D.subs(z,fx)/D.subs(z,zx),x,y)
    assert T.subs(x,0)==1
    wx=polynomial(T*(fx*T+b*x)/x**2,x,y)
    assert expand(x*x*wx-fx*T*T-b*x*T)==0
    assert expand(jac(fx,Zx,x,y)+x*x*D.subs(z,zx))==0
    fq=w*Q**2-b*Q
    Zq=Q*D.subs(z,fq)
    assert expand(jac(fq,Zq,w,Q)-Q**2*D.subs(z,fq))==0
    # Resolve only the poles of Q. Negative Q-powers become D(f)/Z.
    ww=f*u**2+b*u
    U=f+2*(f*u+b)*(1-ww)+ww+ww**2
    us=expand(U.subs(u,Df/Z))
    for fac,mult in Poly(Df,f).factor_list()[1]:
        c=-fac.nth(0)/fac.nth(1)
        assert fac.degree()==1
        assert expand(us.subs(f,c)-c-2*b)==0
        assert degree(expand(Z*diff(us,f).subs(f,c)),Z)==1
        assert expand(Z*diff(us,f).subs(f,c)).coeff(Z,1)==1
    # Divisibility test on the two generators f, S and on an obstruction Q.
    for e in (1,2,3):
        assert div(Df**e,Df**e,f)[1]==0
        assert div(1,Df**e,f)[1]!=0
    print("degrees D,P,Jw(Q),T(y),w(y)",degree(D,z),degree(P,Z),
          degree(Jw,Q),degree(T,y),degree(wx,y),"b",b)

for D,P in (((z-1),Z),((z-1)**2,Z**2),
            ((z-1)*(z+2),Z),((z-1)*(z+2),Z+Z**2),
            ((z-2)**2*(z+1),2*Z),((z-1)*(z-2)*(z+1),Z)):
    case(D,P)

for a in (1,2,3):
    X=f-1
    D=X**a
    T=Q*D
    R=1+T
    assert expand((X-T*R)**a-D*(1-Q*X**(a-1)*R)**a)==0
print("power specializations OK")
