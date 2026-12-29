"""A necessary-condition enumeration, not an existence search."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from edges41 import partitions, next_nodes


def terminal(m, j, width, p, q):
    t = (p+q)*m-1
    if j <= m or width*t <= (p+q)*j:
        return False
    c = gcd(j, t)
    s = t//c
    # J = (S*m-1)*v/s in lowest terms.
    return (p % s == 0 or q % s == 0)


@lru_cache(None)
def allow(m, j, width, p, q):
    if j < 2 or width*(m*(p+q)-1) <= j*(p+q):
        return False
    if terminal(m, j, width, p, q):
        return True
    if j < 3 or gcd(m, j) == 1:
        return False
    for ell, f, a, tau in next_nodes(m, j, width):
        if ell >= (p+q)*m:
            continue
        for z in range(m % f, m, f):
            for parts in partitions((m-z)//f, m):
                if not 2 <= (z > 0) + f*len(parts) <= ell:
                    continue
                children = tuple((i, f) for i in parts) + (((z, 1),) if z else ())
                if any(ell*i == m for i, b in children):
                    continue
                if all((b*(i*a-tau)).denominator == 1 and
                       0 < b*(i*a-tau) < j and
                       allow(i, int(b*(i*a-tau)), b*a, p, q)
                       for i, b in children if ell*i > m):
                    return True
    return False


@lru_cache(None)
def paths(a, d, p, q, prev=F(0)):
    if a-d < 8:
        return ()
    ans = set()
    for ell in range(2, d):
        slope = F(d*(ell-1), a*ell-d)
        K, R = slope.numerator, slope.denominator
        if slope <= prev or K+1 > ell or (ell-1) % K:
            continue
        W = R*d-K*a
        delta = R-K
        if W < R:
            continue
        for M in range(1, (d-1)//K+1):
            L = d - K*M
            nxt = a-R*M
            if nxt < 0 or L*ell == d:
                continue
            if L*ell < d and nxt and L-nxt < 2:
                continue
            for parts in partitions(M, M):
                if all(ell*i % d == 0 for i in (L,)+parts):
                    continue
                if K*len(parts)+1 > ell or any(ell*i==d for i in parts):
                    continue
                high = tuple(i for i in parts if ell*i > d)
                if not all(i*delta-W >= 3 and allow(i, i*delta-W, delta, p, q) for i in high):
                    continue
                if L*ell > d:
                    if not paths(nxt, L, p, q, slope):
                        continue
                elif not high:
                    continue
                ans.add((ell, R, K, L, high))
    return tuple(sorted(ans))


def roots(A, B, p, q, b, k):
    choices = [A] if A % B or b > 1 else range(B+8, A+1)
    t = B//b
    slack = k-((p*q-p-q)*t*t+t-1)
    def okay(c, ell):
        if ell % b or ell*c % B:
            return False
        j = ell//b
        return (t-gcd(t, j))*(j-1) <= slack

    return tuple(c for c in choices if any(okay(c, ell)
                 for ell, *_ in paths(c, B, p, q)))


def candidates(bound):
    # n <= bound implies 3*N < 5*bound, N = h*(1+h*k).
    top = (5*bound-1)//3
    for h in range(3, isqrt(top)+1):
        for b in range(1, h-1):
            L = h-b
            if L == 2 and b != 1:
                continue
            for k in range(1, (top-h)//(h*h)+1, 2):
                r = 1+h*k
                N = h*r
                for t in range(2, isqrt(k)+1):
                    A, B = h*t, b*t
                    if B < 4 or A-B < 8:
                        continue
                    for q in range(2, isqrt(k+2)+2):
                        for p in range(q+1, ((k+1)//(q-1)+1)//t+1):
                            if k < (p*q-p-q)*t*t+t-1 or gcd(p, q) != 1:
                                continue
                            if B == 4 and (A != 12 or 2*p != 3*q-1):
                                continue
                            if B == 5 and A != 20:
                                continue
                            for g in range(1, min(B-1, L)+1):
                                if L % g or (g > 1 and b == 1 and 2*g > L):
                                    continue
                                m = b*r+L-g
                                if m < 3*g:
                                    continue
                                # use n <= N and the sum of pole orders
                                maxn = min(N, bound)
                                least = N-(g-1)*(2*maxn//m)
                                least += least % 2
                                if least > maxn:
                                    continue
                                yield (least, A, B, p, q, h, b, k, t, g, m, N)



def filter_rows(cap):
    before = 0
    after = []
    for row in sorted(candidates(cap)):
        n, A, B, p, q, h, b, k, t, g, m, N = row
        before += 1
        for c in roots(A, B, p, q, b, k):
            for edge in paths(c, B, p, q):
                ell, R, K, L, high = edge
                j = ell//b
                if ell % b or ell*c % B:
                    continue
                base = (p*q-p-q)*t*t+t-1
                if k < base+(t-gcd(t,j))*(j-1):
                    continue
                if (L == 1 or B in (5,7)) and gcd(t,j) == 1 and k != base+(t-1)*(j-1):
                    continue
                after.append((row, c, edge))
    return before, after



if __name__ == '__main__':
    total, after = filter_rows(819)
    print('cap 819 before edges', total, 'remaining', len(after))
    for z in after:
        print(*z)
    assert total == 310
    assert after == [
        ((660, 20, 5, 3, 2, 4, 1, 41, 5, 1, 167, 660), 20,
         (4, 5, 1, 1, hi)) for hi in [(2,), (2, 2), (3,)]
    ] + [
        ((714, 21, 7, 3, 2, 3, 1, 79, 7, 1, 239, 714), 21,
         (5, 7, 2, 1, (2,))),
        ((804, 12, 4, 4, 3, 3, 1, 89, 4, 1, 269, 804), 12,
         (3, 4, 1, 1, (3,))),
    ]
    assert not filter_rows(659)[1]
    print('All exact checks passed.')
