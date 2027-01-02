"""Finite checks of the combinatorial and numerical steps of G22."""

from itertools import combinations_with_replacement, permutations
from fractions import Fraction
from collections import Counter


def blocks():
    """One residual block (distinguished); all others specified as a multiset."""
    n = 0
    for h in range(1, 16, 2):
        for d in (1, 3, 5, 7):
            for other in combinations_with_replacement(range(h+1), d-1):
                s = (h*d-1)//2
                a = s-sum(other)
                if not 0 <= a < h:
                    continue
                b = h-1-a
                if Counter((*other, a)) != Counter((*[h-v for v in other], b)):
                    continue
                n += 1
                assert a == b == h//2
                assert abs(2*a-h) == 1
                assert all(abs(2*v-h) == abs(2*(h-v)-h) for v in other)
    print("G22 compatible block patterns:", n)


def commutators():
    """Each support lies in its own half plus point 0, and moves point 0."""
    n = 0
    for s in range(2, 6):
        N = 2*s+1
        def choices(start):
            labels = (0, *range(start, start+s))
            for p in permutations(labels):
                if p[0] == 0:
                    continue
                perm, inv = list(range(N)), list(range(N))
                for x, y in zip(labels, p):
                    perm[x], inv[y] = y, x
                yield perm, inv

        right = list(choices(s+1))
        for g, gi in choices(1):
            for h, hi in right:
                n += 1
                result = [g[h[gi[hi[x]]]] for x in range(N)]
                expected = list(range(N))
                expected[0], expected[g[0]], expected[h[0]] = g[0], h[0], 0
                assert result == expected
    print("G22a commutators:", n)


def matrix():
    n = 0
    for s in range(2, 24):
        N = 2*s+1
        for delta in range(1, 19):
            for u in range(6*delta+1):
                n += 1
                a = Fraction(u, 3)
                h = 2*delta-a
                T = h*(N-s)*(N-s-1)/(s*(s-1))-2*delta
                assert (s-1)*T == 4*delta-(s+1)*a
    print("G22b diagonal substitutions:", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    blocks()
    commutators()
    matrix()
