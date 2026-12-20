"""G136e. Formal squaring directly in reciprocal charts, characteristic zero."""
import sympy as sp
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def leading():
    x,A,B,U,W=sp.symbols("x A B U W")
    L=1+(A+B-1)*x-A*x**2
    M=1+(U+W-1)*x-U*x**2
    P=sp.Poly(L**3-(1-x)*M**2,x)
    sub={U:-3*((A+B)**2-4*A)/8, W:3*((A+B)**2+4*B)/8}
    assert sp.expand(P.nth(1)+2*(U+W)-3*(A+B))==0
    assert sp.expand(P.nth(2).subs(W,3*(A+B)/2-U)-2*(U-sub[U]))==0
    f,g=[sp.expand(P.nth(i).subs(sub)) for i in (3,4)]
    phi=16*B**2+24*B+45
    assert sp.expand(sp.resultant(f,g,A)-27*B**4*phi/262144)==0
    linear=sp.subresultants(f,g,A)[-2]
    assert sp.degree(linear,A)==1 and sp.gcd(linear.diff(A),phi)==1
    new={A:B+sp.Rational(3,2)}
    for test in [linear,8*sub[U]-12*B-45,8*sub[W]-12*B+27]:
        assert sp.rem(test.subs(new),phi,B)==0
    print("G134b resultant",sp.factor(sp.resultant(f,g,A)))


def clean(p):
    return p.ring.from_dict({m:c for m,c in p.items() if c})


def extract(p,t,r,shift,mul,N):
    # r <- mul t^shift (1+r), divide by t^8. Reuse r for Z-1.
    R=t.ring
    coeff={i:R.zero for i in range(-1,N+1)}
    for (n,j,*e),c in clean(p).items():
        i=n+shift*j-8
        assert i>=-1
        if i<=N:
            coeff[i]+=R.from_dict({(0,0,*e):c*mul**j})*(1+r)**j
    return coeff


def reduce(F,variable,f):
    f=clean(f)
    h=f.diff(variable)
    assert h.is_ground and h
    value=clean(variable-f/h.coeff(1))
    assert value.degree(variable)<=0 and not clean(f.compose(variable,value))
    print("pivot",variable,h.as_expr())
    return {j:clean(p.compose(variable,value)) for j,p in F.items()}


def roots(F,r,N):
    # F_0=r^2, H_0=r. Retain every remainder after division by 2r.
    assert F[0]==r*r and not F[-1]
    H=[r]
    E=[]
    for n in range(1,N+1):
        p=F[n]-sum((H[i]*H[n-i] for i in range(1,n)),r.ring.zero)
        q,low=p.div(2*r)
        assert clean(low).degree(r)<=0
        H.append(clean(q))
        E.append(clean(low))
        assert not clean(F[n]-sum((H[i]*H[n-i] for i in range(n+1)),r.ring.zero)-low)
    return E


def plane():
    K=sp.QQ_I
    R,x,r,a,b,c,d,e,v,w=ring("x r a b c d e v w",K)
    I=K(0,-1)
    h=135*I/16
    g=-1/h
    A,B=K(3)/4+3*I/2,-K(3)/4+3*I/2
    U,W=K(9)/2+9*I/4,-K(9)/2+9*I/4
    # N=x^2(1-x) X/R^3, M=x(1-x)Y/R^2, x=1/Q, r=1/R.
    N=(1-x)*(x*x*(1+a*r+e*r*r)+2*g*x*r*r+g*g*(1-x)*r**4)
    N+=x**3*((1-x)*(A+c*r)*(U/A+v*r)+(B+d*r)*(W/B+w*r))
    M=(1-x)*(x+b*r*x+g*r*r)+x*x*((1-x)*(A+c*r)+B+d*r)
    def dt(p,j):
        return (1-x)*x*p.diff(x)+((j+1)*x-j)*p
    D=(r*N.diff(r)-3*N)*dt(M,1)-dt(N,2)*(r*M.diff(r)-2*M)
    F=extract(D/h,x,r,3,h,7)
    F=reduce(F,a,F[-1].coeff_wrt(r,1))
    F=reduce(F,v,F[0].coeff_wrt(r,1))
    for i,variable in enumerate((b,e,w),1):
        E=roots(F,r,i)
        assert all(not p for p in E[:-1])
        F=reduce(F,variable,E[-1])
    E=roots(F,r,7)
    assert all(not p for p in E[:3])
    eqs=[sp.Poly(p.as_expr(),c.as_expr(),d.as_expr(),domain=K) for p in E[3:]]
    print("degrees", [f.total_degree() for f in eqs])
    assert [f.total_degree() for f in eqs]==[2,3,4,4]
    y=None
    for p,degree in zip(eqs[1:],(6,8,8)):
        H=eqs[0].resultant(p)
        y=H if y is None else y.gcd(H)
        assert H.degree()==degree and (degree!=8 or y.monic().is_one)
        print("resultant degree and gcd", H.degree(),y.degree())
    assert y.monic().is_one



def fiber():
    K=sp.QQ.algebraic_field(sp.sqrt(2))
    R,t,r,p,s,B,C,V,U=ring("t r p s B C V U",K)
    P=1+10*t+27*t*t
    A,M=t**3*(1+t),t**2*(1+4*t)
    q=s+4*p+8*B/9
    Y1=1+p*t+q*t*t+4*B*t**3
    Y0=4*C*t*P/27
    X2=3*t/2+U*t**3+2*B*t**4
    d=20*C/27
    X1=V+(d+C+B*(U-B))*t**3+(B**2+2*C)*t**4
    X0=(C*(U-B)+B*d)*t**3+2*B*C*t**4
    # Solve the two low coefficients simultaneously by a fixed 2 by 2 matrix.
    def interpolate(F,G,H):
        diff=clean((G-H*F).rem(P))
        r0,r1=diff.coeff_wrt(t,0),diff.coeff_wrt(t,1)
        t1=clean((H*t).rem(P))
        t2=clean((H*t*t).rem(P))
        a,b=t1.coeff_wrt(t,0),t2.coeff_wrt(t,0)
        c,e=t1.coeff_wrt(t,1),t2.coeff_wrt(t,1)
        det=a*e-b*c
        assert det and det.is_ground
        X=F+((r0*e-r1*b)*t+(a*r1-c*r0)*t*t)/det.coeff(1)
        assert not clean((H*X-G).rem(P))
        return X

    X0=interpolate(X0,R.zero,R.one)
    X1=interpolate(X1,(M*X2-A*Y1)*Y1,M**2)
    # N=r^3 PX, H=r^2 PY at r=1/z.
    N=A+r*X2+r**2*X1+r**3*X0+r**4*C**2*P**2/729
    H=M+r*Y1+r**2*Y0
    assert clean(N.coeff_wrt(t,4))==(1+B*r+C*r*r)**2
    assert clean(N.coeff_wrt(t,3))==(1+B*r+C*r*r)*(1+(U-B)*r+d*r*r)
    D=(r*N.diff(r)-3*N)*(P*H.diff(t)-P.diff(t)*H)
    D-=(P*N.diff(t)-P.diff(t)*N)*(r*H.diff(r)-2*H)
    F=extract(D/108,t,r,4,-6*K.unit,6)
    F=reduce(F,U,F[0].coeff_wrt(r,1))
    for i,variable in enumerate((V,B,C),1):
        E=roots(F,r,i)
        assert all(not p for p in E[:-1])
        F=reduce(F,variable,E[-1])
    E=roots(F,r,6)
    assert all(not p for p in E[:3])
    vars=p.as_expr(),s.as_expr()
    eqs=[f.as_expr() for f in E[3:]]
    print("degrees",[sp.Poly(f,*vars,domain=K).total_degree() for f in eqs])
    assert [sp.Poly(f,*vars,domain=K).total_degree() for f in eqs]==[4,5,6]
    basis=sp.groebner(eqs,*vars,domain=K)
    assert list(basis)==[1]
    print("G136 original fiber",basis)


if __name__=="__main__":
    leading()
    plane()
    fiber()
