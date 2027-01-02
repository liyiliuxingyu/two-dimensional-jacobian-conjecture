"""G103. Necessary numerical conditions only, Python standard library."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd


def parts(n, count, low=1):
    """Nondecreasing positive partitions of n with exactly count terms."""
    if count == 1:
        if n >= low:
            yield (n,)
        return
    for first in range(low, n // count + 1):
        for tail in parts(n - first, count - 1, first):
            yield (first,) + tail


@lru_cache(None)
def checked_parts(n, count):
    result = tuple(parts(n, count))
    # Cross-check without recursion. The last summand is forced.
    independent = []
    for head in combinations_with_replacement(range(1, n + 1), count - 1):
        last = n - sum(head)
        if last >= (head[-1] if head else 1):
            independent.append(head + (last,))
    assert result == tuple(independent)
    return result


def masses(orders, other):
    by_t = Counter()
    for order in orders:
        by_t[order // gcd(order, other)] += order
    return by_t


def order_bound(genus, ends):
    if ends == 1:
        return 4 * genus + 2
    if ends == 2:
        return 4 * genus
    return 2 * genus + 1


def accept(p, q, gx, gy, alpha, beta, h):
    m = sum(alpha)
    a, b = len(alpha), len(beta)
    assert sum(beta) == m
    assert p * h == m + a + 2 * gx - 2
    assert q * h == m + b + 2 * gy - 2
    mx, my = masses(alpha, q), masses(beta, p)
    if mx != my:
        return False
    for den, num, genus, orders in ((p, q, gx, alpha), (q, p, gy, beta)):
        ends = len(orders)
        if (den - 1) * (ends - 2) > 2 * genus:
            return False
        if den > genus + 1:
            if len(mx) != 1:
                return False
            t = next(iter(mx))
            if den * t > order_bound(genus, ends):
                return False
            # G90 gives c = M/t + 2 - a - b, with c >= 1.
            if m // t + 2 - a - b < 1:
                return False
        if genus == 1:
            if min(orders) * den >= num:
                return False
            fractions = {Fraction(num, den * v) % 1 for v in orders}
            if len(fractions) != 1:
                return False
    return True


def candidates():
    gx = 3
    for p in range(3, 4 * gx + 3):
        for q in range(2, p):
            if gcd(p, q) != 1:
                continue
            for a in range(1, 3 + 2 * gx // (p - 1)):
                for h in range(1, (a + 2) // (p - q) + 1):
                    m = p * h - a - 4
                    if m < 6:
                        continue
                    gap = q * h - m
                    for gy in range(1, (gap + 1) // 2 + 1):
                        b = gap + 2 - 2 * gy
                        if gy == 1 and b < 2:
                            continue
                        if h < a + b - 2:
                            continue
                        assert 1 <= b and gy + b <= 4
                        for alpha in checked_parts(m, a):
                            for beta in checked_parts(m, b):
                                if accept(p, q, gx, gy, alpha, beta, h):
                                    yield (p, q, h, m, gy, alpha, beta)


EXPECTED = (
    (3, 2, 5, 7, 1, (1, 2, 2, 2), (1, 3, 3)),
    (3, 2, 5, 6, 2, (1, 1, 1, 1, 2), (3, 3)),
    (4, 3, 3, 6, 1, (3, 3), (1, 1, 4)),
    (4, 3, 4, 9, 1, (3, 3, 3), (1, 4, 4)),
    (4, 3, 4, 8, 2, (1, 1, 3, 3), (4, 4)),
    (6, 5, 2, 6, 2, (1, 5), (3, 3)),
    (6, 5, 3, 12, 2, (2, 10), (12,)),
    (7, 5, 2, 7, 2, (1, 1, 5), (7,)),
    (7, 6, 2, 8, 2, (2, 6), (1, 7)),
    (7, 6, 2, 7, 3, (1, 3, 3), (7,)),
    (7, 6, 2, 7, 3, (2, 2, 3), (7,)),
    (7, 6, 3, 14, 2, (2, 6, 6), (7, 7)),
    (9, 8, 2, 12, 2, (4, 8), (3, 9)),
)


if __name__ == "__main__":
    rows = tuple(candidates())
    assert rows == EXPECTED
    print("p q h m g_y alpha beta")
    for row in rows:
        print(*row)
    print("checked", len(rows), "numerical rows, m <=", max(r[3] for r in rows))
