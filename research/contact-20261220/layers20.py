"""Uniform eliminations for G312–314. All coefficients are rational or integral."""
from math import factorial
from pathlib import Path
import sys
import sympy as s
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"square-20261219"))
from late19 import f

if not __debug__:
    raise RuntimeError("Enable assertions")

u,v,w,z,t,k=s.symbols("u v w z t k")
a=f(5,z,[1,v,w])
b=f(6,z,[1,v,w])
U=a.coeff(w,0)
V=a.coeff(w,1)
D=s.cancel(s.resultant(a,b,w)/(-360*(z-2)))


def parts():
    # Independent check against the raw binomial expansion, including u=0.
    g=u*k+v*k**2+w*k**3
    raw=s.expand(sum(g**j*s.prod(z-i for i in range(j))/factorial(j) for j in range(7)))
    for i in (5,6):
        assert not s.expand(raw.coeff(k,i)*factorial(i)-z*(z-1)*f(i,z,[u,v,w]))
    assert s.expand(f(5,z,[0,v,w])-120*v*w)==0
    assert s.expand(f(6,z,[0,v,w])-120*(z-2)*v**3-360*w*w)==0
    assert not s.expand(s.resultant(U,V,v)-14400*(z-2)*(2*z-3)*(3*z-4))
    assert not s.expand(b.subs(w,-U/V)*V**2+360*(z-2)*D).cancel()
    assert D.coeff(v,5)==-4800
    print("G312 Wronskian primary degree",s.degree(D,v))
    print("G312 first resultant",s.factor(s.resultant(U,V,v)))
    assert s.factor(raw.coeff(k,5).subs({v:(2-z)*u**2/2,w:(2-z)*(3-2*z)*u**3/6})
                    +z*(z-1)*(2-z)*(3-2*z)*(4-3*z)*u**5/120)==0


def signs():
    P=s.cancel(f(6,t,[1,v,w]).subs(w,-U/V)*V**2)
    P5=s.cancel(f(5,t,[1,v,w]).subs(w,-U/V)*V)
    Q=s.resultant(P,D,v)
    E=s.cancel(Q/(1711891286065152000000000000000*(z-t)**5*(z-2)**2*
                  (2*z-3)**4*(3*z-4)**4))
    E=s.Poly(E,z,t,domain=s.ZZ)
    assert E.total_degree()==15 and E.coeff_monomial(t**15)==-40
    h,l=s.symbols("h l")
    r=h+l+1
    q=3*r+1
    p=4*r+1
    for j in (h+1,r+h+1):
        # Homogenize first, then substitute linear polynomials.
        a1=s.Poly(p,h,l)
        b1=s.Poly(p+q-j,h,l)
        c1=s.Poly(q,h,l)
        G=sum((c*a1**i*b1**j1*c1**(15-i-j1) for (i,j1),c in E.terms()),
              s.Poly(0,h,l))
        assert all(c<0 for c in G.coeffs()) and G.TC()<0
        print("G313 r=h+l+1 j",j,"negative coefficients",len(G.terms()),"constant",G.TC())

    Q1=s.resultant(D,(P-(4-3*z)*V*P5).subs(t,2*z-1),v)
    Q2=s.resultant(D,s.resultant(s.cancel(P5/(t-z)),
                                s.cancel((P-P.subs(t,z))/(t-z)),t),v)
    for lbl,R,expected in [
        ("Delta",Q1,set()),
        ("late pair",Q2,{s.Rational(9,7)})]:
        assert R!=0
        roots=s.polys.polytools.ground_roots(R,z)
        selected={a for a in roots if 5<=4*a and 3*a<4}
        assert selected==expected
        print("G314",lbl,"degree",s.degree(R,z),"rational roots",sorted(roots),
              "in range",sorted(selected))
    # For z=9/7 and 2r+2<=j<q, r=2 and j=6, t=10/7.
    P0=lambda g:s.Poly(g.subs({z:s.Rational(9,7),t:s.Rational(10,7)}),v,domain=s.QQ)
    assert P0(D).gcd(P0(P5)).gcd(P0(P)).degree()==0
    print("G314 exceptional leading ratio 9/7, j=6: gcd degree 0")


def identity():
    # k^6 Wronskian and forcing delta*k^4.
    q,p,d,H,Hp,B,Bp,A,Ap=s.symbols("q p d H Hp B Bp A Ap")
    dl=s.Symbol("dl")
    x=p*A*(Hp+dl*k**4/d)-d*Ap*H
    y=q*B*(Hp+dl*k**4/d)-d*Bp*H
    W=q*B*Ap-p*A*Bp
    assert s.cancel(q*B*x-p*A*y+d*H*W)==0
    assert s.cancel(Ap*y-Bp*x-(Hp+dl*k**4/d)*W)==0
    r=s.Symbol("r")
    q=3*r+1
    d=5*r+1
    G5,G6,c=s.symbols("G5 G6 c")
    h5=c*G5-dl/(5*d)
    h6=c*G6-dl*u/(30*q)
    assert s.cancel((5*q-3*d)*h5+(q/d-1)*dl-2*(c*G5-dl/5))==0
    assert s.cancel(6*q*h6-u*(c*G5-dl/5)-c*(6*q*G6-u*G5))==0
    # Independent comparison of the top two L rows in the full determinant.
    L=s.Symbol("L")
    xs=s.symbols("x:4")+(w,)
    ys=s.symbols("y:3")+(w,)
    xp=s.symbols("a:4")+(1,)
    yp=s.symbols("b:3")+(1,)
    pol=lambda row:sum(h*L**i for i,h in enumerate(row))
    J=(pol(xs).diff(L)*pol(yp)-pol(xp)*pol(ys).diff(L)).expand()
    assert not s.expand(J.coeff(L,6)-w)
    assert not s.expand(J.coeff(L,5)-3*xs[3]-4*w*yp[2]+2*ys[2]+3*w*xp[3])
    print("G312–314 determinant, inhomogeneous kernel and forcing identities checked")


if __name__=="__main__":
    parts()
    signs()
    identity()
