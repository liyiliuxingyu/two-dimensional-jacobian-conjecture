"""Exact local and vertical identities. These examples are not global systems."""
from math import gcd
from fractions import Fraction as F
import sympy as S


def sixth():
    T,Z,t,s=S.symbols("T Z t s")
    U=T**2-Z**3
    V=F(2,3)*T**3-T*Z**3
    assert S.expand(U.diff(T)*V.diff(Z)-V.diff(T)*U.diff(Z))==-3*Z**5
    I=S.groebner((U,V),T,Z,order="grevlex")
    assert {f.LM(order=I.order).exponents for f in I.polys}=={(3,0),(0,3)}
    assert S.expand(3*V.subs(Z**3,T**2-t**2)-2*t**3+(T-t)**2*(T+2*t))==0
    assert S.expand(U.subs({Z:3**S.Rational(1,3)*s**2,T:-2*s**3})-s**6)==0
    assert S.expand(V.subs({Z:3**S.Rational(1,3)*s**2,T:-2*s**3})-F(2,3)*s**9)==0
    W,xi,eta,a,b=S.symbols("W xi eta a b")
    # Norm of W-aT-bZ from the two triangular equations of the whole fiber.
    # 3V = -T^3+3T*xi.
    N=S.resultant(T**3-3*xi*T+3*eta,(W-a*T)**3-b**3*(T**2-xi),T)
    Q,rem=S.div(S.expand(N.subs({xi:t**2,eta:F(2,3)*t**3})),(W-a*t)**6,W)
    assert rem==0 and S.expand(Q-(W+2*a*t)**3+3*b**3*t**2)==0
    print("sixth germ: local degree 9, ordinary degree 3, generic contact",
          S.factor(Q.subs(W,a*t)))


def vertical():
    z,L,w,x,y=S.symbols("z L w x y")
    for a,b,i,j in [(3,2,1,1),(4,3,1,1),(5,3,2,1),(3,5,1,2),(4,2,2,1)]:
        X=w**i*z**a+z**(a-1)+w*z+2
        Y=w**j*z**b+w*z**(b-1)+z+1
        U,V=X.subs(z,L),Y.subs(z,L)
        R=S.resultant(X-x,Y-y,z)
        u=S.cancel((X-U)/(z-L))
        v=S.cancel((Y-V)/(z-L))
        c=S.resultant(u,v,z)
        left=R.diff(y).subs({x:U,y:V})
        ratio=S.cancel(left/(U.diff(L)*c))
        assert ratio in (1,-1)
        assert S.degree(c,L)==(a-1)*(b-1)-gcd(a,b)+1
        print("vertical",a,b,"degree",S.degree(c,L),"sign",ratio)


def thresholds():
    count=0
    for d in range(1,17):
        for n in range(1,65):
            m,N=d*n+2,d*(n+1)+2
            for i in range(1,n+1):
                j=n+1-i
                a,b=m*i,m*j-1
                L=a*b//(n*N)
                assert m*i*j-1-n*L>=n
                assert gcd(a,b)%2==1
                count+=1
    print("integer endpoints",count)
    T=[]
    for e in range(2,8):
        for b in range(2,60):
            for h in range(b+1,2*b+5):
                q=F(e,b+h-1)
                if q>1 and q.denominator<=b and h%b:
                    T.append((e,b,h,q))
    assert all(e>5 for e,b,h,q in T)
    print("first-split spacing > 1 candidates",T)


if __name__=="__main__":
    sixth()
    vertical()
    thresholds()
