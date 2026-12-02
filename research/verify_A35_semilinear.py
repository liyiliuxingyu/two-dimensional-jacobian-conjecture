"""Check the six necessary A35 meridian relations in finite semilinear groups.
Python 3, standard library. Usage: python3 verify_A35_semilinear.py [16 25]
All products act rightmost first. Counts are for one b in each conjugacy class.
"""
import sys
from collections import Counter
from functools import cache


def finite_field(p, coefficients):
    """Encode polynomial residues as base-p integers, low coefficient first.
    coefficients describes the reduction of X**e.
    """
    e = len(coefficients)
    q = p ** e
    digits = [[(i // p ** k) % p for k in range(e)] for i in range(q)]

    def encode(values):
        return sum((v % p) * p ** k for k, v in enumerate(values))

    def multiply(x, y):
        raw = [0] * (2 * e - 1)
        for i, v in enumerate(digits[x]):
            for j, w in enumerate(digits[y]):
                raw[i + j] += v * w
        for k in reversed(range(e, len(raw))):
            for i, v in enumerate(coefficients):
                raw[k - e + i] += raw[k] * v
        return encode(raw[:e])

    add = [[encode([v + w for v, w in zip(digits[x], digits[y])])
            for y in range(q)] for x in range(q)]
    mul = [[multiply(x, y) for y in range(q)] for x in range(q)]
    reciprocal = [None] + [mul[x].index(1) for x in range(1, q)]
    return add, mul, reciprocal


@cache
def table(perm):
    return perm + bytes(256 - len(perm))


def product(left, right):
    return right.translate(table(left))


def inverse(perm):
    result = bytearray(len(perm))
    for i, j in enumerate(perm):
        result[j] = i
    return bytes(result)


def commutes(x, y):
    return product(x, y) == product(y, x)


def braid(x, y, length):
    xy, yx = product(x, y), product(y, x)
    if length == 5:
        xy, yx = product(xy, xy), product(yx, yx)
    return product(xy, x) == product(yx, y)


def semilinear_group(q):
    p, reduction = {16: (2, [1, 1, 0, 0]), 25: (5, [2, 0])}[q]
    e = len(reduction)
    add, mul, reciprocal = finite_field(p, reduction)
    identity = bytes(range(q + 1))

    def frobenius(x):
        result = 1
        for _ in range(p):
            result = mul[result][x]
        return result

    frob = bytes([frobenius(x) for x in range(q)] + [q])
    twists = [identity]
    for _ in range(1, e):
        twists.append(product(frob, twists[-1]))
    assert len(set(twists)) == e and product(frob, twists[-1]) == identity

    def mobius(a, b, c, d):
        row = []
        for x in range(q):
            den = add[mul[c][x]][d]
            num = add[mul[a][x]][b]
            row.append(mul[num][reciprocal[den]] if den else q)
        row.append(mul[a][reciprocal[c]] if c else q)
        perm = bytes(row)
        assert set(perm) == set(identity)
        return perm

    pgl = [mobius(a, b, 0, 1) for a in range(1, q) for b in range(q)]
    pgl.extend(mobius(a, b, 1, d) for a in range(q) for b in range(q)
               for d in range(q) if mul[a][d] != b)
    exponent = {product(linear, twist): j for j, twist in enumerate(twists)
                for linear in pgl}
    assert len(pgl) == q * (q * q - 1) and len(exponent) == e * len(pgl)
    # Independently recover the same set by closure under four generators.
    # Translation by one and conjugation by a primitive scaling give all
    # translations; with inversion these generate the projective linear group.
    for scalar in range(2, q):
        x = scalar
        order = 1
        while x != 1:
            x = mul[x][scalar]
            order += 1
        if order == q - 1:
            break
    assert order == q - 1
    generators = [mobius(1, 1, 0, 1), mobius(scalar, 0, 0, 1),
                  mobius(0, 1, 1, 0), frob]
    closure = {identity}
    todo = [identity]
    while todo:
        current = todo.pop()
        for gen in generators:
            nxt = product(gen, current)
            assert exponent[nxt] == (exponent[gen] + exponent[current]) % e
            if nxt not in closure:
                closure.add(nxt)
                todo.append(nxt)
    assert closure == set(exponent)
    return exponent


def enumerate_relations(q):
    group = semilinear_group(q)
    inverses = {g: inverse(g) for g in group}
    assert all(g in group for g in inverses.values())
    remaining = set(group)
    totals = {}
    while remaining:
        b = min(remaining)
        cls = {product(g, product(b, h)) for g, h in inverses.items()}
        assert cls <= remaining
        remaining.difference_update(cls)
        j = group[b]
        assert all(group[g] == j for g in cls)
        counts = totals.setdefault(j, Counter())
        counts['classes'] += 1
        counts['elements'] += len(cls)
        commuting = [d for d in cls if commutes(b, d)]
        for c in cls:
            if b == c or not braid(b, c, 3):
                continue
            counts['bc'] += 1
            u = product(inverses[c], product(b, c))
            bc = product(b, c)
            ibc = inverses[bc]
            assert product(bc, product(b, ibc)) == c
            a_options = [product(bc, product(old, ibc)) for old in commuting]
            for d in commuting:
                if not braid(d, u, 5):
                    continue
                counts['bcd'] += 1
                v = product(inverses[d], product(u, d))
                # Directly recompute the full candidate set, independently
                # of transport by bc, whenever a triple survives.
                direct = {a for a in cls if commutes(a, c)}
                assert direct == set(a_options)
                for a in direct:
                    if braid(a, d, 3) and commutes(a, v):
                        counts['bcda'] += 1
    print('q exponent classes elements bc bcd bcda')
    for j, counts in sorted(totals.items()):
        assert counts['bcda'] == 0, (q, j, counts)
        print(q, j, *(counts[k] for k in ('classes', 'elements', 'bc', 'bcd', 'bcda')))
    table.cache_clear()


if __name__ == '__main__':
    for field_size in map(int, sys.argv[1:] or ['16', '25']):
        enumerate_relations(field_size)
