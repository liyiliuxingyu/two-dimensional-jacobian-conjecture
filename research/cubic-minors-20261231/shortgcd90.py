"""Verify the short remainder construction with exact Q-polynomials."""
from hashlib import sha256
from sympy import Matrix, Poly, QQ, symbols

x=symbols('x')
def poly(a):
    return Poly(a,x,domain=QQ)
X=poly(x)
def makeA(Q):
    m=Q.degree()
    k=m//2
    v=Q.diff()
    cols=[]
    for _ in range(k+1):
        cols.append([v.nth(i) for i in range(m-k,m)])
        v=(X*v).rem(Q)
    mat=Matrix(cols).T
    ns=mat.nullspace()
    assert ns
    # Check the whole selected basis, including rank deficient cases.
    for vec in ns:
        A=poly(sum(c*x**i for i,c in enumerate(vec)))
        B,C=(A*Q.diff()).div(Q)
        assert A*Q.diff()==B*Q+C and C.degree()<=m-1-k
        assert A.degree()>0 and B.degree()==A.degree()-1 and B.LC()==m*A.LC()
        yield A,B,C

def check(Q,R,S):
    F=Q.compose(R)+S
    m,d,e=Q.degree(),R.degree(),S.degree()
    g=F.gcd(F.diff())
    nd=F.degree()-g.degree()
    assert nd*2>=(m-1)*d+2
    vals=[]
    for A,B,C in makeA(Q):
        a,b,c=A.compose(R),B.compose(R),C.compose(R)
        j=a*F.diff()-R.diff()*b*F
        assert j==R.diff()*c+a*S.diff()-R.diff()*b*S
        assert not j.is_zero and j.rem(g).is_zero
        assert 3*j.degree()<2*(m*d-1)
        assert j.degree()==max((1+C.degree())*d-1,A.degree()*d+e-1)
        vals.append(j.degree())
    assert vals
    return (m,d,e,g.degree(),vals)
rows=[]
for m in range(4,17):
    for d in (2,5,8):
        e=d//2
        for Q,R,S in [
            (X**m,X**d,X**e),
            (X**m-X+1,X**d-2*X,X**e-1),
            ((X-2)**m+3*X**(m-2),X**d+X**e,X**e),
        ]:
            rows.append(check(Q,R,S))
print("Cases",len(rows),"vectors",sum(len(r[-1]) for r in rows))
print("Nontrivial gcd cases",sum(r[3]>0 for r in rows))
print("SHA-256",sha256(repr(rows).encode()).hexdigest())
