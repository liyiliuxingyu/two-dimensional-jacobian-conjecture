"""Polynomial parts are exact. These examples do not assert the Keller condition."""
from sympy import symbols, Poly, expand, cancel, factor
X,z=symbols("X z")
def part(U,p,c):
    F=Poly(U,X)
    b,r=divmod(F.degree(),p)
    assert b>=1 and r==0 and cancel(F.LC()-c**p)==0
    H=c*X**b
    for j in range(1,b+1):
        term=Poly(expand(U-H**p),X).nth(p*b-j)
        H+=cancel(term/(p*c**(p-1)))*X**(b-j)
    assert Poly(expand(U-H**p),X).degree()<(p-1)*b
    return expand(H)

for a,b,N in [(1,5,5),(2,5,5),(2,4,4),(3,4,4),(3,7,9)]:
    P=z**(2*N)*(X**2-z**(-2*a))*((X-1)**2-z**(-2*b))
    W=part(P,2,z**N)
    expect=z**N*(X*(X-1)-(z**(-2*a)+z**(-2*b))/2)
    assert expand(W-expect)==0
    assert expand(part(P+37,2,z**N)-W)==0
    h=cancel(W.subs(X,1)*z**(2*a-N))
    assert cancel(h+(1+z**(2*a-2*b))/2)==0
    print("a b N pole",a,b,N,N-2*a,"normalized",factor(h))

for p,b in [(2,4),(3,3),(5,2),(7,2)]:
    H=z*X**b+3*X-2
    P=H**p+X**((p-1)*b-1)+z
    assert expand(part(P,p,z)-H)==0
    T=2*X+z
    assert expand(part(P.subs(X,T),p,z*2**b)-H.subs(X,T))==0
    print("affine covariance for p,B",p,b)
