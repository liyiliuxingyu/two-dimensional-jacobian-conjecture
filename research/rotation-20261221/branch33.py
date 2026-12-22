"""G773-784. Independent coefficient and norm models, not Keller maps."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import sympy as sp


def extremal_terms(P,x,z):
    # x=1/f so the maximal exponent is minus the f-order.
    d=sp.Poly(P,x).degree()
    a=sp.Poly(P,x).nth(d)
    return -d, sp.Poly(a,z).degree(),a


def model():
    X,U,R,x,z=sp.symbols("X U R x z")
    n=6
    k=4
    S=5
    J=z*(z-1)**2
    G=J**2
    L=3*z*(1-z)
    K=z*(z-1)**3
    M=2*z*(1-z)
    for g,f,h in [(G,L,3),(K,M,2)]:
        assert sp.expand(h*g*(f.diff(z)-1)-f*g.diff(z))==0
    # Y^12=U, X=Y^3. The critical exponent j=3 is present.
    H=X**10+2*X
    P=sp.resultant(X**4-U,R-H,X)
    T=F(30+30+3,6)
    a=-2
    b=-1
    rho=6
    r=2
    assert r==rho-k*(b-a)
    u=(x**3*J)**4
    v=H.subs(X,x**3*J)+x**2*L
    e,m,c=extremal_terms(P.subs({U:u,R:v}),x,z)
    assert e==a-rho*T and m==2+n*T
    assert sp.cancel(c/(L*J**21)).is_number
    u=x**4*K**2
    v=x**10*K**5+x*M
    e1,m1,c1=extremal_terms(P.subs({U:u,R:v}),x,z)
    assert e1==b-r*T and m1==1+k*T
    assert sp.expand(M**2-4*K-4*z*(z-1)**2)==0
    assert sp.cancel(c1/(K**10*(M**2-4*K))).is_number
    assert e1-m1*(b-a)==e
    print("with index 3: parent and child orders, degrees",e,m,e1,m1)
    # Delete index 3. The product now has only two distinct factors.
    P0=sp.resultant(X**2-U,R-X**5,X)
    e0,m0,_=extremal_terms(P0.subs({U:u,R:v}),x,z)
    assert e0==b-r*S and m0==2+k*S and m0>1+k*S
    print("without index 3: child degree",m0,"exceeds bound",1+k*S)


def support():
    c=0
    for k in range(1,10):
        for s,t in combinations(range(-9,0),2):
            for r in range(1,13):
                rho=r+k*(t-s)
                for a in range(1,6):
                    T=F(a,k)
                    base=s-T*rho
                    m=1+k*T
                    child=t-T*r
                    assert child-m*(t-s)==base
                    # Model arbitrary nonnegative slack at the upper endpoint.
                    for u in range(4):
                        b=child-u
                        D=(b-base)//(t-s)
                        assert b-D*(t-s)>=base>b-(D+1)*(t-s)
                        assert D<=m
                        if k*(-t)>r:
                            assert -k*b/r>D
                        c+=1
    print("endpoint inequalities",c)


def caps():
    stops=edges=0
    for n in range(3,97):
        for D in range(2,n+1):
            if n%D:
                continue
            for e in range(2,n):
                if D*e%n:
                    continue
                for k in range(1,n):
                    if k*e<n:
                        assert k*(e-1)<(D-1)*(n-k*e)
                        assert k*(e-1)<=(n-2)*(n-k*e)
                        stops+=1
                    elif k*e>n:
                        m=gcd(k,D)
                        if m<=1:
                            continue
                        for d in sp.divisors(m):
                            if 1<d<D:
                                assert (k*e-n)*D>=n*d
                                assert k*(e-1)*d<(k*e-n)*(d+D)
                                edges+=1
    print("direct cap tests",stops,"strict divisor steps",edges)


if __name__=="__main__":
    model()
    support()
    caps()
