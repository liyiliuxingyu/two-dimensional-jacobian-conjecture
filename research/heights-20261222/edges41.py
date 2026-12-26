"""Initial edges and one genuine split, independent of p and q (G1361--1365)."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd


def initial(cap):
    # n = a-D is the incoming difference.  W divides n.
    for n in range(1, cap + 1):
        for W in range(2, n + 1):
            if n % W:
                continue
            for R in range(2, W + 1):
                for K in range(1, R):
                    if gcd(K, R) != 1:
                        continue
                    d = R-K
                    ell = 1 + K*(n//W)
                    if (W + K*n) % d:
                        continue
                    D = (W+K*n)//d
                    if not 1+K <= ell < D:
                        continue
                    assert D*d == W*ell
                    for mu in range(2, D):
                        J = mu*d-W
                        if J < 3 or (J <= mu and gcd(mu, J) == 1):
                            continue
                        ends = []
                        for L in range(D-K*mu, 0, -K):
                            if R*L < W or (R*L-W) % K or ell*L == D:
                                continue
                            ends.append(L)
                        if ends:
                            yield (n, D, R, K, W, ell, mu, J, tuple(ends))


def next_nodes(m, j, width):
    """(256a).  The denominator is computed before choosing the new root."""
    for ell in range(2, 2+m*j):
        if ell % m == 0 or ell*j % m:
            continue
        tau = F(j, ell-1)
        a = (tau+j)/m
        f = a.denominator
        if f > m or (ell-1) % f or (f*tau).denominator > 1 or a >= width:
            continue
        assert m*a-tau == j
        yield ell, f, a, tau


def necessary(m, j):
    return j >= 2 and (j > m or (j >= 3 and gcd(j, m) > 1))


def partitions(n, upper):
    if n == 0:
        yield ()
    for i in range(min(n, upper), 0, -1):
        for rest in partitions(n-i, i):
            yield (i,) + rest


@lru_cache(None)
def feasible(m, j, width):
    if j > m:
        return True
    if not necessary(m, j):
        return False
    return bool(list(split_options(m, j, width, log=True)))


def split_options(m, j, width, log=False):
    for ell, f, a, tau in next_nodes(m, j, width):
        passed = []
        for zero in range(m):
            if (m-zero) % f:
                continue
            for parts in partitions((m-zero)//f, m):
                if (zero > 0) + f*len(parts) not in range(2, ell+1):
                    continue
                children = [(k, f) for k in parts]
                if zero:
                    children.append((zero, 1))
                if any(ell*k == m for k, _ in children):
                    continue
                high = [(k, b*(k*a-tau), b*a) for k, b in children if ell*k > m]
                if high and all(t.denominator == 1 and t < j and feasible(k, int(t), w)
                                for k, t, w in high):
                    passed.append((zero, parts))
        if log:
            print('node', m, j, 'ell,f,fD,fT =', ell, f, f*a, f*tau, 'pass', passed)
        if passed:
            yield ell, passed


if __name__ == '__main__':
    rows = list(initial(8))
    checked = {}
    survivors = []
    for row in rows:
        n, D, R, K, W, ell, m, j, ends = row
        print('edge', *row)
        key = m, j, R-K
        if j <= m and key not in checked:
            checked[key] = list(split_options(*key, log=True))
        if j > m or checked[key]:
            survivors.append(row)
    print('first filter', len(rows), 'recursive survivors', survivors)
    assert len(rows) == 12
    assert survivors == [(8, 4, 4, 1, 4, 3, 3, 5, (1,))]
    print('All checks passed for incoming differences 1 through 8.')
