"""Finite algebra checks for A12, not an analytic certification.

Tests use rational model leaf positions only to verify the moving basis.
The contact-order equations are checked separately for three input trees.
"""
from fractions import Fraction as Q


def choose(a, k):
    r = Q(1)
    for j in range(k):
        r *= (a-j)/(j+1)
    return r


def rank_exact(rows):
    a = [r[:] for r in rows]
    n = len(a)
    for i in range(n):
        pivot = next(j for j in range(i, n) if a[j][i])
        a[i], a[pivot] = a[pivot], a[i]
        for j in range(i+1, n):
            c = a[j][i]/a[i][i]
            a[j] = [x-c*y for x, y in zip(a[j], a[i])]
    assert all(a[i][i] for i in range(n))


def check_basis(q):
    # For dyadic leaves use a geometric toy tree, with all child centres
    # shifted by +/- 2^(-level). These are not the true implicit parameters.
    leaves = [Q(2*i+1-q, q) for i in range(q)]
    rows = []
    size = q
    while size >= 2:
        for start in range(0, q, size):
            mid, end = start+size//2, start+size
            W = [Q(0)]*(q-1)
            for i in range(start, mid):
                for j in range(mid, end):
                    u = [Q(1)]
                    for k, root in enumerate(leaves):
                        if k not in (i, j):
                            u = [a-root*b for a, b in zip([0]+u, u+[0])]
                    W = [a+b/Q((size//2)**2) for a, b in zip(W, u)]
            assert W[-1] == 1
            rows.append(W)
        size //= 2
    assert len(rows) == q-1
    rank_exact(rows)


def check(a, increments):
    q = 2**len(increments)
    M, c = q*a, 2*q*a+1
    s, L, rho = q, 0, 0
    for step in increments:
        L += s*step
        rho += step
        sigma = 2-Q(1, s)
        assert sigma*M+(1+sigma)*L-rho == c
        N = Q(3*s-1, 2)
        k = (3*s-2)//2
        cross = choose(N-1, k)*(-1)**k
        # Expand (X^2-1)^N/(X-sign)^2 directly at infinity.
        for sign in (-1, 1):
            same = sum(choose(N, i)*(-1)**i*(2*k-2*i+1)*sign**(2*k-2*i)
                       for i in range(k+1))
            assert same == cross*N/(1-N)
            assert cross and same != cross
        s //= 2
    assert s == 1
    assert choose(3*q-2+Q(1, a), 3*q-1)
    assert choose(3*q-1+Q(1, a), 3*q)
    check_basis(q)
    print("A12: e =", 3*q, "M =", M, "moving basis rank", q-1,
          "scale and two residue coefficients verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    check(9, [1, Q(5, 2)])
    check(153, [7, 16, 84])
    check(689, [15, 32, 144, 756])
