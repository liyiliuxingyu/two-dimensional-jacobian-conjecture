"""Check the six rows, including failure of the preliminary rank test."""
from sympy import Matrix, ZZ, QQ
from sympy.polys.rings import ring
from functools import lru_cache
A,x,z,t=ring("x,z,t",ZZ)
def check(P,Q):
    m=Q.degree(x)
    l=P.degree(x)
    U=Q.diff(x)+3*P.diff(x)*z
    @lru_cache(None)
    def mon(i,j):
        if j>=2:
            r=P
            j-=2
        elif i>=m:
            r=-t-(Q-x**m)-2*P*z
            i-=m
        else:
            return x**i*z**j
        return sum((a*mon(i+c,j+d)*t**n for (c,d,n),a in r.terms()),A.zero)
    def reduce(poly):
        return sum((a*mon(i,j)*t**n for (i,j,n),a in poly.terms()),A.zero)
    def vec(poly,k):
        return Matrix([poly.get((i,j,k),0) for j in [0,1] for i in range(m)])
    U2,XU2=reduce(U**2),reduce(x*U**2)
    V=[vec(U,0),vec(U2,1),vec(XU2,1),vec(U2,0),vec(XU2,0),vec(A.one,0)]
    W=x*U+m*t
    W=reduce(W)
    v=V[2]+m*V[0]
    p=P.get((l,0,0),0)
    assert V[1][m-2]==-m*m and V[1][m-1]==0
    assert not any(V[1][m+l-1:])
    assert v[m-1]==0 and not any(v[m+l:])
    assert v[m+l-1]==-m*(3*l-2*m)*p
    assert vec(W,0)[m+l]==(3*l-2*m)*p
    six=Matrix.hstack(vec(W,0),V[0],v,V[1],vec(x,0),vec(A.one,0))
    rows=[m+l,m-1,m+l-1,m-2,1,0]
    minor=six.extract(rows,list(range(6)))
    assert minor.is_lower and minor.det()==m**4*(3*l-2*m)**2*p**2
    W2=reduce(W**2)
    assert vec(W2,2).is_zero_matrix
    assert vec(reduce(x*W),1).is_zero_matrix
    assert not any(vec(reduce(x*W2),2)[1:])
    mats=Matrix.hstack(*V)
    return (m,l,mats[:,:5].rank(),mats.rank(),int(minor.det()))


from hashlib import sha256
from collections import Counter
results=[]
for m in (4,5,7,8,10,11,13):
    for l in range(1,(2*m-1)//3+1):
        for P,Q in [(x**l,x**m),(x**l-1,x**m),(x**l-1,x**m+x),
                    (x**l-1,x**m+x**(m-2)),(x**l+x+2,x**m+x**(m-2)+2*x*x-3*x)]:
            results.append(check(P,Q))
print("original ranks",sorted(Counter(row[2:4] for row in results).items()))
print("one in E",[(m,l,det) for m,l,r,k,det in results if r==k])
print("independent minors",len(results))
print("SHA-256",sha256(repr(results).encode()).hexdigest())
