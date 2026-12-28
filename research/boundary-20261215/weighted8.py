"""Exact rational intersections for the single outer component in G105-107.
The first five rows and row 9 are diagnostic; the first five are conditional
on the single-piece assumption. This checks arithmetic, not compactification.
"""
from math import gcd
from sympy import Matrix, Rational as Q
from next8 import EXPECTED

if not __debug__:
    raise RuntimeError("Enable assertions")


def chain(r, j):
    # From the strict transform of the boundary outward.
    d = pow(j, -1, r)
    x, y = r, d
    result = []
    while y:
        n = (x+y-1)//y
        result.append(n)
        x, y = y, n*y-x
    assert x == 1
    return result


def check(row):
    p, q, h, m, gy, a, b = row
    assert h+2 == len(a)+len(b)
    assert all(q % x == 0 for x in a) and all(p % x == 0 for x in b)
    # Equalities needed for no genus loss when there is one component.
    orders = [(q//x, p) for x in a if x<q]+[(p//y, q) for y in b if y<p]
    assert all(gcd(r, j) == 1 for r, j in orders)
    rays = [chain(r,j) for r,j in orders]
    length = sum(map(len,rays))
    E2 = Q(m,p*q)
    kE = -2 - E2 + sum(1-Q(1,r) for r,j in orders)
    sq = E2-sum(Q(pow(j,-1,r),r) for r,j in orders)
    assert sq.is_Integer
    M = Matrix.zeros(length+1)
    M[0,0] = sq
    position = 0
    for arm in rays:
        last = 0
        for d in arm:
            position += 1
            M[position,position] = -d
            M[last,position] = M[position,last] = 1
            last = position
    assert M.det() == (-1)**length*E2*prod_orders(orders)
    inv = M.inv()
    e = inv[:,0]*E2
    K = Matrix([-2-M[i,i] for i in range(length+1)])
    assert e[0]==1 and e.dot(K) == kE and e.dot(M*e)==E2
    return (E2, sq, length, kE, kE**2/E2, K.dot(inv*K))


def prod_orders(orders):
    v = 1
    for r,_ in orders:
        v *= r
    return v


if __name__ == "__main__":
    print("single piece t=1: row B^2 strict^2 length K.B Hodge bound boundary K^2")
    for i,row in enumerate(EXPECTED,1):
        if i==7:
            continue
        vals=check(row)
        print(i,*vals)
        if i in [6,8,10,11,12,13]:
            p,q,h,m,gy,alpha,beta=row
            assert p>3+1 and q>gy+1
            if i in [6,8,10,11]:
                assert h==2
                lower=10-m-vals[2]+1
                assert lower>=vals[5] or (i==8 and lower==0 and vals[5]==1)
    assert chain(5,2)==[2,3] and chain(3,2)==[2,2]
