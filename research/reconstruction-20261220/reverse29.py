"""G573--580: exact tests, including unequal inputs with a known defect.

These are tests of identities, not a search certificate.
"""
import sympy as S
from sympy import Rational as Rat

w,Q,L,x,y,t,z,xi,eta,u=S.symbols("w Q L x y t z xi eta u")
def jac(A,B,x,y):
    return S.diff(A,x)*S.diff(B,y)-S.diff(A,y)*S.diff(B,x)

def div(A,n):
    return S.div(A,w**n,w)

def strip(A,n):
    q,r=div(A,n)
    assert S.expand(r)==0
    return q

def coverage():
    R,ff=S.symbols("R f")
    for a in range(1,31):
        m=2*a+1
        X=xi**(-a)
        Y=xi**(2*a)*(1+xi*eta)
        assert S.cancel(jac(X,Y,xi,eta)+a*xi**a)==0
        W=ff**m*eta+ff**(2*a)+R*ff**a
        T=ff**(-a)
        assert S.cancel(jac(W,T,ff,eta)-a*ff**a)==0
        assert S.expand(W*T**2-R*T-1-ff*eta)==0
        assert S.cancel(T*(ff*eta)**(a-1)*R-eta**(a-1)*R/ff)==0
        assert S.cancel(T*(ff*eta)**a-eta**a)==0
        assert (-1)**(a+1)*(-1)**a==-1
    print("Covering chart tests",30)

def build(c,B,D):
    b=-2*c
    theta=lambda P:w*P.diff(w)
    E=S.expand(3*D**2-theta(D**2)-(6*B**2+3*b*B-w)*D+
               3*(B**4+b*B**3-w*B**2-b*w**2*B-w**3))
    E3=strip(E,3)
    Fp=strip(6*B**2+3*b*B-w-3*D+2*theta(D)+
             3*(2*w*B*B.diff(w)-B**2),2)/3
    F=S.integrate(Fp,w)
    A=2*c+sum(Rat(3*i-1,i-1)*B.coeff(w,i)*w**i
              for i in range(2,S.degree(B,w)+1))
    C=strip(D-3*B**2+2*A*B,1)
    I=strip(B.diff(w)*C+A*Fp-B*C.diff(w)-b/2,1)
    D1=S.integrate(I,w)
    U=w*Q**2+2*B*Q+F
    V=w*Q**3+A*Q**2+C*Q+D1
    J=w*Q**4-b*Q**3-Q**2+b*Q-1
    assert S.expand(jac(U,V,w,Q)-J+E3/3)==0
    assert S.expand(V.subs(Q,L-B/w)).coeff(L,1)==S.expand(D/w)
    return U,V,J,E3,F,A,C,D1

def reconstruct():
    c,b2,b3,d3,d4=S.symbols("c b2 b3 d3 d4")
    B=c+b2*w**2+b3*w**3
    D=-c**2-w+3*w**2+d3*w**3+d4*w**4
    U,V,J,E3,F,A,C,D1=build(c,B,D)
    assert E3!=0
    h=1+x*(x**3*y-x-2*c)
    W=h*(h*y+1-x**2*y)+2*c*(x**3*y-x-2*c)
    assert S.expand(h*W-((h/x)**3*(x**3*y-x)+(h/x)**2-2*c*h/x))==0
    assert S.expand(jac(h*W,x/h,x,y).cancel()+h)==0
    assert S.cancel(-h*J.subs({w:h*W,Q:x/h})-1)==0
    print("Direct Q coefficients, general cubic and quartic parameters passed")

def source():
    count=0
    for c in (S.Integer(0),Rat(3,2),S.Integer(-2)):
        b=-2*c
        B=c+2*w**2
        D=-c**2-w+3*w**2
        U,V,J,E3,F,A,C,D1=build(c,B,D)
        zz=x**3*y-x
        h=1+x*(zz+b)
        W=h*(h*y+1-x**2*y)-b*(zz+b)
        W0=h*W
        at=lambda P:P.subs(w,W0)
        S1=h*(x**2*y-1)+1+2*x*W*at(strip(B-c,1))+at(F)
        S2=zz+(x*W)**2*at(strip(A+b,2))+x*W*at(strip(C+1,1))+at(D1)
        P=lambda p:S.Poly(p,x,y,domain=S.QQ)
        p,q=P(S1),P(S2)
        defect=p.diff(x)*q.diff(y)-p.diff(y)*q.diff(x)-P(1)
        assert defect==P(h*at(E3)/3) and not defect.is_zero
        count+=1
    print("Nonvanishing defect in original plane coordinates",count)

if __name__=="__main__":
    coverage()
    reconstruct()
    source()
