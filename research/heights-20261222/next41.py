"""Next interval and the extra edge after (26,6), G1384--G1385."""
from fractions import Fraction as F
from math import gcd
from height41 import filter_rows, paths, terminal, allow
from edges41 import next_nodes, partitions


def splits(m, j, width, p=3, q=2):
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
                high = [(i, b*(i*a-tau), b*a) for i, b in children if ell*i > m]
                if all(t.denominator == 1 and 0 < t < j and
                       allow(i, int(t), d, p, q) for i, t, d in high):
                    yield ell, f, a, tau, z, parts, tuple(high)


def degree(m, j):
    assert terminal(m, j, 100, 3, 2)
    assert 6*m*j % (5*m-1) == 0
    return 6*m*j//(5*m-1)


if __name__ == '__main__':
    before, rows = filter_rows(1073)
    print('cap 1073 before edges', before, 'after', len(rows))
    small = set(filter_rows(819)[1])
    assert small.issubset(set(rows))
    left = set()
    for row, c, edge in rows:
        if (row, c, edge) in small:
            continue
        n, A, B, p, q, h, b, k, t, g, m, N = row
        left.add((A, B, p, q, h, b, t, c, edge))
    for z in sorted(left):
        print(*z)
    assert left == {
        (24, 9, 3, 2, 8, 3, 3, 24, (6, 3, 1, 1, (6,))),
        (24, 9, 3, 2, 8, 3, 3, 24, (6, 3, 1, 1, (8,))),
        (26, 6, 3, 2, 13, 3, 2, 26, (3, 6, 1, 5, ())),
    }
    rest = paths(20, 5, 3, 2, F(1, 6))
    assert rest == tuple((4, 5, 1, 1, hi) for hi in ((2,), (2, 2), (3,)))
    assert all(gcd(m, 4*m-5) == 1 for m in (2, 3))
    ds = [sum(degree(m, 4*m-5) for m in edge[4]) for edge in rest]
    assert ds == [4, 8, 9]
    print('after (26,6)', rest, 'degrees', ds)
    assert not terminal(6, 9, 2, 3, 2)
    sp = list(splits(6, 9, 2))
    print('multiplicity six', sp)
    assert sp == [(10, 3, F(5, 3), 1, 0, (1, 1), ((1, 2, 5),)*2)]
    assert 2*degree(1, 2) == 6 and degree(8, 13) == 16
    print('degrees for six and eight', 6, 16)
