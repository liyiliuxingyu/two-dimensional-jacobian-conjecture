"""Two finite poles. Compare a raw derivative norm with critical elimination.

The formal rational families below need not come from plane involutions.
"""
from sympy import Rational, symbols, Poly, expand, resultant, cancel, diff
if not __debug__:
    raise RuntimeError("Enable assertions")

A,z,v=symbols("A z v")
def test(r,s,j,k,H,u,w):
    p,Q=r*j,s*k
    assert Q>=2 and p>=2 and H>j and H>=k
    h0=z**(H-j)*(z-u)**j
    h1=z**(H-k)*(z-w)**k
    R=expand((1-A)*h0+A*h1+A**(Q-1)*(A-1))
    E=expand(A**p*(A-1)**Q)
    D=expand(A**r*(A-1)**s)
    F=expand(R-v*E)
    d=p+Q
    top=d-(r+s-2)
    # On F=0, D*d(R/E)/dA = D*F'/E. No factorization of T is used.
    def norm(G):
        return resultant(F,expand(G),A)/(-v)**Poly(G,A).degree()
    N=cancel(norm(D*diff(F,A))/norm(E))
    T=expand(A*(A-1)*diff(R,A)-(p*(A-1)+Q*A)*R)
    assert Poly(T,A).LC()==-p
    assert expand(T.subs(A,0)-p*h0)==0 and expand(T.subs(A,1)+Q*h1)==0
    crit=cancel(resultant(T,-F,A)/resultant(T,E,A))
    fac=h0**(r-1)*h1**(s-1)
    model=fac*v**(top-Q-1)*crit
    ratio=cancel(N/model)
    assert ratio.is_Rational and ratio!=0
    K=Poly(cancel(N/(ratio*v**(top-Q-1))),v)
    assert K.degree()==Q+1 and cancel(K.LC()-fac)==0
    assert Poly(K.LC(),z).terms()[-1][0][0]==(r-1)*(H-j)+(s-1)*(H-k)
    second=cancel(K.nth(Q)/fac)
    a,b=second.as_numer_denom()
    assert Poly(a,z).degree()-Poly(b,z).degree()==H
    limit=Poly(a,z).LC()/Poly(b,z).LC()
    assert cancel(limit*E.subs(A,Rational(p,d))+1)==0
    print((r,s,j,k,H,u,w),"degrees",(d,Q+1),"ratio",ratio,"next",limit)

for row in [(1,1,2,2,3,1,1),(2,1,1,2,2,3,3),(1,2,2,1,3,1,-1),
            (2,2,1,1,2,2,5),(3,2,1,1,2,2,2),(2,3,1,1,2,-1,2),
            (2,2,2,2,3,3,3),(1,3,3,1,4,1,-2),(3,3,1,1,2,1,1)]:
    test(*row)
print("Raw derivative, critical norm and two edge coefficients agree.")
