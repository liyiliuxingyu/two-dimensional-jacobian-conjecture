"""Exact checks for G25, G26, G30-G32, G36-G37, A24-A25. No geometric oracle."""
from math import gcd
from itertools import product
import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")
x, y, z, t, a, b = S.symbols("x y z t a b")


def intersection(f, g, degree):
    h = S.Poly(S.resultant(f-a, g-b, y), x)
    assert h.degree() == degree and not h.LC().free_symbols
    swapped = S.Poly(S.resultant(g-a, f-b, y), x)
    assert swapped.degree() == degree and not swapped.LC().free_symbols
    return h.as_expr()


def curves():
    p, q = x*(x-1)**2, x**2*(x-2)
    assert S.expand(p-q) == x
    assert S.expand(intersection(y**2-p, y**2-q, 2)-(x+a-b)**2) == 0
    p, q = x**3, (x-1)**2*(x+2)
    assert S.expand(p-q) == 3*x-2
    assert S.expand(intersection(y**2-p, y**2-q, 2)-(3*x-2+a-b)**2) == 0
    f, g = y**2-p, y**2-q
    assert S.expand(f.subs({x: t**2, y: t**3})) == 0
    assert S.expand(g.subs({x: t**2-2, y: t*(t**2-3)})) == 0
    # An invertible change of coordinates and a third degree force
    # the resultant check to handle nonconstant lower coefficients.
    count = 0
    for m, n in product(range(2, 7), range(2, 7)):
        if gcd(m, n) != 1:
            continue
        f = (y-x**2)**m-x**n
        for j in (1, 2):
            g = f + x**j
            intersection(f, g, j*m)
            count += 1
    print("G25-26, G36-37: two double covers and", count,
          "pairs of equations with constant leading resultant coefficient.")


def gaps():
    N, count = 0, 0
    for e in range(2, 24):
        for L in range(-30, 31):
            if gcd(e, L) != 1:
                continue
            for k in range(-12, 13):
                gamma = -(e-1)*L-e*e*k
                r = -L-e*k
                if gamma < 0 or r < 2:
                    continue
                assert gcd(e, r) == 1 and gamma-L == e*r >= 6
                N += 1
    s, D, I, d = S.symbols("s D I d")
    def form(b):
        return 2*(4*D-(s+1)*b)-2*(s-1)*b
    assert S.expand(form(I)-form(I+d)-4*s*d) == 0
    for s in range(2, 26):
        for D in range(1, 81):
            for I in range(2, 15):
                if s*I > 2*D:
                    continue
                assert 2*D-I > s or (s, I, D) == (2, 2, 2)
                count += 1
    print("G30-32:", N, "integer gaps,", count,
          "terminal triples and one symbolic change of quadratic form.")


def jac(p, q):
    return p.diff(z)*q.diff(y)-p.diff(y)*q.diff(z)


def jets():
    # f0=y^2+z, g0=y^3+(3/2)zy, J=(3/2)z.
    # Precompose with the exact form-preserving shear y -> y+z*y-independent.
    p, q = y*y+z, y**3+S.Rational(3, 2)*z*y
    assert S.expand(jac(p, q)) == 3*z/2
    shift = z+2*z**2-3*z**3+z**4+7*z**5
    F, G = [S.expand(v.subs(y, y+shift)) for v in (p, q)]
    K = 4
    for k in range(1, K+1):
        A = -F.coeff(z, k).diff(y)/2
        assert A.diff(y) == 0
        F, G = [S.expand(v.subs(y, y+z**k*A)) for v in (F, G)]
        assert S.expand(jac(F, G)-3*z/2) == 0
    assert all(S.rem(v-u, z**(K+1), z) == 0 for v,u in ((F,p),(G,q)))
    u = S.Symbol("u")
    X, Y = F*(1-u)+p*u, G*(1-u)+q*u
    det = S.expand(jac(X, Y))
    assert S.rem(det-3*z/2, z**K, z) == 0
    v = S.Matrix([[X.diff(z), X.diff(y)], [Y.diff(z), Y.diff(y)]])
    num = -v.adjugate()*S.Matrix([p-F, q-G])
    assert all(S.rem(entry, z**(K+1), z) == 0 for entry in num)
    # Test polynomial vector fields with nonconstant A.
    cases = 0
    for e, k in product(range(2, 8), range(1, 9)):
        A = 1+3*y-y**k+y**(k+2)
        U, V = -z**(k+1)*A.diff(y)/(e+k), z**k*A
        assert S.expand((z**(e-1)*U).diff(z)+(z**(e-1)*V).diff(y)) == 0
        cases += 1
    print("A24-25: normalization through order four, interpolation and",
          cases, "weighted divergence tests.")


if __name__ == "__main__":
    curves()
    gaps()
    jets()
