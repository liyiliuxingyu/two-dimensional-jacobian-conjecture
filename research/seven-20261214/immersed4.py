"""Finite arithmetic checks for G10. These are not tests of the geometric input."""
from itertools import permutations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def pair_count(n):
    return n*(n-1)


def sign(S, x):
    a, b, c, f = x
    return ((a in S) - (b in S))*((c in S) - (f in S))


def run():
    diagonal = off = 0
    for d in range(4, 13):
        markings = list(permutations(range(d), 4))
        assert len(markings) == pair_count(d)*pair_count(d-2)
        # By full relabeling, any disjoint pair of given sizes has the same sum.
        for m in range(2, d//2+1):
            S = set(range(m))
            v = [sign(S, x) for x in markings]
            assert sum(t*t for t in v) == 4*pair_count(m)*pair_count(d-m)
            diagonal += 1
            for n in range(2, min(d-m, d//2)+1):
                T = set(range(m, m+n))
                assert S.isdisjoint(T)
                assert sum(t*sign(T, x) for t, x in zip(v, markings)) == (
                    4*pair_count(m)*pair_count(n))
                off += 1
    print("G10: averaged four-label identities passed:", diagonal, "diagonal,", off, "disjoint sizes.")
    edges = [{i, (i+1) % 5} for i in range(5)]
    bad = next(x for x in permutations(range(5), 4) if sum(sign(E, x) for E in edges) != 0)
    print("C5 edges, nonzero sum for", bad, ":", sum(sign(E, bad) for E in edges))
    # B12, order 13, if it is the only branch in a 2-homogeneous quotient.
    assert next(d for d in range(4, 15) if pair_count(d-2) >= 62*pair_count(2)) == 14
    print("B12 order 13: d >= 14 under G10 and the single branch assumption.")


if __name__ == "__main__":
    run()
