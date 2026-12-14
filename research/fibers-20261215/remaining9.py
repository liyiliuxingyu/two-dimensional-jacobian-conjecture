"""Read off row 4's single-axis entries. No inference of existence or geometric exclusion."""
from bridge9 import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def entries():
    for label, first, n in [("A", 1, 2), ("B", 3, 1), ("C", 4, 1)]:
        for L, s, E, c, k, ds, A in check(first, n):
            if s != (1,) or (label=="A" and k != 0):
                continue
            assert c == (0,) and len(ds) == 1
            (j, i, b), = L
            assert j == 6 and i == n-1
            # G121l: two conjugate differences over order three have the
            # same order delta+1, necessarily indivisible by three.
            if j-b == b == 3 and (ds[0]+1)%3 == 0:
                continue
            yield label, n, j-b, b, E, k, ds[0], A[0]


values = sorted(entries())
assert values == [
    ("A", 2, 2, 4, 3, 0, 12, 28),
    ("B", 1, 3, 3, 1, -1, 12, 29),
    ("B", 1, 3, 3, 2, 0, 13, 30),
    ("C", 1, 4, 2, 0, -2, 11, 28),
    ("C", 1, 4, 2, 1, -1, 12, 29),
    ("C", 1, 4, 2, 2, 0, 13, 30),
]
print("G132 under the indicated geometric filters: type n left right E K2 delta D2")
for row in values:
    print(*row)
