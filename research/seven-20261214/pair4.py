"""Integer disk certificates for two distinct seventh-order even orbits.

Run from the repository root with Python and SymPy and assertions enabled.
"""
from fractions import Fraction as Fr
from math import isqrt, comb
from pathlib import Path
import sys
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def galois(even):
    for p, ds in ((11, [7]), (13, [1, 1, 5]), (17, [2, 5])):
        fs = sp.Poly(even.K, even.U, modulus=p).factor_list()[1]
        assert sorted(P.degree() for P, m in fs if m == 1) == ds
    assert not any(c.q % 13 == 0 for c in sp.Poly(even.square, even.U).all_coeffs())
    for t, r in ((2, 9), (10, 7)):
        assert even.Kp(t) % 13 == 0
        h = even.square.subs(even.U, t)
        assert h.p*pow(int(h.q), -1, 13) % 13 == r
    assert pow(9, 6, 13) == 1 and pow(7, 6, 13) == 12
    print("K7: cycle types 7, 1+1+5, 2+5; mixed fixed signs at 13.")


S = 10**76


def ceil(a, b):
    return -(-a // b)


class C:
    """A Euclidean disk. All three integer fields carry the same scale."""
    __slots__ = ("x", "y", "e", "lo", "hi")

    def __init__(self, x, y=0, e=0):
        assert e >= 0
        self.x, self.y, self.e = x, y, e
        h = isqrt(x*x + y*y)
        self.lo, self.hi = max(0, h-e), h+1+e

    def __add__(self, b):
        b = disk(b)
        return C(self.x+b.x, self.y+b.y, self.e+b.e)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.x, -self.y, self.e)

    def __sub__(self, b):
        return self + (-disk(b))

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        b = disk(b)
        return C((self.x*b.x-self.y*b.y)//S, (self.x*b.y+self.y*b.x)//S,
                 ceil(self.e*b.hi + b.e*(self.hi-self.e), S)+2)

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = disk(b)
        assert b.lo > 0
        h = b.x*b.x + b.y*b.y
        return self*C(S*S*b.x//h, -S*S*b.y//h, ceil(b.e*S*S, b.lo*(b.lo+b.e))+2)

    def __pow__(self, n):
        assert n >= 0
        val = disk(1)
        for _ in range(n):
            val = val*self
        return val

    def conj(self):
        return C(self.x, -self.y, self.e)

    def pos(self):
        return self.x > self.e

    def __repr__(self):  # Diagnostics only.
        return f"{self.x/S:.6g}{self.y/S:+.6g}i +/- {self.e/S:.2g}"


def disk(r):
    if isinstance(r, C):
        return r
    if isinstance(r, int):
        return C(r*S)
    q = Fr(r)
    return C(q.numerator*S//q.denominator, 0, 1)


def point(x, y):
    return C(disk(x).x, disk(y).x)


def val(p, x):
    a = disk(0)
    for v in reversed(p):
        a = a*x+v
    return a


def shift(p, x):
    return [val([comb(j, i)*p[j] for j in range(i, len(p))], x)
            for i in range(len(p))]


def isolate(p, x, places):
    """Rouche on a rational disk. Quoted decimal centers are proposals."""
    b = shift(p, x)
    r = Fr(1, 10**places)
    assert b[1].lo*r > b[0].hi + sum(q.hi*r**i for i, q in enumerate(b) if i >= 2)
    return C(x.x, x.y, S//10**places)


def embedding(even):
    u = isolate([disk(int(c)) for c in reversed(even.Kp.all_coeffs())], point(
        "-.1997276321653569260298289640423486380726911233738105043403369863438378",
        ".4115827599093267246034963577891342585577221178802661692463954037844319"), 63)
    X = val([disk(Fr(int(c.p), int(c.q))) for c in
             reversed(sp.Poly(even.square, even.U).all_coeffs())], u)
    a = isolate([-X, disk(0), disk(1)], point(
        "1.216498470411427576640245003394986376376555446797300982619141645590795",
        ".5282884975339225984910691504177001923446825153709914231463418886358163"), 53)
    w = -a*(4*a*a-27*u*u+18*u+9)/(54*(u-1))
    assert u.y > u.e
    return a, u, w


def add(*ps):
    out = [disk(0) for _ in range(max(map(len, ps)))]
    for p in ps:
        for j, v in enumerate(p):
            out[j] += v
    return out


def scale(p, a):
    return [v*a for v in p]


def mul(p, q):
    out = [disk(0) for _ in range(len(p)+len(q)-1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def det2(a, b, c, d):
    return add(mul(a, d), scale(mul(b, c), -1))


def cubic(a, u, w, raw=False):
    """Characteristic determinant in 1,n,n^2 over polynomials in v."""
    g = [-a*a/2+3*a*w/2+3*u*u/8-3*u/4+disk(3)/8,
         a**3+3*a*u/2-3*a/2+3*w/2,
         3*a*a+3*u/2-disk(9)/10, 3*a, disk(1)]
    # H_B^2 - n*g(n)^2, followed by reduction of n^3.
    p = [[disk(0)] for _ in range(10)]
    p[0] = [disk(0)]*5 + [disk(9)/25, disk(0), disk(6)/5, disk(0), disk(1)]
    for j, v in enumerate(mul(g, g)):
        p[j+1] = [-v]
    repl = [[-w, disk(1), disk(0), disk(1)], [-a*a-u], [-2*a]]
    if raw:
        repl[0] = [-w, disk(1)]
        p[0] = [disk(0)]
    for k in range(9, 2, -1):
        for j in range(3):
            p[k-3+j] = add(p[k-3+j], mul(repl[j], p[k]))

    def advance(row):
        return [add(b, mul(row[2], r)) for b, r in zip([[disk(0)], *row[:2]], repl)]

    h, i, j = p[:3]
    k, l, m = advance((h, i, j))
    n, o, r = advance((k, l, m))
    c0 = add(mul(h, det2(l, m, o, r)), mul(i, det2(m, k, r, n)),
             mul(j, det2(k, l, n, o)))
    c1 = add(det2(h, i, k, l), det2(h, j, n, r), det2(l, m, o, r))
    polys = (c0, c1, add(h, l, r), [disk(1)])
    if raw:
        return polys
    out = []
    for t, p in enumerate(polys):
        row = [disk(0)]*t + p
        # The degree cutoff itself is proved by contact order in the text.
        assert all(c.lo == 0 for c in row[16:])
        out.append((row+[disk(0)]*16)[:16][::-1])
    return out


def route(p, x):
    return [[v*x**j for j, v in enumerate(q)] for q in p]


def conjugate(p):
    return [[v.conj() for v in q] for q in p]


def small_root(a):
    r = Fr(1, 12)
    assert a[0].hi + r*r*(a[2].hi + r*a[3].hi) < r*a[1].lo
    z = C(0, 0, ceil(S, 12))
    for _ in range(6):
        z = -a[0]/val(a[1:], z)
    return z


def deriv(p):
    return [i*q for i, q in enumerate(p) if i]


def slope(p, a, z, t):
    b = [val(deriv(q), t) for q in p]
    return -val(b, z)/val(deriv(a), z)


def subdivide(check, left, right, depth=0):
    # Check a closed interval, or recursively cover it by two closed halves.
    mid = (left+right)/2
    rad = right-mid
    t = C(disk(mid).x, 0, disk(rad).x+2)
    try:
        check(t)
        return 1
    except AssertionError:
        if depth >= 18:
            print("unresolved interval:", left, right)
            raise
        return (subdivide(check, left, mid, depth+1)
                +subdivide(check, mid, right, depth+1))


def arcs(B, E, D, x):
    lines = [route(p, t) for p, t in ((B, x), (E, x), (E, -x),
                                       (conjugate(E), x), (conjugate(E), -x), (D, x))]
    assert x.hi < 9*S//10 and x.x > 0 and x.y < 0

    def segment(t, near):
        a = [[val(q, t) for q in p] for p in lines]
        z = [small_root(q) for q in a]
        assert (-slope(lines[1], a[1], z[1], t)).pos()
        for j in (2, 4):
            if near:
                assert slope(lines[j], a[j], z[j], t).pos()
            else:
                assert (z[j]-z[1]).pos()
        assert (z[5]-z[1]).pos()
        assert z[3].y > z[3].e and (z[3]-z[1]).y > (z[3]-z[1]).e

    count = subdivide(lambda t: segment(t, True), Fr(0), Fr(1, 10))
    count += subdivide(lambda t: segment(t, False), Fr(1, 10), Fr(1))
    print("Complex arc separation:", count, "certified intervals.")
    p = lines[1]
    a = [[q[0] for q in line] for line in lines]
    center = small_root(a[1])
    diff = slope(p, a[1], center, disk(0))
    assert center.pos() and center.y < -center.e
    assert 1000*center.hi < 18*S and (-(diff*center.conj())).pos()
    print("Near-end directions, conjugate centers and radial gap verified.")


def outer(B, E, D):
    routes = [route(p, C(0, s*S)) for p, s in ((B, -1), (E, -1), (E, 1), (D, -1))]

    def segment(t, inner):
        a = [[val(q, t) for q in p] for p in routes]
        b, u, w, d = [small_root(q) for q in a]
        if inner:
            assert max(u.hi, w.hi) < S//50
            assert (d.x-d.e)*1000 > S*27
        else:
            assert u.y > u.e and w.y < -w.e

    count = subdivide(lambda t: segment(t, True), Fr(0), Fr(1, 5))
    count += subdivide(lambda t: segment(t, False), Fr(1, 5), Fr(89, 100))
    print("Outer arc and central disk:", count, "certified intervals.")
    z = small_root([val(q, disk(89)/100) for q in routes[3]])
    assert (-z).pos()


def run(root):
    sys.path.insert(0, str(root.resolve()/'research'/'slices-20261214'))
    import adjacent as prev
    prev.imaginary_axis()
    prev.negative_even_branch()
    even = prev.even
    galois(even)
    B = cubic(disk(0), disk(1), disk(0))
    E = cubic(*embedding(even))
    D = cubic(disk(0), disk(-1), disk(0))
    x = isolate(E[0], point(
        ".5452890833948304561052614222226525179839771963220736012429530177489095",
        "-.4737609905029478654893604865610284121204044947334978013289832063423451"), 33)
    print("Selected crossing:", x)
    arcs(B, E, D, x)
    outer(B, E, D)
    real_ray(cubic(*embedding(even), raw=True))
    O = odd_polys(prev)
    check_odd_arcs(E, x, O)
    check_odd_disk(O)
    configurations()


def real_ray(p):
    q = conjugate(p)
    b = [[[] for _ in range(3)] for _ in range(3)]
    for i in range(4):
        for j in range(i):
            x = det2(p[i], p[j], q[i], q[j])
            for k in range(i-j):
                b[i-1-k][j+k] = add(b[i-1-k][j+k], x)
    det = add(*(mul(b[0][i], det2(
        b[1][(i+1) % 3], b[1][(i+2) % 3],
        b[2][(i+1) % 3], b[2][(i+2) % 3])) for i in range(3)))
    assert all(v.lo == 0 for v in det[16:])
    for sign in (-1, 1):
        coeff = shift([v*sign**j for j, v in enumerate(det[:16])], disk(35)/100)
        assert all(-sign*v.y > v.e for v in coeff)
    print("Two rays: all 32 translated determinant signs verified.")


def odd_polys(prev):
    """Expand q^30 F_O(q^-6+q^-2, q^-9+3 q^-5/5+q^7 h)."""
    result = [[disk(0)]*73 for _ in range(7)]
    err = [[disk(0)]*25 for _ in range(7)]
    for j, row in enumerate(prev.implicit(prev.odds)):
        for i, c in enumerate(row):
            lo, hi = c.lo*S//prev.sc, ceil(c.hi*S, prev.sc)
            b = C((hi+lo)//2, 0, ceil(hi-lo, 2))
            for k in range(j+1):
                for p in range(i+1):
                    for l in range(j-k+1):
                        u = 30-6*i-9*j+16*k+4*p+4*l
                        v = b*comb(j, k)*comb(i, p)*comb(j-k, l)*(disk(3)/5)**l
                        if u < 0:
                            err[k][-u] += v
                        else:
                            result[k][u] += v
    assert all(t.lo == 0 for row in err for t in row)
    return result


def check_odd_arcs(E, x, O):
    beta = isolate([-x, disk(0), disk(1)], point(
        ".7961278725745016", "-.29754076375376076"), 12)
    phases = [beta*C(0, S)**j for j in range(4)]
    assert (x*x).pos()

    def check(t):
        z = small_root([val(p, x*t*t) for p in E])
        # h -> 2(1+3*x^2*t^4/5)*h + x^8*t^16*h^2 covers [0,z]
        # in the small disk. None of the four phases can enter it.
        r = Fr(2*z.hi, 3*S)
        assert 0 < r < Fr(1, 20)
        for phase in phases:
            a = [val(p, phase*t) for p in O]
            assert a[0].lo > sum(h.hi*r**j for j, h in enumerate(a) if j)

    count = subdivide(check, Fr(0), Fr(1))
    print("All four odd phases avoid the complex arc:", count, "intervals.")


def check_odd_disk(O):
    # q=(1-i)u gives x=-2iu^2. 2*(8/25)^2 > 1/5.
    rays = [C(S, -S)*C(0, S)**j for j in range(4)]
    r = Fr(133, 10000)

    def check(u):
        for phase in rays:
            a = [val(p, phase*u) for p in O]
            assert a[1].lo*r > sum(h.hi*r**j for j, h in enumerate(a) if j != 1)

    count = subdivide(check, Fr(0), Fr(8, 25))
    print("Four odd phases, one root each inside h-disk:", count, "intervals.")


def configurations():
    t = sp.Symbol("t")
    new = comb(7, 2)*(2*t+t**2)**2
    old = 1+7*(2*t+t**2)
    h = sp.Poly((new+old)*(1+t)*(1+31*((1+t)**4-1)), t)
    coeffs = list(reversed(h.all_coeffs()))
    assert coeffs == [1, 139, 2151, 16109, 43226, 59076, 47089, 22351, 5859, 651]
    assert comb(139, 2)-coeffs[2] == 16*comb(31, 2)
    print("Total counts by number of companions:", coeffs)


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd())
