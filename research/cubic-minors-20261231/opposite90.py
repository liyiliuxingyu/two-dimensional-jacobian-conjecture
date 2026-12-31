"""Opposite fibres: reduce mixed coefficients by exact multiplication only."""
from sympy.polys.rings import ring
from sympy import ZZ
from math import comb
from hashlib import sha256

A,a,b,L=ring("a,b,L",ZZ)
def mul(poly,sign):
    # the two rules u^3=3*a*u+L-b and w^3=3*a*w+L+b
    c0,c1,c2=poly
    return (c2*(L+sign*b),c0+c2*(3*a),c1)

def matrices(maxpow,sign):
    q=[(A.one,A.zero,A.zero)]
    for _ in range(maxpow):
        q.append(mul(q[-1],sign))
    return q

vals=[]
u=matrices(44,-1)
w=matrices(44,1)
for m in range(4,23):
    if m%3==0:
        continue
    N=2*m
    j=m%3
    p=(N-2*j)//3
    poly=A.zero
    for i in range(N):
        # (u+w)(u-w)^(N-1) by the single binomial expansion
        poly += (-1)**(N-1-i)*comb(N-1,i)*(
            u[i+1][j]*w[N-1-i][j]+u[i][j]*w[N-i][j])
    assert poly.degree(L)==p-1
    assert [k for k in poly if k[2]==p-1]==[(0,1,p-1)]
    lc=int(poly[0,1,p-1])
    assert lc*9==-2*(N-4)*(-3)**(m-1)
    vals.append((m,j,p,lc,len(poly)))
print("Mixed reductions",len(vals))
print(vals[:3],vals[-1])
print("reduction hash",sha256(repr(vals).encode()).hexdigest())

# Independent sum over the selected class of exponents.
for m in range(2,401):
    N=2*m
    total=sum((-1)**k*(2*k-N)**2*comb(N,k) for k in range(m%3,N+1,3))
    assert 3*total==2*N*(N-4)*(-3)**(m-1)
print("Weighted sums from m=2 through 400 matched")
