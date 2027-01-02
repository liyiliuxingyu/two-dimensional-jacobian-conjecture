"""Exact scalar checks for the reduction argument. No lifting by sampling."""
from math import gcd
import sympy as S

def identities():
    p,w,a,l,n,u,v,f,g,F,G=S.symbols("p w a ell n u v f g F G")
    V=u*f*(g+n*p*G)-v*(f+n*p*F)*g
    assert S.expand((V-n*(f*g+p*(u*f*G-v*F*g))).subs(n,u-v))==0
    r=p-1
    A=p**3*(r**3+S.Rational(3,2)*l*r)
    D=p**2*(r**2+l)
    H=lambda a,d:3*a*S.diff(d,p)-2*S.diff(a,p)*d
    assert S.expand(H(A,D)+3*l*l*p**5)==0
    Ad=S.cancel(a**6*A.subs(p,p/a))
    Dd=S.cancel(a**4*D.subs(p,p/a))
    assert S.expand(Dd).coeff(p,3)==-2*a
    assert S.expand(H(Ad,Dd)+3*l*l*p**5*a**4)==0
    print("resonant counterexample",S.factor(H(Ad,Dd)))
    trials=0
    for i,j in [(3,2),(4,3),(5,2),(7,4)]:
        x=1+2*p+p**i
        y=2-p+p**j
        R=y**i-x**j
        assert S.expand(x*R.diff(p)-j*x.diff(p)*R-
                        y**(i-1)*(i*x*y.diff(p)-j*x.diff(p)*y))==0
        trials+=1
    print("difference differential samples",trials)

def degree_bounds():
    cnt=cnt2=0
    for e in range(1,9):
        for u in range(3,33):
            for v in range(2,u):
                if gcd(u,v)!=1:continue
                m=u*v
                eta=(u-1)*(v-1)
                bound=e*m-v
                assert 1<=bound
                for b in range(1,min(u+v,e*(u+v)-1)):
                    j=e*m-e*(u+v)+b+1
                    assert j+e*u-1==b+e*v*(u-1)
                    assert j==e*(eta-1)+b+1
                    assert j<e*m
                    for s in range(1,e):
                        assert m*s<bound and j-m*s<bound
                        assert 1+b<=s*(u+v)
                        t=s*(eta-1)+b+1
                        assert s+t-1==s*eta+b
                        assert t<=s*m
                        cnt2+=1
                    cnt+=1
    print("linear bounds and local order samples",cnt,cnt2)
    for k in range(3,33):
        for a0 in range(31):
            mu=3*k-1
            n=1+3*a0
            u=k+mu*a0
            v=k-1+(mu-3)*a0
            assert gcd(u,v)==1 and u-v==n
            assert n*mu==3*u-1 and n*(mu-3)==3*v-1
            assert 3*u*v-v==n*mu*v
            assert 3*(u+v)-2==n*(2*mu-3)
            if a0:assert n>=4 and v*mu>n
    for k,a0,prime in [(4,0,37),(3,1,59)]:
        mu=3*k-1
        n=1+3*a0
        u=k+mu*a0
        v=k-1+(mu-3)*a0
        assert S.isprime(prime) and prime>mu*v and n%prime
        print("k a0 u v n bound prime",k,a0,u,v,n,mu*v,prime)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    identities()
    degree_bounds()
    print("PASS - identities and finite bounds, valuation argument in text")
