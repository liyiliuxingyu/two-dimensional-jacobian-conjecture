"""G564--570. Exact arithmetic checks, two charts and a quintic elimination."""
import sympy as S
from math import gcd


def tests():
    count = allowed = 0
    for a in range(1,65):
        m=2*a+1
        for n in range(1,31):
            r=a*n-1
            if r<1:
                continue
            K=m*n-2
            assert a*K==m*r+1
            for h in range(1,9):
                R=a*h
                A=K*(R+a+S.Rational(a,R))
                B=R*K
                assert R*A==(R+a)*B+a*K
                shift=A*(R*r+1)-B*(A*a/m+1)
                assert shift==A*(1-S.Rational(R,m))-B
                assert (shift>0)==(h==1)
                if h==1:
                    assert A==m*K and shift==K
                count+=1
            for k in range(1,r+1):
                C=a*K-m*k
                g=gcd(K,k)
                assert C==m*(r-k)+1 and C%g==0
                if C!=g:
                    continue
                assert K//C % m==m-2 and (K//C+2)%m==0
                alpha=(K//C+2)//m
                assert (a*alpha-1)*C==k
                if C>1:
                    assert r>=a*(m-1)-1
                allowed+=1
    print("Pole and compatible edge tests",count,allowed)


def charts():
    x,y,f,w,Q,R,b=S.symbols("x y f w Q R b")
    jac = lambda F,G,X,Y: S.diff(F,X)*S.diff(G,Y)-S.diff(F,Y)*S.diff(G,X)
    for a in range(1,20):
        m=2*a+1
        assert S.cancel(jac(x**(-a),x**(2*a)*(1+x*y),x,y)+a*x**a)==0
        W=f**m*y+f**(2*a)+b*f**a
        q=f**(-a)
        assert S.cancel(jac(W,q,f,y)-a*f**a)==0
        assert S.cancel(W*q**2-b*q-1-f*y)==0
        assert S.cancel(q*(f*y)**a-y**a)==0
        assert S.cancel(q*(f*y)**(a-1)*R-y**(a-1)*R/f)==0
        for k in range(0,21):
            r=a-1+a*k
            assert m*r+1==a*(1+2*(a-1)+m*k)
            assert m*r-2*a*r==r
    print("Uniformizing chart and top coefficient checks",19,19*21)


def quintic():
    w,Q,L,u,g0,g1,g2,h=S.symbols("w Q L u g0 g1 g2 h")
    B=S.Rational(1,2)+u*w**2
    G=w**(-2)/4+g0+g1*w+g2*w**2
    rhs=(w*Q**3+Q**2-Q-1)**2
    H=S.Poly(rhs.subs(Q,L-B/w),L)
    assert S.expand(H.nth(5)-2*w+6*w*B)==0

    def inv(pol,k):
        p=S.Poly(S.expand(pol*w**6),w)
        v=sum(p.nth(i)*w**(i-6)/(k-2*(i-6)) for i in range(p.degree()+1))
        assert S.expand(k*v-2*w*v.diff(w)-pol)==0
        return v
    V=inv(H.nth(4)-5*G*w**2,3)
    W=inv(H.nth(2)-3*G*V,1)
    E=S.Poly(S.expand((H.nth(0)-G*W).subs(g2,h*u**2)*w**5),w)
    A=-3*h**3+9*h**2+15*h+11
    P=-23*h**2+36*h+27
    R=3*h**2-6*h-5
    assert S.expand(E.LC()-A*u**6/11)==0
    assert S.expand(E.nth(E.degree()-1)-5*g1*P*u**4/99)==0
    assert S.expand(E.nth(E.degree()-3).subs(g1,0)-2*R*u**4/5)==0
    print("Three Laurent exponents",E.degree()-5,E.degree()-6,E.degree()-8)
    for poly in (P,R):
        s,t,d=S.gcdex(A,poly,h)
        assert d==1 and S.expand(s*A+t*poly)==1
        print("Bezout coefficients for",poly,":",s,",",t)

if __name__=="__main__":
    tests()
    charts()
    quintic()
