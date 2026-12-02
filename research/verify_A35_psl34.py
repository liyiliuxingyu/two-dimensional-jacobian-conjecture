"""Exact meridian-relation check in PSL(3,4) acting on PG(2,4).

Run with python3 verify_A35_psl34.py. Only the standard library is used.
Counts retain one b per group conjugacy class, then all conjugate c,d,a.
"""
from collections import Counter, deque


# Encode 0, 1, w, w+1 as 0, 1, 2, 3, where w^2 = w+1.
# Addition of elements of F4 is bitwise xor.
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def normalize(vector):
    pivot = next(x for x in vector if x)
    reciprocal = MUL[pivot].index(1)
    return tuple(MUL[reciprocal][x] for x in vector)


def generate_psl():
    from itertools import product

    points = sorted({normalize(v) for v in product(range(4), repeat=3) if any(v)})
    identity = bytes(range(len(points)))
    assert len(points) == 21
    generators = []
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            for t in (1, 2):
                perm = []
                for p in points:
                    v = list(p)
                    v[i] ^= MUL[t][v[j]]
                    perm.append(points.index(normalize(v)))
                assert sorted(perm) == list(identity)
                generators.append(bytes(perm))

    # Elementary transvections have determinant 1. All entries of F4 are
    # obtained via Eij(t) Eij(s) = Eij(t+s); Gaussian elimination gives SL.
    # Independently, order in the projective action equals |SL(3,4)|/3.
    gen_tables = [x.ljust(256, b'\0') for x in generators]
    pending = deque([identity])
    group = {identity}
    while pending:
        h = pending.popleft()
        for tab in gen_tables:
            g = h.translate(tab)
            if g not in group:
                group.add(g)
                pending.append(g)
    assert len(group) == (64 - 1) * (64 - 4) * (64 - 16) // 9 == 20160
    return group, identity


def inverse(p):
    out = bytearray(len(p))
    for i, j in enumerate(p):
        out[j] = i
    return bytes(out)


def search(group, identity):
    # mul(x,y) acts by y followed by x.
    tables = {g: g.ljust(256, b'\0') for g in group}
    inverses = {g: inverse(g) for g in group}
    assert set(inverses.values()) == group

    def mul(x, y):
        return y.translate(tables[x])

    def conjugate(x, g):
        return mul(g, mul(x, inverses[g]))

    def commute(x, y):
        return mul(x, y) == mul(y, x)

    def a3(x, y):
        return mul(x, mul(y, x)) == mul(y, mul(x, y))

    def a5(x, y):
        xy = mul(x, y)
        yx = mul(y, x)
        return mul(mul(xy, xy), x) == mul(mul(yx, yx), y)

    def order(x):
        n = 1
        p = x
        while p != identity:
            p = mul(p, x)
            n += 1
        return n

    remaining = group.copy()
    results = []
    while remaining:
        b = min(remaining)
        cls = {conjugate(b, g) for g in group}
        assert cls <= remaining
        remaining.difference_update(cls)
        d_options = [d for d in cls if commute(b, d)]
        bc_count = bcd_count = bcda_count = 0
        for c in cls:
            if c == b or not a3(b, c):
                continue
            bc_count += 1
            u = conjugate(b, inverses[c])
            compatible = [d for d in d_options if a5(d, u)]
            bcd_count += len(compatible)
            if not compatible:
                continue
            # Enumerate the centralizer inside this class directly.
            a_options = [a for a in cls if commute(a, c)]
            for d in compatible:
                v = conjugate(u, inverses[d])
                bcda_count += sum(a3(a, d) and commute(a, v) for a in a_options)
        results.append((order(b), len(cls), bc_count, bcd_count, bcda_count))
    return sorted(results)


def main():
    group, identity = generate_psl()
    rows = search(group, identity)
    print('order(b), class size, (b,c), (b,c,d), (b,c,d,a), number of such classes')
    for row, multiplicity in sorted(Counter(rows).items()):
        print(*row, multiplicity)
    print('all classes:', len(rows), 'sum of class sizes:', sum(row[1] for row in rows))
    print('representative totals (bc, bcd, bcda):', *(sum(row[i] for row in rows) for i in (2, 3, 4)))
    assert all(row[4] == 0 for row in rows)


if __name__ == '__main__':
    main()
