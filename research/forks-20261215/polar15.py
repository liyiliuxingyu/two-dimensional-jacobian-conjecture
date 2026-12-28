"""G203, Q203. Check the algebra of the block arguments and fan arithmetic.

The geometric input, including the asserted existence of the local curves,
is not tested here. No nonrealizability claim follows from these samples.
"""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from sympy import Matrix, cancel, symbols


def projection():
    # Contract the first (-1)-curve. The remaining block is arbitrary here
    # up to size two. Work with its Schur complement, so the plus/minus
    # signs of the canonical and incidence vectors are independently tested.
    d, a, b, h, j, k, l, m, n, p = symbols("d a b h j k l m n p")
    A = Matrix([[1,-a,-b],[-a,m,-n],[-b,-n,p]])
    B = Matrix([d,h,j])
    K = Matrix([-1,k,l])
    C = Matrix([[m-a*a,-n-a*b],[-n-a*b,p-b*b]])
    D = Matrix([h+d*a,j+d*b])
    L = Matrix([k-a,l-b])
    I = (B.T*A.inv()*(K+B))[0]
    J = (D.T*C.inv()*(L+D))[0]
    assert cancel(I-J-d*(d-1)) == 0
    b0, bc, c, cy, contact = symbols("b0 bc c cy contact")
    x = 1 + (c-1)*b0-cy
    phi = cy-contact-(c-1)*bc
    assert cancel(x+contact-1+(c-1)*(bc-b0)+phi) == 0
    print("Q203d-e contraction and pole comparison identities checked")


def trees():
    # Parent indices for paths, a fork and two nested forks.
    shapes = [(-1,),(-1,0),(-1,0,1),(-1,0,0),(-1,0,1,1),(-1,0,0,1,1)]
    count = 0
    for parent in shapes:
        deg = [1+parent.count(i) for i in range(len(parent))]
        for b in product(*(range(1 if d>2 else 2, 5) for d in deg)):
            A = Matrix.diag(*b)
            for i,j in enumerate(parent):
                if j >= 0:
                    A[i,j] = A[j,i] = -1
            if not A.is_positive_definite:
                continue
            root = A.det()
            v = A.adjugate()[:,0]  # normalize to integral orders
            assert all(r>0 for r in v)
            weight = root + sum((d-2)*m for d,m in zip(deg,v))
            if max(deg) <= 2:
                assert weight == root-v[-1] and 2*weight >= root
            else:
                assert weight >= root
            K = Matrix([x-2 for x in b])
            K[0] += 1
            assert (v.T*K)[0] == weight
            count += 1
    print("G203a,Q203e weighted negative trees checked",count)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def fan_check(cols, f1, f2, s):
    L,R = cols[0],cols[-1]
    n = det(L,R)
    assert n > 0 and all(det(i,j)==1 for i,j in zip(cols,cols[1:]))
    a,b = L[0]*f1, R[0]*f2
    lam = Q(L[1]*f1+R[1]*f2,a+b)
    d,r = lam.denominator,lam.numerator
    P = d,r
    assert (a+b)%d==0 and det(L,P)>0 and det(P,R)>0
    v = cols.copy()
    i = 0
    while P not in v:
        while det(P,v[i+1]) < 0:
            i += 1
        assert det(v[i],P)>0 and det(P,v[i+1])>0
        v.insert(i+1,tuple(x+y for x,y in zip(v[i],v[i+1])))
    j = v.index(P)
    mu = [s*w[0] for w in v]
    assert all(gcd(x,y)==s for x,y in zip(mu,mu[1:]))
    resist = [Q(1,x*y) for x,y in zip(mu,mu[1:])]
    assert sum(resist) == Q(n,mu[0]*mu[-1])
    left = s*a*sum(resist[:j])
    right = s*b*sum(resist[j:])
    assert left == right == Q(n*f1*f2,s*(a+b))
    assert mu[j] == s*d
    assert ((s*d)*left).denominator == 1
    assert ((s*d)*left).numerator == f1*det(L,P)
    for x,y in zip((a,b), (mu[j-1],mu[j+1])):
        assert (x%d == 0) == ((y*left).denominator == 1)
    if a%d:
        assert b%d and not any(-a+z*d==0 for z in range((a+b)//d+1))
        return d
    return 0


def chains():
    # Sorted Farey fractions have adjacent columns of determinant one.
    paths = sorted({(m,r) for m in range(1,7) for r in range(m+1)
                    if gcd(m,r)==1}, key=lambda v: Q(v[1],v[0]))
    cases = passed = 0
    for i,L in enumerate(paths):
        for j in range(i+1,len(paths)):
            for f,g,s in product(range(1,4),range(1,4),range(1,4)):
                d = fan_check(paths[i:j+1],f,g,s)
                passed += bool(d)
                cases += 1
    print("Q203g chain checks, total and surviving the denominator test",cases,passed)
    for a,b,M,N,expected in [
        (1,5,1,5,[(1,6),(2,3),(3,2),(4,3),(5,6)]),
        (4,2,4,2,[(1,3),(2,3)]),
        (6,2,6,3,[(1,4)])]:
        out = []
        n = 1
        while n < Q(6,M)+Q(6,N):
            d = fan_check([(1,i) for i in range(n+1)],a,b,1)
            if d and a*b*n < 5*(a+b):
                out.append((n,d))
            n += 1
        assert out == expected
        print("G199b",a,b,out)


if __name__ == "__main__":
    projection()
    trees()
    chains()
