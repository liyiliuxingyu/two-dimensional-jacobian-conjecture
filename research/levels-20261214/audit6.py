"""Exact finite sanity checks for G40-G43.  No geometric realization is assumed.

Python 3.10+ standard library.  Each formal jet coefficient is encoded as
(positive integer magnitude, phase mod ell) with phase measured in ell-th
roots of unity.  No evaluation of those roots is used.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm


def partitions(p):
    """Cycle partition, including fixed points."""
    assert set(p.values()) == set(p)
    seen = set()
    cycles = []
    for i in p:
        if i in seen:
            continue
        c = set()
        j = i
        while j not in c:
            c.add(j)
            j = p[j]
        assert j == i and c.isdisjoint(seen)
        cycles.append(frozenset(c))
        seen |= c
    return cycles


def induced(p, cycles):
    return {c: frozenset(p[i] for i in c) for c in cycles}


def orbit(x, *perms):
    pending, found = [x], {x}
    while pending:
        pt = pending.pop()
        for p in perms:
            if p[pt] not in found:
                found.add(p[pt])
                pending.append(p[pt])
    return found


def check_orbit(d, u, e, h):
    """Model one nonzero mark with u=1,2 branches and e labels each."""
    O = list(product(range(d), range(u), range(e)))
    tau, sigma, center = {}, {}, {}
    for x in O:
        k, i, j = x
        tau[x] = k, (i + 1) % u, (j + h * (i + 1 == u)) % e
        sigma[x] = k, i, (j + (k == 0)) % e
        center[x] = (k + 1, i, j) if k + 1 < d else (0, *tau[x][1:])
    assert all(tau[sigma[x]] == sigma[tau[x]] for x in O)
    assert all(tau[center[x]] == center[tau[x]] for x in O)
    assert len(orbit(O[0], tau, sigma)) == u * e
    assert len(orbit(O[0], center, sigma)) == len(O)
    fibers = partitions(tau)
    m = len(fibers[0])
    assert all(len(c) == m for c in fibers)
    g = gcd(e, h)
    n = len(fibers)
    assert u * e == m * g and n == d * g
    C, S = induced(center, fibers), induced(sigma, fibers)
    assert [len(c) for c in partitions(C)] == [d] * g
    assert sorted(len(c) for c in partitions(S)) == [1] * (n - g) + [g]
    assert len(partitions({f: C[S[f]] for f in fibers})) == 1
    assert 2 * n - 2 == (n - 1) + (n - n // d) + (g - 1)


def check_jets(q, d, colors):
    """colors gives pairs (leading magnitude at beta, same-color count)."""
    p = q * d
    beta = 1 + Q(1, p)
    degrees = [u * (p if c else q) for c, u in colors]
    ell = lcm(*degrees)
    K = int(ell * beta)
    assert K == ell * beta
    heights = []
    for i, (c, u) in enumerate(colors):
        D = degrees[i]
        for rot in range(D):
            # Shared prefix, then the mark, then one final separating term.
            terms = [(-ell // q, 1), (3 * ell + ell // D, i + 1)]
            if c:
                terms.append((K, c))
            jet = tuple(sorted((k, amp, rot * k % ell) for k, amp in terms))
            heights.append((i, jet))
    assert len(set(j for _, j in heights)) == len(heights)
    orders = sorted({k for _, jet in heights for k, *_ in jet})
    last = None
    for k in orders:
        groups, children = {}, Counter()
        for i, jet in heights:
            prefix = tuple(t for t in jet if t[0] < k)
            child = tuple(t for t in jet if t[0] <= k)
            groups.setdefault(prefix, []).append((i, child))
            children[child] += 1
        if max(map(len, groups.values())) >= 3 and max(children.values()) <= 2:
            last = k
            assert len(groups) == q
            for group in groups.values():
                for i, (c, u) in enumerate(colors):
                    cnt = Counter(child for j, child in group if i == j)
                    assert sorted(cnt.values()) == [u] * (d if c else 1)
    assert last == K
    for i, (c, u) in enumerate(colors):
        D = degrees[i]
        shared = sum(b == c for b, _ in colors) > 1
        if u == 2 or shared:
            rho = 3 * D + 1 - D * beta
            depth = 3 * ell + ell // D - K
            assert depth == ell * rho / D
            assert (D // u) * u**2 * depth == u * ell * rho
            assert D // u * (u - 1) * depth * 2 == (u - 1) * ell * rho


def check_orders():
    count = 0
    for s, d, u, A0 in product(range(2, 15), range(1, 11),
                               (1, 2), range(1, 65)):
        if d * u < 2 or gcd(A0, d) != 1:
            continue
        # A0 = A - p0 for a cluster containing a singleton color.
        hi = 1 + u * A0
        if hi < 3 * (s - 1) or (u == 2 and hi == 3 * (s - 1)):
            continue
        hj = 1 + Q(A0, d)
        H = d * hj
        assert H == Q(hi - 1, u) + d and H > s and gcd(int(H), d) == 1
        aj = u * d
        for e in range(1, s + 1):
            assert (aj * e) % (aj * hj) != 0
            count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization. Assertions are required.")
    n = 0
    for d, u, e in product(range(1, 9), (1, 2), range(1, 10)):
        for h in range(e):
            check_orbit(d, u, e, h)
            n += 1
    print("G41/G43 model permutation actions:", n)
    n = 0
    for q, d in product(range(1, 5), range(1, 7)):
        for a, b in product((1, 2), repeat=2):
            for colors in [[(1, a)], [(1, a), (2, b)], [(1, a), (0, b)]]:
                if len(colors) == 1 and b == 2:
                    continue
                if sum((d if c else 1) * u for c, u in colors) >= 3:
                    check_jets(q, d, colors)
                    n += 1
        if d >= 2:
            check_jets(q, d, [(1, 1), (1, 1)])
            n += 1
    print("G42/G43 synthetic Puiseux clusters:", n)
    print("G43 singleton divisibility checks:", check_orders())
    print("Finite models only. No Keller realization or proof is inferred.")


if __name__ == "__main__":
    main()
