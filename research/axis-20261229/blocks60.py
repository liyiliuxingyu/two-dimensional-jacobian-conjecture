"""Exact small action tests and an extremal terminal cover. No plane map is inferred."""
from itertools import combinations, permutations
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def uniform(points, b):
    """Every partition of these points into b-element blocks, once."""
    if not points:
        yield frozenset()
        return
    u = min(points)
    for rest in combinations(sorted(points - {u}), b-1):
        group = frozenset((u, *rest))
        for tail in uniform(points - group, b):
            yield tail | {group}


def stable(part, perm):
    return all(frozenset(perm[i] for i in group) in part for group in part)


def reaches(gens, points):
    known = {min(points)}
    while True:
        enlarged = known | {p[x] for p in gens for x in known}
        if enlarged == known:
            return known == points
        known = enlarged


def small(t):
    full = set(range(3*t))
    active = sorted(i for i in full if i % 3 < 2)
    turn = tuple(3*(i//3)+(i+1) % 3 for i in range(3*t))
    outer = tuple(3*(i//3)+(1, 0, 2)[i % 3] for i in range(3*t))
    parts = [part for b in range(2, 3*t) if 3*t % b == 0
             for part in uniform(full, b)]
    candidates = [p for p in parts if stable(p, turn) and stable(p, outer)]
    count = hits = 0
    for act in permutations(active):
        g = list(range(3*t))
        for i, j in zip(active, act):
            g[i] = j
        if not reaches((g, outer, turn), full):
            continue
        count += 1
        assert reaches((g, outer), set(active))
        for part in candidates:
            if not stable(part, g):
                continue
            hits += 1
            for block in part:
                assert t % len(block) == 0
                assert len({e//3 for e in block}) == len(block)
                assert len({e % 3 for e in block}) == 1
    assert 0 < hits < count
    print("charts", t, "partitions", len(parts), "exterior stable",
          len(candidates), "transitive inputs", count, "invariant pairs", hits)
    # Removing the hypothesis of fixed sheets permits collapse of every chart.
    move = tuple((i+3) % (3*t) for i in range(3*t))
    packet = frozenset(frozenset(range(3*j, 3*j+3)) for j in range(t))
    assert reaches((turn, outer, move), full)
    assert all(stable(packet, g) for g in [turn, outer, move])
    assert all(move[x] != x for x in full)


for size in (2, 3):
    small(size)


def euclid_check():
    count = 0
    for W in (3, 6):
        for q in range(2, 85):
            for d in range(1, q*W):
                p, rem = divmod(q*W-1, d)
                if rem:
                    continue
                p += q
                m = d + W
                assert q*m == p*d + 1 and gcd(m, d) == 1
                assert q*m - m - d >= W and q*m >= 8
                for b in range(1+p, q*m+1, p):
                    assert (m+d) % b != 0 or q*m % b != 0
                count += 1
    print("integer profiles (W,q,d)", count)


euclid_check()

# The smallest number of fixed points, D=8, ell=5.
z = sp.Symbol("z")
C = z+1
H = sum(sp.binomial(sp.Rational(7, 2), i)*z**(4-i) for i in range(5))
residue = sp.Poly(H**2 - z*C**7, z)
assert residue.degree() == 3 and residue.is_sqf
assert sp.gcd(H, z*C) == sp.gcd(H, sp.diff(H,z)) == 1
diff = sp.simplify(sp.diff(H**2/(z*C**7),z)*z**2*C**8/H)
assert diff.is_number and diff != 0
print("D=8: residual cubic", residue.as_expr(), "derivative constant", diff)
