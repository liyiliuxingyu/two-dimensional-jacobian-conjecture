"""B6-13/14. Six arcs separating a conjugate pair from three punctures.
Run from the repository root with assertions, using python -B.
Only integer disks and rational bounds enter the tests.
"""
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
sys.path.insert(0, str(root.resolve() / "research" / "bounds-20261214"))
from triple5 import (C, S, jets, Fr, point, disk, small, ZERO, ONE, conjugate,
                     route, isolate, subdivide, val, I)
from pair4 import deriv, embedding, sp


def new_pair(even):
    # Same embedding as block6. The short decimals are centers of disks.
    u = isolate([disk(int(n)) for n in reversed(even.Kp.all_coeffs())], point(
        ".57746518139703225410227326134814150844961297717872821230051793780631458",
        ".12896729640822360810410213801711232023619663137330137175582541423891709"), 63)
    X = val([disk(Fr(int(m.p), int(m.q))) for m in reversed(
        sp.Poly(even.square, even.U).all_coeffs())], u)
    a = isolate([-X, disk(0), disk(1)], point(
        ".28132080423853370046397371147599465026273801251890499982179628224421786",
        "1.03135260387461286456662286261544032500920449451791464282995787839645117"), 53)
    w = -a*(4*a*a - 27*u*u + 18*u + 9)/(54*(u-1))
    assert u.y > u.e and u.pos()
    return a, u, w


def even_curve(a, u, w):
    return jets.normalized([a, disk(0), u, disk(0), w])


def crossing(f, g, c):
    # Rouché for the difference of the two holomorphic small roots.
    d = C(c.x, c.y, S//10**10)
    assert d.hi * 10 < 9*S

    def slope(p):
        z = small(p, d)
        Jq = val([val(deriv(row), d) for row in p], z)
        Jh = val(deriv([val(row, d) for row in p]), z)
        return -Jq/Jh

    v = slope(f) - slope(g)
    error = small(f, c) - small(g, c)
    assert error.hi * 10**10 + v.e < C(v.x, v.y).lo
    return d


def interval_val(p, t):
    # Second-order Horner enclosure from four6, for a real t-interval.
    assert t.y == 0
    a, b = abs(t.x), t.e
    X = Y = E = U = V = F = G = 0
    for q in reversed(p):
        G = ((a+b)*G + (abs(U)+abs(V)+F)*b*b//S + 1)//S + 1
        U, V, F = U*t.x//S + X, V*t.x//S + Y, F*a//S + E + 3
        X, Y, E = X*t.x//S + q.x, Y*t.x//S + q.y, E*a//S + q.e + 3
    return C(X, Y, E + G + (abs(U)+abs(V)+F)*b//S + 1)


def root_bound(p, t):
    c = [interval_val(row, t) for row in p]
    assert c[0].hi + sum(z.hi//16**j + 1 for j,z in enumerate(c) if j>1) < c[1].lo//16
    z = C(0, 0, S//16)
    for _ in range(6):
        z = -c[0]/val(c[1:], z)
    return z


def segment(lines, target, center):
    alpha = crossing(lines["F"], lines[target], center)
    rays = {k: route(p, alpha) for k,p in lines.items()}
    tail = Fr(99, 100)

    def test(t, terminal):
        h = {k: root_bound(p,t) for k,p in rays.items()}
        x, y = h["F"], h[target]
        u = x-y
        if terminal:
            def speed(name, z):
                p = rays[name]
                a = val([interval_val(deriv(row),t) for row in p], z)
                b = val(deriv([interval_val(row,t) for row in p]), z)
                return -a/b

            # Compare all derivatives against the same direction on the tail.
            assert (-(speed("F", x)-speed(target, y))).pos()
        else:
            assert u.lo > 0
        for k,z in h.items():
            if k in ("F",target):
                continue
            a = z-y
            v = a*u.conj()
            assert (a.lo > u.hi or (z-x).lo > u.hi or abs(v.y)>v.e
                    or (-v).pos() or ((z-x)*u.conj()).pos()), (k,z,x,y)

    n = subdivide(lambda t: test(t, False), ZERO, tail)
    m = subdivide(lambda t: test(t, True), tail, ONE)
    print("F to", target, "intervals before and after 0.99:", n, m, flush=True)


def initial(lines):
    h = {k: small(p,disk(0)) for k,p in lines.items()}
    f, g = h["F"], h["SG"]
    assert 1000*g.hi < S and g.pos() and g.y < -g.e
    assert 1000*f.hi < 8*S and f.x-f.e > 6*S//1000 and f.y+f.e < -S//1000
    for a,b in [(h["B"],g), (h["B"],g.conj()), (g,g.conj())]:
        v = (a-f)*(b-f).conj()
        assert abs(v.y)>v.e
    print("Two exterior points with separated directions to the inner disk.")


def run():
    even = jets.companions.even
    a,u,w = embedding(even)
    assert (-u).pos()
    f = even_curve(a,u,w)
    g = route(even_curve(*new_pair(even)), I)
    b = even_curve(disk(0),disk(1),disk(0))
    lines = {"B": b, "SG": g, "SbarG": conjugate(g), "F": f, "barF": conjugate(f)}
    initial(lines)
    segment(lines, "B", point(".7961278725745032", "-.2975407637537607"))
    segment(lines, "SG", point(".7944578652809265", "-.285220537109819"))
    segment(lines, "SbarG", point(".7744236717505412", "-.3000629371606767"))
    n = comb(7,4)*2**4
    assert 14891066+n == comb(139,4)
    print("Conjugation doubles the three paths. Added", n, "total", comb(139,4))


if __name__ == "__main__":
    run()
