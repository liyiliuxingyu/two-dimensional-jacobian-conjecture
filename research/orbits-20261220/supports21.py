"""Exact finite checks for G369-372. The examples do not assert existence."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial
from fractions import Fraction


def parity(x):
    return x.bit_count() & 1


def affine(a):
    points = tuple(range(1 << a))
    m = len(points)
    masks = defaultdict(list)
    elements = {}
    for l, b, u in product(points[1:], range(2), points[1:]):
        if parity(l & u):
            continue
        p = tuple(x ^ (parity(l & x) ^ b) * u for x in points)
        mask = sum(1 << x for x in points if x != p[x])
        assert mask.bit_count() * 2 == m
        assert all(p[p[x]] == x for x in points)
        assert p not in elements
        elements[p] = l
        masks[mask].append((l, b, u, p))
    assert len(masks) == 2 * (m - 1)
    assert len(elements) == 2 * (m - 1) * (m // 2 - 1)
    disjoint = 0
    whole = (1 << m) - 1
    for face, rows in masks.items():
        for l, b, u, p in rows:
            for t, d, v, q in masks[whole ^ face]:
                assert l == t and b != d
                assert all(p[q[x]] == q[p[x]] for x in points)
                disjoint += 1
    # Nonidentical generators for a local S3. A full conjugacy reduction
    # on the first generator works over F2, but here we enumerate both.
    total = 0
    for p, q in combinations(elements, 2):
        if not all(p[q[p[x]]] == q[p[q[x]]] for x in points):
            continue
        r = tuple(p[q[p[x]]] for x in points)
        assert elements[r] == elements[p] ^ elements[q]
        assert len({elements[p], elements[q], elements[r]}) == 3
        sizes = Counter(len({x, p[x], q[x], r[x], p[q[x]], q[p[x]]})
                        for x in points)
        assert sizes == {1: m//4, 3: 3*m//4}
        total += 1
    assert total > 0
    print("F2", a, "elements", len(elements), "complementary ordered", disjoint,
          "S3 unordered", total)


def weights():
    # No crossing can support a third branch when two equal half-sets occur.
    # Two masks and their complements determine the corresponding partition.
    for m in (4, 8, 12, 16, 20, 24):
        half = m//2
        p = comb(m, half)//2
        assert m == 4 or p >= 4
        allowed = [b for b in range(6, 21) if b*p <= b + 4*p]
        assert allowed == ([6] if m == 4 else [])
        print("m", m, "partitions", p, "height candidates", allowed)
    for j in range(5, 10):
        for r in range(2, 7):
            assert j**r - j**(r-1) > j**r//2
            assert j**r - j**(r-1) + 2*j**(r-1) > j**r
    print("product support bounds: 25 sizes")


def local_labels():
    # Local ordered intersection counts in the splitting surface.
    for s in range(3, 17):
        edges = list(map(frozenset, combinations(range(s), 2)))
        cnt = Counter(len(x & y) for x, y in permutations(edges, 2))
        cost = Fraction(4 * factorial(s-2), factorial(s))
        assert cnt[1]*cost == 4*(s-2)
        assert cnt[0]*cost == (s-2)*(s-3)
        assert cost*(cnt[1]+cnt[0]) == (s-2)*(s+1)
    print("ordered root differences s=3..16, cost normalization exact")


def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    for a in range(2, 6):
        affine(a)
    weights()
    local_labels()


if __name__ == "__main__":
    main()
