"""B6-6. Certified simultaneous ray tests for two or three K31 orbits.

Run python -B research/bounds-20261214/triple5.py from repository root.
All actual inequalities use integer disks and rational radii. The input code
reuses archived jet equations and the two fourth-volume arithmetic modules.
"""
from fractions import Fraction as Fr
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
sys.path.insert(0, str(root.resolve() / "research" / "seven-20261214"))
import pair31 as jets
from pair4 import (C, S, conjugate, deriv, disk, isolate, odd_polys, point,
                   route, slope, subdivide, val)

I = C(0, S)
UNITS = [I**k for k in range(4)]
ZERO, ONE = Fr(0), Fr(1)
M = Fr(1, 100)


def small(p, t, r=Fr(1, 16)):
    """Unique simple root inside radius r, then six enclosure refinements."""
    c = [val(row, t) for row in p]
    tail = sum(a.hi * r**j for j, a in enumerate(c) if j > 1)
    assert c[0].hi + tail < r * c[1].lo
    z = C(0, 0, 1 + S*r.numerator // r.denominator)
    for _ in range(6):
        z = -c[0] / val(c[1:], z)
    return z


def complex_path(a, b, d, D):
    q = isolate(a[0], point('-.6340338457488266', '-.6339999781083627'), 12)
    assert q.hi * 10 < S * 9
    h = route(a, q)
    other = route(conjugate(a), q)
    base = route(b, q)
    Q = []
    for c in h[0][:-1]:
        Q.append(c + (Q[-1] if Q else disk(0)))

    def original(t):
        small(base, t)
        x, y = small(h, t), small(other, t)
        f = -val(Q, t) / val([val(row, t) for row in h[1:]], x)
        v = y * f.conj()
        assert f.pos() and y.y > y.e and v.y > v.e

    n = subdivide(original, ZERO, ONE)
    assert n == 154
    print("Conjugate pair, recomputed:", n)

    lines = [route(d, q * u) for u in UNITS] + [route(D, q)]

    def test(t):
        x = small(h, t)
        for p in lines:
            y = small(p, t)
            assert (y - x).pos()

    print("Complex ray avoiding four real-orbit phases and D*:",
          subdivide(test, ZERO, ONE))


def imaginary(rows):
    # Only the real variable t will be substituted in these polynomials.
    return [[C(v.y, 0, v.e) for v in q] for q in rows]


def dominates(p, t, R):
    c = [val(row, t) for row in p]
    return c[0].lo > sum(a.hi * R**j for j, a in enumerate(c) if j)


def outside(p, t, y, r, ip=None):
    # Used only for the part where the actual root in y is real and >= 0.
    R = Fr(y.hi, S)
    if ip is not None and dominates(ip, t, R):
        return
    if dominates(p, t, R):
        return
    x = small(p, t, r)
    assert abs(x.y) > x.e or (x - y).pos() or (-x).pos()


def real_path(a, b, d, D):
    aa = [route(a, u) for u in UNITS]
    dd = [route(d, u) for u in UNITS[1:]]

    def test(t, mode):
        # Fixed rational radius for the entire current interval.
        r = Fr(1, 25) / (1 + Fr(t.x, S)**9)
        y = small(d, t, r)
        small(b, t, r)
        if mode == 0:
            assert r > Fr(1, 50)
            for p in aa:
                z = small(p, t, r)
                assert z.hi < 8*S//1000 and z.pos()
            for k, p in enumerate([d] + dd):
                x = small(p, t, r)
                assert x.x - x.e > S//100
                u = slope(p, [val(row, t) for row in p], x, t)
                if k == 0:
                    assert (-u).pos()
                if k == 1:
                    assert u.y < -u.e
                if k == 2:
                    assert u.pos()
                if k == 3:
                    assert u.y > u.e
            z = small(D, t, r)
            assert z.x - z.e > 13*S//1000 and (z - y).pos()
        else:
            # On the real ray conjugating a phase reflects its whole root set.
            for p in aa + dd + [D]:
                outside(p, t, y, r)
        if mode <= 1:
            assert y.pos()
        else:
            assert val(deriv(d[0]), t).pos()

    m = subdivide(lambda t: test(t, 0), ZERO, M)
    n = subdivide(lambda t: test(t, 1), M, Fr(17, 10))
    s = subdivide(lambda t: test(t, 2), Fr(17, 10), Fr(7, 4))
    assert (-val(d[0], disk('1.7'))).pos() and val(d[0], disk('1.75')).pos()
    x0, x1 = small(a, disk(0)), small(a, disk(M))
    assert x0.y < -x0.e and x1.y > x1.e
    print("Positive ray; derivative, avoidance, endpoint:", m, n, s)
    print("Conjugate heights exchange half-planes on [0,1/100].")


def outer_path(a, b, d, D):
    u = C(S, -S)
    # conj(u)=iu. The conjugate curve and the two remaining real-orbit
    # phases are covered by reflection in the real h-axis.
    lines = [route(p, v) for p, v in ((a, u), (a, I*u), (d, u), (d, -u))]
    ims = [imaginary(p) for p in lines]
    B, W = route(b, u), route(D, u)

    def test(t, mode):
        r = Fr(1, 16)
        y = small(W, t, r)
        small(B, t, r)
        if mode == 0:
            assert y.x - y.e > 13*S//1000
            for p in lines:
                assert small(p, t, r).hi < 12*S//1000
        else:
            for p, ip in zip(lines, ims):
                outside(p, t, y, r, ip)
        if mode <= 1:
            assert y.pos()
        else:
            assert val(deriv(W[0]), t).lo > 0

    m = subdivide(lambda t: test(t, 0), ZERO, M)
    n = subdivide(lambda t: test(t, 1), M, Fr(65, 100))
    s = subdivide(lambda t: test(t, 2), Fr(65, 100), Fr(67, 100))
    assert small(W, disk('.65')).pos() and (-small(W, disk('.67'))).pos()
    print("Outer D* ray; inner disk, avoidance, endpoint:", m, n, s)


def counts():
    c = [0]*7
    for k in (2, 3):
        c[k] += comb(31, k) * 4**k
        for j in (2, 3, 4):
            c[k+j-1] += comb(31, k) * k * comb(4, j) * 4**(k-1)
    assert c == [0, 0, 7440, 310000, 1309440, 866760, 215760]
    base = [1, 139, 2151, 16109, 43226, 59076, 47089, 22351, 5859, 651]
    for j, v in enumerate(c):
        base[j] += v
        base[j+1] += v
    assert base[2] == comb(139, 2) and base[3] == 333549
    assert comb(139, 3) - base[3] == 7440*14 + comb(7, 3)*8 == 104440
    print("Cumulative counts by number of companions:", base)


if __name__ == "__main__":
    a = jets.enclosure()
    b = jets.normalized(list(map(disk, [0, 0, 1, 0, 0])))
    d = odd_polys(jets.companions)
    D = jets.normalized(list(map(disk, [0, 0, -1, 0, 0])))
    complex_path(a, b, d, D)
    real_path(a, b, d, D)
    outer_path(a, b, d, D)
    counts()
