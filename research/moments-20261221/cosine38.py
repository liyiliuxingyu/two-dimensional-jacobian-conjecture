"""Exact differential at the two-value solutions of (1090a)."""
from sympy import Poly, QQ, Rational as Q, Matrix, chebyshevt, symbols
z=symbols("z")
def poly(x):
    return Poly(x,z,domain=QQ)


def tail(p,q,n):
    """The first n strict negative Laurent coefficients of p/q."""
    _,r=p.div(q)
    c=[]
    for i in range(n):
        r=r*poly(z)
        c.append(r.nth(q.degree())/q.LC())
        r=r-c[-1]*q
        assert r.is_zero or r.degree()<q.degree()
    return c


def calculation(d):
    C=poly(chebyshevt(d+1,z))
    P=C.diff().monic()
    assert (P.nth(d-1),P.nth(d-2))==(0,-Q(d-1,4))
    B=C.rem(P)
    f=B*Q(1,2)-B**3*Q(1,6)
    g=B**4*Q(1,16)-B**2*Q(3,8)
    assert P.gcd(P.diff()).degree()==0
    assert (B**2-1).rem(P).is_zero
    assert f.rem(P**2)==C*Q(1,3)
    leading=tail(f,P**2,d-1)
    assert leading==[0]*(d-2)+[Q(2**d,3)]

    def column(b,p):
        left=tail(2*B*b*P-(B**2-1)*p,P**2,d)
        right=tail((1-B**2)*b*P*Q(1,2)-2*f*p,P**3,d-2)
        return left+right
    cols=[column(poly(z**j),poly(0)) for j in range(d)]
    cols.extend(column(poly(0),poly(z**j)) for j in range(d-2))
    mat=Matrix(cols).T
    det=mat.det(method="domain-ge")
    assert det!=0
    rhs=Matrix(tail(f,P**3,d)+tail(g,P**4,d-2))
    change=-mat.inv(method="DM")*rhs
    assert mat*change+rhs==Matrix.zeros(2*d-2,1)
    assert not any(change[j] for j in range(d) if (j-d+1)%2 and d%2)
    assert not any(change[d+j] for j in range(d-2) if (j-d)%2 and d%2)
    print("d",d,"det",det,"tau leading",Q(2**d,8),"linear correction nonzero",
          sum(x!=0 for x in change))


for d in range(2,13):
    calculation(d)
