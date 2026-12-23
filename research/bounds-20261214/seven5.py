"""B6-7 and B6-8: the remaining triples in the fixed sextic table.

Run from the repository root with assertions enabled. Requires triple5.py.
"""
from math import comb

from triple5 import (C, Fr, I, M, ONE, S, ZERO, deriv, disk, imaginary, isolate,
                     jets, outside, point, route, small, subdivide, val)
from pair4 import ceil, cubic, embedding, small_root


def real_representative():
    cp = jets.companions

    def convert(c):
        lo = c.lo * S // cp.sc
        hi = ceil(c.hi * S, cp.sc)
        return C((lo + hi)//2, 0, ceil(hi-lo, 2))

    return list(map(convert, cp.evens))


def three_sevens(box):
    a, _, u, _, w = box
    e = cubic(a, u, w)
    f = cubic(*embedding(jets.companions.even))
    alpha = isolate(f[0], point(
        ".5452890833948304561052614222226525179839771963220736012429530177489095",
        "-.4737609905029478654893604865610284121204044947334978013289832063423451"), 33)

    def pair(t):
        z = small_root([val(h, alpha*t) for h in f])
        for s in (-1, 1):
            y = small_root([val(h, alpha*t*s) for h in e])
            assert (y-z).pos()

    def inner(t):
        y = small_root([val(h, -I*t) for h in e])
        assert y.hi < 20*S//1000

    def outer(t):
        y = small_root([val(h, -I*t) for h in e])
        assert y.y > y.e

    c = small_root([p[0] for p in e])
    assert c.x-c.e > 12*S//1000 and c.hi < 14*S//1000
    print("K7 pair ray with both real signs:", subdivide(pair, ZERO, ONE))
    print("D* ray with real K7 signs:", subdivide(inner, ZERO, Fr(1, 5)),
          subdivide(outer, Fr(1, 5), Fr(89, 100)))


def mixed(box):
    a = jets.enclosure()
    al = isolate(a[0], point('-.6340338457488266', '-.6339999781083627'), 12)
    E = jets.normalized(box)
    D = jets.normalized(list(map(disk, [0, 0, -1, 0, 0])))
    B = jets.normalized(list(map(disk, [0, 0, 1, 0, 0])))
    p = route(a, al)
    minus = route(E, al*I)
    Q = []
    for c in p[0][:-1]:
        Q.append(c + (Q[-1] if Q else disk(0)))

    def pair(t):
        y = small(minus, t)
        x = small(p, t)
        f = -val(Q, t)/val([val(row, t) for row in p[1:]], x)
        v = y * f.conj()
        assert v.y > v.e

    def rotated(t):
        y = small(E, t)
        for j in (1, 3):
            x = small(a, t*I**j)
            assert abs(x.y) > x.e or (x-y).pos()

    def real(t, near):
        y = small(E, t)
        small(B, t)
        z = small(D, t)
        assert (z-y).pos()
        if near:
            assert y.pos()
        else:
            assert val(deriv(E[0]), t).lo > 0

    u = C(S, -S)
    h = route(E, u*I)
    ip = imaginary(h)
    W = route(D, u)

    def outer(t):
        y = small(W, t)
        outside(h, t, y, Fr(1, 16), ip)

    def inner(t):
        assert small(h, t).hi < 12*S//1000

    c = small(E, disk(0))
    assert c.pos() and c.hi < 8*S//1000
    print("K31 pair ray with negative K7 representative:",
          subdivide(pair, ZERO, ONE))
    print("Rotated access; K31 avoidance:", subdivide(rotated, ZERO, Fr(9, 10)))
    print("Rotated access; K7 root and D* avoidance:",
          subdivide(lambda t: real(t, True), ZERO, Fr(88, 100)),
          subdivide(lambda t: real(t, False), Fr(88, 100), Fr(9, 10)))
    assert (-small(E, disk('.90'))).pos()
    print("D* ray with negative K7 representative:",
          subdivide(inner, ZERO, M), subdivide(outer, M, Fr(67, 100)))


def counts():
    # Start with B6-6, including its optional D*.
    result = [1, 139, 9591, 333549, 1662666, 2235276, 1129609, 238111, 5859, 651, 0, 0]
    for s in range(4):  # s of the 3 K7 roots have both signs
        for j in range(5):  # j phases over a single K31 root
            c = comb(7, 3)*comb(3, s)*2**(3-s)*(31*comb(4, j) if j else 1)
            for k in (0, 1):
                result[3+s+j+k] += c
    for k in (0, 1):
        result[3+k] += 14*16*comb(31, 2)
    assert result[3] == comb(139, 3) == 437989
    print("Cumulative counts by number of companions:", result)


if __name__ == "__main__":
    data = real_representative()
    three_sevens(data)
    mixed(data)
    counts()
