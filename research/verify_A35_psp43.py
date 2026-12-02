"""Exact A35 meridian search in PSp(4,3) and PGSp(4,3). Python 3 standard library."""
from collections import Counter
from itertools import product as tuples

from verify_A35_semilinear import product, inverse, braid, commutes


def normalize(x):
    scalar = next(k for k in x if k)
    return tuple(scalar * a % 3 for a in x)


def alternating(x, y):
    return (x[0]*y[2] + x[1]*y[3] - x[2]*y[0] - x[3]*y[1]) % 3


def symplectic_group(similitudes):
    points = sorted({normalize(x) for x in tuples(range(3), repeat=4) if any(x)})
    point_id = {x:i for i, x in enumerate(points)}
    assert len(points) == 40
    identity = bytes(range(40))
    generators = []
    for t in points:
        # x -> x + <x,t>t preserves the form; the signs on t give equal maps.
        action = []
        for x in points:
            image = normalize([(v + alternating(x,t)*w) % 3 for v,w in zip(x,t)])
            action.append(point_id[image])
        g = bytes(action)
        assert set(g) == set(identity) and product(g, product(g,g)) == identity
        generators.append(g)
    group = {identity}
    stack = [identity]
    while stack:
        h = stack.pop()
        for g in generators:
            gh = product(g,h)
            if gh not in group:
                group.add(gh)
                stack.append(gh)
    # Symplectic bases count |Sp4(3)| = (3^4-1)3^3(3^2-1)3; kernel +/-I.
    assert len(group) == (3**4-1) * 3**3 * (3**2-1) * 3 // 2 == 25920
    if similitudes:
        # Multiplying the second half by -1 negates the form. Over F3 every
        # nonzero multiplier is +1 or -1, so this is the full projective GSp.
        reflection = bytes(point_id[normalize((x[0],x[1],-x[2] % 3,-x[3] % 3))]
                           for x in points)
        assert reflection not in group and product(reflection,reflection) == identity
        coset = {product(reflection,g) for g in group}
        assert group.isdisjoint(coset)
        assert all(product(reflection,product(g,reflection)) in group for g in generators)
        group |= coset
        assert len(group) == 51840
    return group


def solve(similitudes):
    group = symplectic_group(similitudes)
    inverses = {g:inverse(g) for g in group}
    remaining = set(group)
    counts = Counter()
    while remaining:
        b = min(remaining)
        cls = {product(g, product(b,h)) for g,h in inverses.items()}
        assert cls <= remaining
        remaining -= cls
        commuting = [d for d in cls if commutes(b,d)]
        counts['classes'] += 1
        for c in cls:
            if c == b or not braid(b,c,3):
                continue
            counts['bc'] += 1
            u = product(inverses[c], product(b,c))
            a_options = None
            for d in commuting:
                if not braid(d,u,5):
                    continue
                counts['bcd'] += 1
                v = product(inverses[d], product(u,d))
                if a_options is None:
                    a_options = [a for a in cls if commutes(a,c)]
                for a in a_options:
                    if commutes(a,v) and braid(a,d,3):
                        counts['bcda'] += 1
    print('PGSp(4,3)' if similitudes else 'PSp(4,3)',
          *(counts[k] for k in ('classes','bc','bcd','bcda')), flush=True)
    expected = (25,635,674,0) if similitudes else (20,468,604,0)
    assert tuple(counts[k] for k in ('classes','bc','bcd','bcda')) == expected
    return counts


if __name__ == '__main__':
    solve(False)
    solve(True)
