"""Direct cyclic permutation tests of G446-449 and rational examples of G450-451."""
from itertools import combinations_with_replacement
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def orbit_count(n, steps):
    # Connected components of the labelled graph, no gcd formula here.
    pool = set(range(n))
    count = 0
    while pool:
        todo = [pool.pop()]
        count += 1
        while todo:
            t = todo.pop()
            for delta in steps:
                v = (t+delta) % n
                if v in pool:
                    pool.remove(v)
                    todo.append(v)
    return count


def cases():
    for f in range(1, 6):
        for j in range(1, 7):
            if gcd(f, j) != 1:
                continue
            for b in range(1, 4):
                for ms in combinations_with_replacement(range(1, 6), b):
                    for mu in range(6):
                        if mu == 0 and f*b == 1:
                            continue
                        m = mu + f*sum(ms)
                        for J in range(j*m//f+1, (j*m+15)//f+1):
                            yield f, j, mu, ms, m, J


def verify(case):
    f, j, mu, ms, m, J = case
    W = f*J-j*m
    J0 = J-j*sum(ms)
    Ji = [W+j*y for y in ms]
    a = next(a for a in range(1, f+1) if (j*a-1) % f == 0)
    assert (mu+a*W) % f == 0
    e0 = (mu+a*W)//f
    shifts = [e0, *ms, -e0-sum(ms)]
    nu = orbit_count(W, shifts[:-1])
    assert nu == gcd(W, *shifts)
    g0, *gs, g = [orbit_count(W, [x]) for x in shifts]
    assert g0 == gcd(mu, J0) and g == gcd(m, J)
    assert gs == [gcd(x, y) for x, y in zip(ms, Ji)]
    cost = J0-g0 + sum(x-y for x, y in zip(Ji, gs)) - (J-g)
    assert cost == g-g0 + sum(W-y for y in gs)
    chi = 2*W-sum(W-x for x in (g, g0, *gs))
    genus2 = 2*nu-chi
    assert genus2 >= 0 and genus2 % (2*nu) == 0
    assert cost == 2*(g-nu)+genus2
    exceptions = sum(y % W != 0 for y in ms)
    assert (cost == 0) == (exceptions == 0 or (exceptions == 1 and g0 == W))
    # G451: check ramification from the second projection by Riemann-Hurwitz.
    assert 2*J - (J-g + J0-g0 + sum(x-y for x, y in zip(Ji, gs))) == chi
    return int(cost == 0), int(genus2 > 0), int(nu > 1), int(cost > 0 and genus2 == 0)


def join_trees():
    from itertools import product
    count = tree = 0
    # A path of four vertices, allowing both orientations of each edge and shifts.
    for n in product(range(1, 6), repeat=4):
        for scale in product((1, 2), repeat=3):
            edges = [a*b*k//gcd(a, b) for a, b, k in zip(n, n[1:], scale)]
            links = {(i, v): set() for i in range(4) for v in range(n[i])}
            for i, e in enumerate(edges):
                for x in range(e):
                    u = (i, (x+2*i) % n[i])
                    v = (i+1, (x-1) % n[i+1])
                    links[u].add(v)
                    links[v].add(u)
            unseen = set(links)
            parts = 0
            while unseen:
                queue = [unseen.pop()]
                parts += 1
                while queue:
                    more = links[queue.pop()] & unseen
                    queue.extend(more)
                    unseen -= more
            assert parts == gcd(*n)
            b1 = sum(edges)-sum(n)+parts
            assert b1 >= 0
            test = any(n[k] == parts and all(e == n[i+(i >= k)] for i, e in enumerate(edges))
                       for k in range(4))
            assert (b1 == 0) == test
            tree += test
            count += 1
    return count, tree


def antiderivatives():
    # Polynomial primitives on the cyclic models, also nontrivial pole cases.
    z = sp.Symbol("z")
    count = 0
    for w in range(1, 5):
        for f in range(1, 6):
            for h in range(4):
                for j in range(1, 5):
                    if gcd(j, f) != 1:
                        continue
                    base = z**h * (z**f-1) * (z**f-3)
                    H = base**w
                    m = sp.degree(H, z)
                    if (w+j*m) % f:
                        continue
                    A = sp.integrate(sp.expand(base**j), z)
                    if f == 1:
                        A += 2
                    F = A / base**j
                    assert sp.cancel(sp.diff(F, z)+sp.Rational(j, w)*sp.diff(H, z)/H*F-1) == 0
                    C = sp.Poly(A**w, z)
                    assert all(k % f == 0 for k, in C.monoms())
                    assert C.degree() == w+j*m
                    count += 1
    # A connected genus-zero Kummer curve with H not a W-th power.
    H = z**2*(z-1)
    F = (z-1)*(6*z+4)/(15*z)
    assert sp.cancel(sp.diff(F, z)+sp.diff(H, z)*F/(2*H)-1) == 0
    C = sp.cancel(F**2*H)
    assert sp.degree(C, z) == 5 and C.subs(z, 0) != 0
    return count+1


if __name__ == "__main__":
    totals = [0]*4
    size = 0
    for row in cases():
        size += 1
        for i, y in enumerate(verify(row)):
            totals[i] += y
    print("G447/G448/G451 nodes, zero cost, positive genus, disconnected, positive cost genus zero:",
          size, *totals)
    print("G449 labelled paths, forests:", *join_trees())
    print("G450/G451 symbolic rational examples:", antiderivatives())
