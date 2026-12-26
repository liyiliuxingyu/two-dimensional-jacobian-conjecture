"""G62–64. Integer checks for a hypothetical intermediate field of degree five.
Execute with python -B. The geometric inputs are proved separately in checkgeo7.md.
"""
from itertools import combinations, permutations
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def check_weights():
    pairs = [set(pair) for pair in combinations(range(5), 2)]
    total = [0, 0, 0]
    for a, b, c, d in permutations(range(5), 4):
        v = [((a in s) - (b in s)) * ((c in s) - (d in s)) for s in pairs]
        assert sum(v) == 0
        for i, t in enumerate(pairs):
            total[len(pairs[0] & t)] += v[0] * v[i]
    assert total == [48, -96, 48]  # respectively 3, 6 and 1 labels
    print("G62 ordered four-label products over 120 choices", total)
    for r in [2, 3]:
        # Each pair of distinct hyperplanes has local intersection r-1.
        labels = [set(pair) for pair in combinations(range(r + 1), 2)]
        degree = {2: 6, 3: 24}[r]
        counts = [0, 0]
        for s, t in permutations(labels, 2):
            counts[len(s & t)] += 4 * (r - 1)
        assert counts == [degree * (r - 1) * (r - 2), degree * 4 * (r - 1)]
        print("r =", r, "local P0, P1", [c // degree for c in counts])


def check_degrees():
    for n in range(5, 29):
        for m in range(n + 1, 29):
            assert n * m > 28
    rows = []
    for excess in [1, 2]:
        bmax = 4 + 12 * excess
        bound = bmax + 2  # upper bound on 2 delta

        def continue_chain(w, partial, middle):
            # The next gcd is determined by the next approximate-root degree.
            for u in range(excess + 1, bound - partial + 1):
                e = gcd(w, u)
                if e == w:
                    continue
                total = partial + (w // e - 1) * u
                if total > bound:
                    continue
                if e > 1:
                    continue_chain(e, total, middle + ((e, u),))
                    continue
                b = w * u
                h = total - b
                if not (6 <= b <= bmax and b - 12 * excess <= 2 * h <= 4):
                    continue
                if h == 1 or total < 2 * (1 + excess):
                    continue
                assert total % 2 == 0 and h == partial - u
                assert (h + u - 1) % w == 0
                rows.append((excess, n, m, middle, w, u, h, b, total // 2))

        for q in range(2, 15):
            for k in range(2, 10):
                for j in range(k + 1, 10):
                    if gcd(k, j) != 1:
                        continue
                    n, m = k * q, j * q
                    gap = (k - 1) * (j - 1) - 1
                    if n < 5 or q * gap > 14:
                        continue
                    continue_chain(q, 1 + q * gap, ())

    assert len(rows) == len(set(rows)) == 18
    print("G64  E n m middle(e,u) d u_last h b delta")
    for row in sorted(rows):
        print(*row)
    expected1 = {(6, 9), (8, 12)}
    expected2 = expected1 | {(6, 8), (6, 10), (6, 15), (10, 15), (12, 18)}
    for excess, expected, count in [(1, expected1, 4), (2, expected2, 14)]:
        pairs = [r[1:3] for r in rows if r[0] == excess]
        assert set(pairs) == expected and len(pairs) == count
        print("E =", excess, "rows", count, "degree pairs", sorted(set(pairs)))
    return sorted(rows)


if __name__ == "__main__":
    check_weights()
    check_degrees()
