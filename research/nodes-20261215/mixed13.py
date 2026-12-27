"""G184. Reconstruct all nine fans, their arms and intersection data."""
from math import gcd
from fractions import Fraction as Q
from sympy import Matrix, diag, zeros


def grow(A, parent, w):
    i = A.rows
    A = diag(A, w)
    A[i, parent] = A[parent, i] = 1
    return A


def contract(A, i):
    assert A[i, i] == -1
    jj = [j for j in range(A.rows) if j != i]
    return (A + A[:, i] * A[i, :]).extract(jj, jj)


for row, t, bound, offset, left, right in (
        (4, 2, 7, 0, [[2]], [[3], [3]]),
        (12, 3, 20, -1, [[2], [2, 2]], [[2]])):
    ns = [r for r in range(1, bound) if gcd(r, t) == 1
          and (Q(-1, t) - Q(pow(r, -1, t), t)).denominator == 1]
    assert ns == ([1, 3, 5] if row == 4 else [2, 5, 8, 11, 14, 17])
    for r in ns:
        k = -(-t // r)
        rays = [(0, 1), (1, k)]
        weights = [offset-k]
        u, v = r, r*k-t
        while v:
            d = -(-u // v)
            u, v = v, d*v-u
            weights.append(-d)
            rays.append(tuple(d*b-a for a, b in zip(*rays[-2:])))
        assert rays[-1] == (r, t)
        assert all(y*X-x*Y == 1 for (x, y), (X, Y) in zip(rays, rays[1:]))
        weights.append(-1)
        n = len(weights)
        A = diag(*weights)
        for i in range(1, n):
            A[i, i-1] = A[i-1, i] = 1
        for root, arms in [(0, left), (n-1, right)]:
            for arm in arms:
                j = root
                for d in arm:
                    A = grow(A, j, -d)
                    j = A.rows-1
        c = Matrix([-2-w for w in A.diagonal()])
        kb = c.dot(A.inv()*c)
        print(row, r, weights, "K projection", kb, "b >", 10-A.rows-kb)
        if row == 4:
            assert kb == {1: Q(-1, 3), 3: -1, 5: -3}[r]
            assert 10-A.rows-kb >= 5
            if r == 5:
                B = contract(contract(A, 0), 0)
                # H, M2, A0, two arms
                assert B == Matrix([[-2,1,1,0,0],[1,-1,0,1,1],[1,0,0,0,0],
                                    [0,1,0,-3,0],[0,1,0,0,-3]])
                assert B[0, 1] == 1 and sum(B[1, j] for j in [1,3,4]) > 0
            continue
        B = contract(contract(A, n-1), n-2)
        assert list(B.diagonal()) == [-2]*(B.rows-1) + [0]
        assert sum(B[-1, :]) == 1 and B[-1, n-3] == 1
        forest = B.extract([i for i in range(B.rows-1) if i != n-3],
                           [i for i in range(B.rows-1) if i != n-3])
        if r >= 8:
            assert n-4 != 0 and sum(forest[0, :]) + 2 == 3
            print("non-root fork")
            continue
        assert gcd(r, 7) == 1 and Q(2*r, 7) < 4
        L = zeros(A.rows, 1)
        for i in range(n-1):
            a, b = rays[i]
            u, v = rays[i+1]
            m, k = 7*u-2*r*v, 2*r*b-7*a
            if min(m, k) > 0:
                assert min(m, k) == 1 and (m*a+k*u, m*b+k*v) == (2*r, 7)
                L[i], L[i+1] = m, k
        poles = A.inv()*(L-c)
        assert poles[0] == 6 and poles[n-1] == 16
        assert list(poles[1:n-1]) == ([10] if r == 2 else [5,9])
        kd = 10-A.rows+poles.dot(c)
        genus = 1+kd+poles.dot(L)/2
        assert genus == (12 if r == 2 else 8)
        print("contact", list(L[:n]), "poles", list(poles[:n]), "KD+b", kd,
              "pa+b", genus)
