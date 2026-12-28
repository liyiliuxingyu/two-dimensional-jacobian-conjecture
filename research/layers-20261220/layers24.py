"""Finite checks for G436, G440-441 and G445. All comparisons are exact."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd
from sympy import Poly, diff, prod, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")


def rows(radii):
    p, q = 1, 0
    layers = []
    for r, k in sorted(Counter(radii).items()):
        d = r*p-q
        assert d > 0 and gcd(p, d) == 1
        layers.append((r, k, d, p, q))
        p, q = p+k*d, q+k*r*d
    assert gcd(p, q) == 1
    return layers, p, q


def check_layers(radii):
    layer, p, q = rows(radii)
    ds = [d for r, k, d, *_ in layer for _ in range(k)]
    assert sum(ds) == p-1 and sum(d*r for d, r in zip(ds, radii)) == q
    tx = [[Q(0) for _ in ds] for _ in ds]
    hx = [[Q(0) for _ in ds] for _ in ds]
    sigma = Q(0)
    # Accumulate the original quadratic form against a test vector.
    y = [(-1)**i * (i+1) for i in range(len(ds))]
    m = 2*p+9
    quadratic = Q(0)
    for j, (r, k, d, prev, oldq) in enumerate(layer):
        v = prev+k*d
        assert r*v-(oldq+k*r*d) == d
        delta = Q(1, d) - (Q(1, layer[j+1][2]) if j+1 < len(layer) else 0)
        sigma += Q(k, prev*v)
        pref = [u if u <= d else 0 for u in ds]
        assert sum(pref) == v-1
        for a, x in enumerate(pref):
            for b, z in enumerate(pref):
                tx[a][b] += delta*x*z/(v-1)
                hx[a][b] += delta*x*z/(v*(v-1))
        quadratic += (m-1)*(m-2*v)*delta*sum(i*t for i, t in zip(pref, y))**2/(v*(v-1))
    assert all(sum(row) == 1 for row in tx)
    assert sum(map(sum, hx)) == sigma
    assert quadratic == (m-1)*sum(y[a]*y[b]*(m*hx[a][b]-2*tx[a][b])
                                   for a in range(len(ds)) for b in range(len(ds)))
    for i, (d, r) in enumerate(zip(ds, radii)):
        assert p == Q(d, r) + sum(Q(t*u, max(r, t)) for u, t in zip(ds, radii))
    return sigma


def differential():
    z, y = symbols("z y")
    count = 0
    for r in range(1, 5):
        for k in range(1, 4):
            for d in range(1, 7):
                for p in range(1, 6):
                    if gcd(p, d) != 1 or r*p < d:
                        continue
                    h = prod(z**d-i for i in range(1, k+1))
                    v = Poly(d*z**(p-1)*h, z).integrate()
                    assert v.degree() == p+k*d
                    assert all((i-p) % d == 0 for (i,) in v.monoms())
                    b = r*p-d
                    assert Poly(diff(v.as_expr().subs(z, y**r), y), y) == Poly(
                        r*d*y**(b+d-1)*prod(y**(r*d)-i for i in range(1, k+1)), y)
                    count += 1
    return count


def ordered_pairs(a, r, q, t):
    # Directly form every allowed subset, then count its ordered distinct pairs.
    hits = Counter()
    subsets = 0
    for start in range(a//q):
        blocks = [range(j*r, (j+1)*r) for j in range(start, a, a//q)]
        for pieces in product(*(combinations(b, t) for b in blocks)):
            mark = sum(pieces, ())
            hits.update(permutations(mark, 2))
            subsets += 1
    assert sum(hits.values()) == subsets*(q*t)*(q*t-1)
    return hits, subsets


def mix():
    marks = checks = singular = 0
    for a in range(1, 9):
        for r in range(2, 5):
            data = {}
            for q in range(1, a+1):
                if a % q:
                    continue
                for t in range(2, r+1):
                    if a >= 6 and r == 4 and q > 4 and t != r:
                        continue
                    hits, total = ordered_pairs(a, r, q, t)
                    marks += total
                    data[q, t] = hits
            for (q, t), (h, w) in product(data, repeat=2):
                x, y = data[q, t], data[h, w]
                actual = Q(sum(v*y[k] for k, v in x.items()), sum(x.values())*sum(y.values()))
                u1, u2 = Q(t-1, q*t-1), Q(w-1, h*w-1)
                v1, v2 = Q(t, q*t-1), Q(w, h*w-1)
                expected = u1*u2/(a*r*(r-1))+(gcd(q, h)-1)*v1*v2/(a*r*r)
                assert actual == expected
                checks += 1
                if q == h == 1:
                    m = a*r+3
                    assert 1-Q(2*(m-1), a*r)+(m-1)*(m-2)*actual == (
                        1+Q((m-1)*(m-2*r), a*r*(r-1)))
                    singular += 1
    return marks, checks, singular


if __name__ == "__main__":
    total = 0
    for size in range(1, 7):
        for radii in combinations_with_replacement(range(1, 9), size):
            check_layers(radii)
            total += 1
    print("G436 exact derivatives:", differential())
    print("G440/G441 layers:", total, "sigma(1,2) =", check_layers((1, 2)))
    print("G445 actual subsets, mixed entries, single-block pairs:", *mix())
